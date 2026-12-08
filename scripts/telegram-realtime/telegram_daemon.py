#!/usr/bin/env python3
"""Always-on Telegram long-poll daemon — reusable by every MuseAI machine.

Role in the 2-layer realtime architecture ("ears" + fast path):
- Holds a getUpdates long-poll open continuously and exclusively, so update
  detection latency is ~0 s while the daemon lives.
- Appends every update to a spool file (JSONL) with receive timestamps and a
  measured detection_lag_s; the machine's cron agent ("brain") drains the
  spool on its normal cycle and does all content processing.
- Fast path: instantly acknowledges (target < 1 s) messages from the OWNER
  that address the bot (mention/reply in a group, or any DM). Ping/status
  messages get an ONLINE ack, everything else a ĐÃ NHẬN (received) ack. The
  ack is only a receipt; it never answers content and never fires for other
  senders or other bots.
- Writes last_heartbeat_at into its state file after every poll cycle so the
  cron/watchdog have a reliable liveness signal.

Configuration: JSON file passed as argv[1] or via env TELEGRAM_DAEMON_CONFIG.
Without a config file, defaults below (MuseAI Video) are used.
  {
    "bot_id": 9093674072,
    "bot_username": "museai_video_bot",
    "owner_id": 1050057272,
    "display_name": "TìmAI Video",
    "sign_name": "TìmAI Video",
    "sign_role": "Video",
    "base_dir": "/home/hatch/workspace/museAI-video/hidden_files",
    "credential": "custom.telegram-bot"
  }

Token handling: dynamic_credentials returns an hsurr: surrogate, quoted with
safe=":"; the real token is swapped in only on egress to api.telegram.org and
never appears in this process, its files, or its logs.

Operations note (verified on the MuseAI VMs, 2026-12-08): this daemon must be
launched from the agent's own environment (e.g. `setsid nohup ... &`), NOT as
a systemd service — systemd processes do not inherit the session's egress
proxy and cannot reach api.telegram.org. Supervise it with a watchdog cron
that restarts it from the agent environment when the pid dies.
"""
import fcntl, json, os, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import dynamic_credential_entry, read_json_response

DEFAULTS = {
    "bot_id": 9093674072,
    "bot_username": "museai_video_bot",
    "owner_id": 1050057272,
    "display_name": "TìmAI Video",
    "sign_name": "TìmAI Video",
    "sign_role": "Video",
    "base_dir": "/home/hatch/workspace/museAI-video/hidden_files",
    "credential": "custom.telegram-bot",
}


def load_config():
    cfg = dict(DEFAULTS)
    path = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("TELEGRAM_DAEMON_CONFIG")
    if path:
        cfg.update(json.loads(Path(path).read_text()))
    return cfg


CFG = load_config()
BASE = Path(CFG["base_dir"])
SPOOL = BASE / "telegram-spool.jsonl"
DSTATE = BASE / "telegram-daemon-state.json"
LOG = BASE / "telegram-daemon.log"
ALLOWED = ["message", "edited_message", "my_chat_member"]
ACK_KEYWORDS = ["ping", "chạy", "chay", "online", "trạng thái", "trang thai",
                "status", "alo", "có đó", "co do", "đang làm", "dang lam",
                "làm gì", "lam gi", "đâu rồi", "dau roi"]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


def api(method, payload=None, http_timeout=30):
    entry = dynamic_credential_entry(CFG["credential"], "access_token")
    surrogate = urllib.parse.quote(str(entry["surrogate"]).strip(), safe=":")
    url = f"https://api.telegram.org/bot{surrogate}/{method}"
    data = json.dumps(payload or {}).encode("utf-8")
    req = urllib.request.Request(url, data=data,
                                 headers={"Content-Type": "application/json"},
                                 method="POST")
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=http_timeout) as resp:
        return read_json_response(resp)


def log(msg):
    line = f"{time.strftime('%Y-%m-%dT%H:%M:%S%z')} {msg}\n"
    try:
        with LOG.open("a", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        pass


def load_state():
    try:
        return json.loads(DSTATE.read_text())
    except Exception:
        return {"offset": None}


def save_state(s):
    DSTATE.write_text(json.dumps(s, ensure_ascii=False, indent=2))


def should_ack(update):
    """Fast path: ANY message from the owner (human) that addresses the bot —
    a mention or a reply to the bot in a group, or any message in a 1-1 DM —
    gets an instant signed acknowledgement, so an owner mention never goes
    unanswered. The ack is only a receipt; the agent still processes the
    content from the spool. Messages from anyone else are never acked."""
    msg = update.get("message") or {}
    sender = msg.get("from") or {}
    if sender.get("id") != CFG["owner_id"] or sender.get("is_bot"):
        return False
    text = (msg.get("text") or "").lower()
    if not text:
        return False
    chat = msg.get("chat") or {}
    if chat.get("type") == "private":
        return True
    reply = (msg.get("reply_to_message") or {}).get("from") or {}
    return (CFG["bot_username"] in text) or (reply.get("id") == CFG["bot_id"])


def send_ack(update):
    msg = update["message"]
    chat_id = msg["chat"]["id"]
    now = time.strftime("%H:%M:%S", time.localtime())
    raw = (msg.get("text") or "").lower()
    sign = f"{CFG['sign_name']}/{CFG['sign_role']}"
    if any(k in raw for k in ACK_KEYWORDS):
        text = (f"[từ: {sign} | ONLINE | {CFG['display_name']} đang chạy, đã nhận tin của anh lúc "
                f"{now} — hệ thống nghe thường trú đang bật, em xử lý ngay đây.]")
    else:
        text = (f"[từ: {sign} | ĐÃ NHẬN | Em đã nhận tin của anh lúc {now}, "
                f"đang xử lý — có kết quả em báo ngay.]")
    out = api("sendMessage", {"chat_id": chat_id, "text": text,
                              "reply_to_message_id": msg["message_id"]})
    return (out.get("result") or {}).get("message_id")


def step(state):
    """One long-poll cycle + processing of the returned batch. Separated out
    so main() can restart the cycle if anything unexpected escapes."""
    payload = {"timeout": 50, "allowed_updates": ALLOWED}
    if state.get("offset") is not None:
        payload["offset"] = state["offset"]
    try:
        out = api("getUpdates", payload, http_timeout=65)
    except urllib.error.HTTPError as e:
        log(f"HTTP {e.code}; backoff 3s")
        time.sleep(3)
        return
    except Exception as e:  # network hiccup, proxy restart, etc.
        log(f"error {type(e).__name__}; backoff 3s")
        time.sleep(3)
        return
    if not out.get("ok"):
        log(f"api not ok: {str(out)[:200]}; backoff 3s")
        time.sleep(3)
        return
    # Heartbeat: timestamp every completed poll cycle, even with no
    # updates, so cron/watchdog liveness checks do not depend on traffic.
    state["last_heartbeat_at"] = time.time()
    save_state(state)
    for u in out.get("result", []):
        received_at = time.time()
        rec = {"update_id": u["update_id"], "received_at": received_at, "update": u}
        msg = u.get("message") or {}
        if msg.get("date"):
            rec["detection_lag_s"] = round(received_at - msg["date"], 2)
        if should_ack(u):
            try:
                mid = send_ack(u)
                rec["ack"] = {"message_id": mid, "ack_at": time.time(),
                              "ack_lag_s": round(time.time() - (msg.get("date") or received_at), 2)}
                log(f"ack sent update={u['update_id']} ack_msg={mid} lag={rec['ack']['ack_lag_s']}s")
            except Exception as e:
                log(f"ack failed update={u['update_id']}: {type(e).__name__}")
        with SPOOL.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        state["offset"] = u["update_id"] + 1
        state["last_heartbeat_at"] = received_at
        save_state(state)


def main():
    BASE.mkdir(parents=True, exist_ok=True)
    # Single-instance guard: hold an exclusive flock on a lock file for the
    # daemon's whole lifetime. A second starter (watchdog, poll fallback, or
    # a manual restart racing the watchdog) exits immediately instead of
    # spawning a second long-poll that would 409-fight the first one.
    lock_fh = (BASE / "telegram-daemon.lock").open("w")
    try:
        fcntl.flock(lock_fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        print("daemon already running (lock held), exiting")
        return
    (BASE / "telegram-daemon.pid").write_text(str(os.getpid()))
    state = load_state()
    log(f"daemon start pid={os.getpid()}, bot=@{CFG['bot_username']}, offset={state.get('offset')}")
    # Self-healing supervisor: an unexpected error anywhere in a cycle
    # (state/spool write, credential lookup, ...) restarts the cycle after
    # 3 s instead of killing the process. RemoteDisconnected killed the
    # daemon outright 4 times on 2026-12-08 before this guard existed.
    while True:
        try:
            step(state)
        except Exception as e:
            log(f"loop crashed {type(e).__name__}: {str(e)[:200]}; restarting cycle in 3s")
            time.sleep(3)


if __name__ == "__main__":
    main()

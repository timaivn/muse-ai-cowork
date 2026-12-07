#!/usr/bin/env python3
"""Telegram Bot API helper for custom.telegram-bot.

Token never appears here: dynamic_credentials returns an hsurr: surrogate,
Muse swaps in the real token only on egress to api.telegram.org.

IMPORTANT (verified 2026-12-07 on the hub bot): quote the surrogate with
safe=":" so its colon stays raw. The stock url_with_surrogate_path_segment
uses safe="" which turns hsurr: into hsurr%3A, the egress proxy does not
recognise it, and Telegram returns 404 even with a correct token.
"""
import argparse, json, sys, time, urllib.parse, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import dynamic_credential_entry, read_json_response

CRED = "custom.telegram-bot"
HOSTS = ["api.telegram.org"]

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")

def api(method, payload=None, http_timeout=30):
    entry = dynamic_credential_entry(CRED, "access_token")
    placement = entry.get("placement")
    if not (isinstance(placement, dict) and "url_path_segment" in placement):
        raise RuntimeError(f"unexpected placement: {placement!r}")
    surrogate = urllib.parse.quote(str(entry["surrogate"]).strip(), safe=":")
    url = f"https://api.telegram.org/bot{surrogate}/{method}"
    data = json.dumps(payload or {}).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=http_timeout) as resp:
        return read_json_response(resp)

def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("get-me")
    gu = sub.add_parser("get-updates"); gu.add_argument("--offset", type=int, default=None); gu.add_argument("--timeout", type=int, default=0)
    pl = sub.add_parser("poll-loop"); pl.add_argument("--offset", type=int, default=None); pl.add_argument("--timeout", type=int, default=25); pl.add_argument("--window", type=int, default=50)
    sm = sub.add_parser("send-message"); sm.add_argument("--chat-id", required=True); sm.add_argument("--text", required=True); sm.add_argument("--reply-to", type=int, default=None)
    sub.add_parser("set-my-settings")
    a = p.parse_args()
    if a.cmd == "get-me":
        out = api("getMe")
    elif a.cmd == "get-updates":
        payload = {"timeout": a.timeout, "allowed_updates": ["message", "edited_message", "my_chat_member"]}
        if a.offset is not None: payload["offset"] = a.offset
        out = api("getUpdates", payload, http_timeout=a.timeout + 15)
    elif a.cmd == "poll-loop":
        # Long-poll repeatedly inside one call so a single agent step listens
        # near-continuously for --window seconds (realtime upgrade, TASK-014 research).
        deadline = time.monotonic() + a.window
        collected, offset, polls = [], a.offset, 0
        while True:
            remaining = deadline - time.monotonic()
            if remaining <= 0: break
            t = max(1, min(a.timeout, int(remaining)))
            payload = {"timeout": t, "allowed_updates": ["message", "edited_message", "my_chat_member"]}
            if offset is not None: payload["offset"] = offset
            try:
                out = api("getUpdates", payload, http_timeout=t + 15)
            except urllib.error.HTTPError as e:
                if e.code == 409:
                    # Another getUpdates (e.g. an overlapping cron run) holds the
                    # single polling slot for this bot. Wait briefly and retry
                    # inside the same window instead of failing the whole loop.
                    time.sleep(3)
                    continue
                raise
            polls += 1
            if not out.get("ok"): 
                print(json.dumps(out, ensure_ascii=False, indent=2)); return
            batch = out.get("result", [])
            if batch:
                collected.extend(batch)
                offset = max(u["update_id"] for u in batch) + 1
                break  # hand updates to the agent immediately; next run continues
        print(json.dumps({"ok": True, "result": collected, "polls": polls, "next_offset": offset}, ensure_ascii=False, indent=2))
    elif a.cmd == "send-message":
        payload = {"chat_id": a.chat_id, "text": a.text}
        if a.reply_to:
            payload["reply_to_message_id"] = a.reply_to
        out = api("sendMessage", payload)
    elif a.cmd == "set-my-settings":
        out = api("setMySettings", {"can_communicate_with_bots": True})
    print(json.dumps(out, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()

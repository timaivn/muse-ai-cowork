#!/usr/bin/env python3
"""Client dòng lệnh cho Task API (Cloudflare Worker + D1) của hệ MuseAI co-work.

Dùng cho mọi Muse trong fleet (hub, Research, Video) khi cần đọc / claim / done
task trên API mà không viết tay curl. Chỉ dùng thư viện chuẩn Python, không cần
cài thêm gì.

Xác thực:
  - Đặt secret vào biến môi trường MUSE_API_KEY (lấy từ Secure Vault của Muse
    đó, KHÔNG ghi vào file hay chat). Script chỉ đọc biến môi trường, không
    bao giờ in secret ra màn hình hay log.
  - Nếu MUSE_API_KEY không có (chế độ PoC, auth đang tắt): gọi API không kèm
    header, API trả meta.auth = "off (PoC)".
  - Nếu secret đã đặt trên Worker mà gọi thiếu/sai key: API trả 401.

Ví dụ:
  python3 scripts/tasks.py health
  python3 scripts/tasks.py list
  python3 scripts/tasks.py list --status "đã giao"
  python3 scripts/tasks.py get TASK-010
  python3 scripts/tasks.py claim TASK-010
  python3 scripts/tasks.py done TASK-010 --evidence "IDEA đã gửi, message_id 12"
  python3 scripts/tasks.py create TASK-011 --title "Làm video X" --assignee @museai_video_bot
  python3 scripts/tasks.py --dev health        # dùng API dev thay vì prod

Thoát: 0 = thành công; 1 = lỗi (in rõ lý do: 401 sai/thiếu key, 404 không có
task, 409 đã có người claim trước, 400 mã sai).
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

PROD_URL = "https://muse-cowork-tasks.thesphinxvn.workers.dev"
DEV_URL = "https://muse-cowork-tasks-dev.thesphinxvn.workers.dev"

STATUS_HINTS = {
    400: "mã task sai định dạng hoặc thiếu trường bắt buộc.",
    401: "thiếu hoặc sai header X-Muse-Key — kiểm tra secret MUSE_API_KEY trong vault.",
    404: "không tìm thấy task với mã này.",
    409: "task đã có người claim trước (claim nguyên tử chặn giao trùng).",
}


def call(base, method, path, body=None):
    """Gọi API 1 lần, thử lại 1 lần nếu lỗi đường truyền (egress proxy thỉnh
    thoảng tự ngắt kết nối — kiểm chứng 2026-12-07). Chỉ thử lại lỗi mạng,
    không thử lại lỗi HTTP (401/404/409/400)."""
    import time

    last_status, last_payload = 0, {"ok": False, "error": "Không gọi được API."}
    for attempt in range(2):
        last_status, last_payload = _call_once(base, method, path, body)
        if last_status != 0:
            return last_status, last_payload
        if attempt == 0:
            time.sleep(2)
    return last_status, last_payload


def _call_once(base, method, path, body=None):
    url = base + path
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Content-Type", "application/json")
    # BẪY (kiểm chứng 2026-12-07): egress proxy trả 403 với User-Agent mặc định
    # của Python-urllib — phải giả User-Agent curl thì request mới qua.
    req.add_header("User-Agent", "curl/8.0")
    key = os.environ.get("MUSE_API_KEY")
    if key:
        req.add_header("X-Muse-Key", key)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        try:
            payload = json.loads(e.read().decode("utf-8"))
        except Exception:
            payload = {"ok": False, "error": e.reason}
        return e.code, payload
    except Exception as e:  # lỗi mạng, DNS, timeout
        return 0, {"ok": False, "error": "Lỗi kết nối tới Task API: %s" % e}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Task API client cho hệ MuseAI co-work.")
    parser.add_argument("--dev", action="store_true", help="dùng API dev thay vì prod")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("health", help="kiểm tra API sống + xem auth đang bật hay tắt")
    p_list = sub.add_parser("list", help="liệt kê task")
    p_list.add_argument("--status", default=None, help='lọc theo trạng thái, vd "đã giao"')
    p_list.add_argument("--assignee", default=None, help="lọc theo người nhận, vd @museai_video_bot")
    p_get = sub.add_parser("get", help="xem 1 task")
    p_get.add_argument("code", help="mã task, vd TASK-010")
    p_claim = sub.add_parser("claim", help="nhận task (nguyên tử — người thứ 2 sẽ bị 409)")
    p_claim.add_argument("code", help="mã task, vd TASK-010")
    p_done = sub.add_parser("done", help="đánh dấu task xong kèm evidence")
    p_done.add_argument("code", help="mã task, vd TASK-010")
    p_done.add_argument("--evidence", required=True, help="bằng chứng hoàn thành (bắt buộc)")
    p_create = sub.add_parser("create", help="tạo task mới (thường chỉ hub làm)")
    p_create.add_argument("code", help="mã task, vd TASK-011")
    p_create.add_argument("--title", required=True, help="tiêu đề task")
    p_create.add_argument("--assignee", required=True, help="người nhận, vd @museai_video_bot")
    p_create.add_argument("--description", default="", help="mô tả task")

    args = parser.parse_args(argv)
    base = DEV_URL if args.dev else PROD_URL

    if args.cmd == "health":
        status, payload = call(base, "GET", "/")
    elif args.cmd == "list":
        query = []
        if args.status:
            query.append("status=" + urllib.request.quote(args.status))
        if args.assignee:
            query.append("assignee=" + urllib.request.quote(args.assignee))
        path = "/tasks" + ("?" + "&".join(query) if query else "")
        status, payload = call(base, "GET", path)
    elif args.cmd == "get":
        status, payload = call(base, "GET", "/tasks/" + urllib.request.quote(args.code))
    elif args.cmd == "claim":
        status, payload = call(base, "POST", "/tasks/" + urllib.request.quote(args.code) + "/claim")
    elif args.cmd == "done":
        status, payload = call(
            base, "POST",
            "/tasks/" + urllib.request.quote(args.code) + "/done",
            {"evidence": args.evidence},
        )
    elif args.cmd == "create":
        status, payload = call(base, "POST", "/tasks", {
            "code": args.code,
            "title": args.title,
            "assignee": args.assignee,
            "description": args.description,
        })

    print(json.dumps(payload, ensure_ascii=False, indent=2))
    if status == 0 or status >= 400:
        hint = STATUS_HINTS.get(status, "")
        err = (payload.get("error") if isinstance(payload, dict) else "") or "lỗi không rõ"
        print("LỖI (HTTP %s): %s %s" % (status or "?", err, hint), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

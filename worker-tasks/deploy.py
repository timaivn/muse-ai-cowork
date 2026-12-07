#!/usr/bin/env python3
"""Deploy Worker lên Cloudflare qua connector API (multipart FormData, D1 binding).

Dùng vì wrangler chưa đăng nhập được trên VM này (cần wrangler login qua trình duyệt).
Usage: deploy.py <worker-name> <d1-database-id> [worker-js-path]
"""
import json
import subprocess
import sys

ACCOUNT_ID = "3703e88570ba7cca0e53158e50642e40"

if len(sys.argv) < 3:
    print("Usage: deploy.py <worker-name> <d1-database-id> [worker-js-path]", file=sys.stderr)
    sys.exit(2)

worker_name = sys.argv[1]
d1_id = sys.argv[2]
worker_path = sys.argv[3] if len(sys.argv) > 3 else "src/worker.js"

with open(worker_path, "r", encoding="utf-8") as f:
    worker_code = f.read()

# Nhúng code Worker dưới dạng chuỗi JSON (tránh xung đột backtick/quoting).
code_js = """
async () => {
  const code = %s;
  const metadata = {
    main_module: "worker.js",
    bindings: [{ type: "d1", name: "DB", id: %s }]
  };
  const form = new FormData();
  form.append("metadata", new Blob([JSON.stringify(metadata)], { type: "application/json" }));
  form.append("worker.js", new Blob([code], { type: "application/javascript+module" }), "worker.js");
  const r = await cloudflare.request({
    method: "PUT",
    path: "/accounts/%s/workers/scripts/%s",
    body: form
  });
  return r;
}
""" % (json.dumps(worker_code, ensure_ascii=False), json.dumps(d1_id), ACCOUNT_ID, worker_name)

args = json.dumps({"code": code_js}, ensure_ascii=False)
res = subprocess.run(
    ["/opt/hatch/bin/cloudflare", "execute", "--arguments-json", args],
    capture_output=True, text=True, timeout=300,
)
print(res.stdout)
if res.stderr:
    print("STDERR:", res.stderr, file=sys.stderr)
sys.exit(res.returncode)

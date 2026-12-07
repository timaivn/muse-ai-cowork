#!/usr/bin/env python3
"""Gọi /opt/hatch/bin/cloudflare execute với code JS đọc từ file (tránh lỗi quoting shell)."""
import json
import subprocess
import sys

if len(sys.argv) < 2:
    print("Usage: cfexec.py <js-file>", file=sys.stderr)
    sys.exit(2)

with open(sys.argv[1], "r", encoding="utf-8") as f:
    code = f.read()

args = json.dumps({"code": code}, ensure_ascii=False)
result = subprocess.run(
    ["/opt/hatch/bin/cloudflare", "execute", "--arguments-json", args],
    capture_output=True,
    text=True,
    timeout=300,
)
print(result.stdout)
if result.stderr:
    print("STDERR:", result.stderr, file=sys.stderr)
sys.exit(result.returncode)

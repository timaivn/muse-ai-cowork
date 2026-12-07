#!/usr/bin/env bash
# events.sh — đọc EVENTS.log của hệ MuseAI Co-work
# Cách dùng (chạy từ thư mục chứa EVENTS.log hoặc truyền đường dẫn):
#   ./events.sh                    — 20 dòng mới nhất
#   ./events.sh task TASK-002      — lọc theo mã task/lane
#   ./events.sh bot @museai_video_bot — lọc theo bot (nguồn)
#   ./events.sh date 2026-12-07    — lọc theo ngày
#   ./events.sh type cảnh báo      — lọc theo loại sự kiện
#   ./events.sh count              — đếm sự kiện theo loại
#   ./events.sh all                — toàn bộ log (bỏ dòng #)
set -u
LOG="${EVENTS_LOG:-$(dirname "$0")/../EVENTS.log}"
[ -f "$LOG" ] || { echo "Không thấy log: $LOG" >&2; exit 1; }

case "${1:-}" in
  task)  grep -F " | $2 | " "$LOG" ;;
  bot)   grep -F " | $2 | " "$LOG" ;;
  date)  grep "^$2" "$LOG" ;;
  type)  grep -F " | $2 | " "$LOG" ;;
  count) grep -v '^#' "$LOG" | awk -F' \\| ' '{print $4}' | sort | uniq -c | sort -rn ;;
  all)   grep -v '^#' "$LOG" ;;
  *)     grep -v '^#' "$LOG" | tail -20 ;;
esac

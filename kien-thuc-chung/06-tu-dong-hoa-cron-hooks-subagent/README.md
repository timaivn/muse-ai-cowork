# 06 — Tự động hoá: cron, hooks, subagent

**Hỏi gì:** Việc nền chạy khi nào (cron theo lịch, hook theo sự kiện),
subagent giao việc ra sao và kết quả trả về bằng handoff thế nào, scheduled
work khôi phục sau thay VM ra sao, "succeeded" có nghĩa là đã giao tới user
không (không — chỉ nghĩa là job chạy xong)?

**Nguồn đọc đầu tiên:** `~/docs/chat/scheduling-and-watching.md`,
`~/docs/scheduling-and-watching.md`, tài liệu tutor § về lịch trình /
theo dõi.

**Phạm vi:** nhóm này ghi cron (43 schedule, đo 2026-12-06), goals
(101 thư mục, đo 2026-12-06), tracking, hooks, cơ chế việc nền và
subagent/background work. Chi tiết 7 lượt nền self-improvement thuộc
nhóm 03 (`kien-thuc-chung/03-agent-tri-nho-dinh-danh/`), ở đây chỉ ghi
quan hệ với cron. Danh sách đầy đủ 43 job cron và 101 slug goal trỏ về
nghiên cứu A (`~/workspace/musAI/nghien-cuu/2026-12-06-A-kiem-ke-vm.md`
§8.1–§8.2), không chép lại vào nhóm này.

**File nghiên cứu trong nhóm này:**

- `2026-12-06-spec-day-du.md` — spec đầy đủ nhóm 06 (bước E, spec
  MuseAI v1), ngày tra cứu 2026-12-06. Trạng thái: **v1, chờ phê duyệt
  cuối ở checkpoint 2**. Nguồn chính: A §8.1/§8.2/§9, B §13/§14,
  C §1/§2/§3/§5.1–§5.3/§5.9/§6.

## CHƯA XÁC MINH

- Trạng thái enabled của toàn bộ 43 schedule: A §8.1 ghi tất cả
  enabled, C §5.1 ghi 16 enabled + 1 disabled trong 17 job user
  (`greenfield-3-reels-watch-30m` disabled) — mâu thuẫn chưa giải thích
  (spec §6.1.2).
- Lý do `deterministic-doctor` (cron hệ thống trong tutor) không còn
  trong `cron.list` (C §5 #6; spec §6.1.1).
- Nguyên nhân lệch thành phần cron ±1 so với 2026-12-02 (26 system +
  16 user → 25 system + 17 user, tổng vẫn 43) (A §9 #4; spec §6.1.3).
- Trạng thái active/closed của từng goal (101 thư mục); nguyên nhân
  `user_goal.list` chỉ trả 1 goal trong khi disk có 101 thư mục
  `GOAL.md` (A §9 #5; C CHƯA XÁC MINH #10; spec §6.2).
- Danh sách tracking đang mở (C §5.3; spec §6.3).
- Số hook hiện tại ngày 2026-12-06 — chưa chạy `hooks.list` trong lượt
  này; cơ chế kỹ thuật bên trong của cron/hooks — không nguồn nào trong
  B mô tả (B §13; spec §6.4.3).
- Định nghĩa cron hệ thống trên disk: `~/workspace/system-cron.d/`
  không tồn tại dù `cron.list` ghi 25 đường dẫn hệ thống nằm dưới đó
  (A §9 #6 — mới ở mức SUY LUẬN; spec §6.6).
- File runonce
  `museai-vm-phase6-after-1630__runonce@2026-12-01T16:35:00.md` không có
  trong `cron.list` — đã chạy xong, đã gỡ, hay lỗi (A §9 #7; spec §6.6).
- Nội dung từng cron user chưa đo lại bằng `cron.view` (C §5.12);
  nội dung chi tiết (toàn văn) hai file `scheduling-and-watching.md`
  chưa đối chiếu từng dòng; quan hệ map giữa 7 lượt nền
  self-improvement và từng job `feed-pulse-*` / `heartbeat` cụ thể
  (spec §6.4–§6.5).

# 04 — Skills (playbook)

**Hỏi gì:** Có những skill nào, chia nhóm ra sao, tìm skill bằng gì,
đọc `SKILL.md` trước khi dùng nghĩa là gì, cài skill mới / cập nhật skill
ra sao, skill nào là bản copy (vd: `spoken-audio`, `generate_podcast`
có cả ở `/opt/muse/skills/` và `~/workspace/custom-skills/`)?

**Quy ước D-Q1 (đã chốt 2026-12-06, áp dụng cho mọi lần dùng từ "custom skill"
trong nhóm này):** "custom skill" mang nghĩa nội bộ của VM này — file
`SKILL.md` + `skill.yaml` trong `~/workspace/custom-skills/`, agent đọc và
làm theo; đây là **cơ chế nội bộ của VM này, không phải tính năng cài đặt
chính thức của Meta (Meta: skills do Meta phát triển, đã có sẵn)**. Xem
chi tiết hai phía của mâu thuẫn thuật ngữ ở spec §4.4.

**Nguồn đọc đầu tiên:** `/opt/muse/skills/` (skill hệ thống),
`~/workspace/custom-skills/` (custom skill — cơ chế nội bộ của VM này,
không phải tính năng cài đặt chính thức của Meta), tài liệu tutor § về skill,
`~/workspace/AGENTS.md` mục Custom skills.

**File nghiên cứu trong nhóm này:**

- `2026-12-06-spec-day-du.md` — spec đầy đủ v1 (§4.1–§4.7), ngày tra cứu
  2026-12-06, trạng thái: **chờ phê duyệt cuối ở checkpoint 2**. Số chốt:
  system skill 57 (57/57 có `SKILL.md`, không đổi so với 2026-12-02);
  custom skill (cơ chế nội bộ của VM này, không phải tính năng cài đặt
  chính thức của Meta) 166 dùng được / 172 thư mục / 169 có `SKILL.md` /
  167 có `skill.yaml` (+4 so với 2026-12-02). Bảng 8 nhóm của tutor ghi
  lại kèm nhãn LỖI THỜI; phân nhóm lại toàn bộ chưa làm (xem spec §4.5).

**Phạm vi:** chỉ nhóm 04 (skills). Connector thuộc nhóm 05, cron / hooks /
subagent thuộc nhóm 06 — không viết lại ở đây.

## CHƯA XÁC MINH

- Số custom skill (cơ chế nội bộ của VM này, không phải tính năng cài đặt
  chính thức của Meta) "dùng được" 166 ngày 2026-12-06 là theo công thức
  trừ folder của cách đếm 2026-12-02 — validator `quick_validate.py`
  CHƯA CHẠY LẠI ngày 2026-12-06 (xem spec §4.3, mục CHƯA XÁC MINH số 3).
- Phân nhóm lại toàn bộ chưa làm: 3 system skill mới, ~121 custom skill
  (cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của
  Meta) mới và 137 connector mới CHƯA XẾP NHÓM (xem spec §4.5, mục
  CHƯA XÁC MINH số 4).
- 2 tên trùng system ↔ custom (`generate_podcast`, `spoken-audio`) CHƯA
  CHẠY LẠI `diff -r` ngày 2026-12-06 (xem spec §4.6, mục CHƯA XÁC MINH
  số 6).
- Lý do thêm 3 system skill mới / gỡ `avatar-dance-videos` CHƯA XÁC MINH
  (xem spec §4.2, mục CHƯA XÁC MINH số 1).
- Danh sách đầy đủ 10 mục CHƯA XÁC MINH của nhóm này ở cuối file
  `2026-12-06-spec-day-du.md`.

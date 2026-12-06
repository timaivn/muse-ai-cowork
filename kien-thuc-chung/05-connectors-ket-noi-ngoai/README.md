# 05 — Connectors (kết nối ngoài)

**Hỏi gì:** Kết nối ra platform ngoài nào (Gmail, Calendar, Drive, GitHub,
Facebook, Zalo sidecar…), có file `CONNECTOR.md` có nghĩa là đã kết nối
không (không — phải kiểm tra trạng thái trong phiên), quyền đọc / ghi ra
sao, custom connector làm thế nào, và nộp connector lên directory của
Meta theo quy trình nào (Muse Connector Platform)?

**Phạm vi nhóm này (2 nửa):**
- **5A — Connector người dùng dùng:** connector hệ thống (215, đo
  2026-12-06) + custom connector trên VM này (15, đo 2026-12-06), định
  nghĩa, core rules, cơ chế phê duyệt / quyền / vùng.
- **5B — Quy trình nộp connector lên directory:** Muse Connector Platform
  (platform.muse.ai) — guidelines §1–§6, form nộp 3 bước, review 3 giai
  đoạn, phân biệt directory vs private custom connector. Quyết định D-Q5
  (đã chốt): chương Connector Platform đầy đủ vào nhóm 05.

**Nguồn đọc đầu tiên:** `/opt/hatch/connectors/` (connector hệ thống),
`~/workspace/custom-connectors/` (custom connector), `~/docs/connectors.md`,
skill `custom_connector_setup` (lưu ý: "custom skill" ở đây là cơ chế nội
bộ của VM này — file SKILL.md + skill.yaml trong `~/workspace/custom-skills/`,
do user/Muse viết thêm — không phải tính năng cài đặt chính thức của Meta),
platform.muse.ai/docs (Connector Guidelines, nguồn B).

**File nghiên cứu trong nhóm này:**

- `2026-12-06-spec-day-du.md` — spec đầy đủ nhóm 05 (bước E, spec MuseAI
  v1, ngày tra cứu 2026-12-06): §5.1–§5.5 (5A) + §5.6–§5.10 (5B), kèm mục
  CHƯA XÁC MINH (19 mục). Trạng thái: **v1 chờ phê duyệt cuối checkpoint 2**.
  Nguồn chính: A `2026-12-06-A-kiem-ke-vm.md` (§3, §4, §9), B
  `2026-12-06-B-platform-muse-ai-docs.md` (§1, §5, §9, §10, §17, §18),
  C `2026-12-06-C-docs-noi-bo-va-tutor-diff.md` (§4, §5.10, §5.11, §6 #5).

## CHƯA XÁC MINH

- Trạng thái kết nối của toàn bộ 230 connector (215 hệ thống + 15 custom)
  — **CHƯA KIỂM TRA TRẠNG THÁI** (quyết định D-Q4: không chạy status check
  trong lượt này; spec v1 không khẳng định connector nào "đã kết nối").
  Bảng trạng thái của tutor (§5.11, ngày kiểm tra 2026-10-29 → 2026-11-07)
  đã quá hạn kiểm tra.
- 4 trong 6 tên connector hệ thống mới (209 → 215) chưa xác định được
  (chỉ biết `dreamrender`, `expedia`, cùng sinh 2026-12-06 10:58 +07).
- `shopify-ucp` → `ucp` có phải đổi tên không — SUY LUẬN, CHƯA XÁC MINH.
- Câu tutor "không cho đăng vào nhóm" — NGHI NGỜ; cần đọc toàn văn
  `facebook_cli/CONNECTOR.md`.
- Phân nhóm lại cho 137 connector hệ thống mới — bảng 8 nhóm tutor chỉ
  bao phủ 79/215.
- Toàn văn platform.muse.ai/docs — chỉ có snippet search các mục 1–4
  (crawl ~04/12/2026); nội dung §3.4, §4 phần sau, §5–§6 chi tiết CHƯA
  XÁC MINH. Sitemap đầy đủ của platform.muse.ai chưa lấy được (chỉ xác
  nhận 1 trang /docs).
- Quy trình nộp directory connector (§5.8) toàn bộ là nguồn thứ cấp; phí
  nộp / phí niêm yết connector CHƯA XÁC MINH; luồng deep link cộng đồng
  (`/connect/api-key`) CHƯA KIỂM CHỨNG độc lập.
- Chi tiết đầy đủ mục CHƯA XÁC MINH (19 mục): xem cuối file
  `2026-12-06-spec-day-du.md`.

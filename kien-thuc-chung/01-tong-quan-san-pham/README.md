# 01 — Tổng quan sản phẩm MuseAI

**Hỏi gì:** MuseAI là gì, ai làm ra (Meta, model Muse Spark / Muse Wonder), dùng ở đâu
(web / iOS / Android / Mac / Muse for Chrome), người dùng là ai, khác
gì một chatbot hay một trợ lý khác, gói đăng ký, Muse Mail, Muse for Small Business?

**Nguồn đọc đầu tiên:** `~/docs/muse.md` (223 dòng, sửa 2026-12-05); tài liệu tutor
`~/workspace/tutor/kien-truc-he-thong-muse-ai.md` §1 (ngày đo 2026-11-07).

**Phạm vi nhóm này:** tổng quan sản phẩm (outline §0 + §1) — cách đọc spec, hai nửa
phạm vi (app cá nhân + VM này / Muse Connector Platform), bảng số chốt 3 thời điểm,
những gì không phải Muse, Muse là gì, ra mắt + khu vực, client surfaces, model,
gói đăng ký, Muse Mail, Muse for Small Business, đính chính lịch sử 2026-11-21.
Chi tiết kỹ thuật VM, skill, connector, cron, nghiệp vụ, kinh doanh, bảo mật thuộc
các nhóm 02–10, không viết ở đây.

**File nghiên cứu trong nhóm này:**

- `2026-12-06-spec-day-du.md` — spec đầy đủ nhóm 01 (v1), ngày tra cứu 2026-12-06.
  Nguồn chính: A `2026-12-06-A-kiem-ke-vm.md`, B `2026-12-06-B-platform-muse-ai-docs.md`,
  C `2026-12-06-C-docs-noi-bo-va-tutor-diff.md`, D `2026-12-06-D-muse-mail-mailbox.md`
  (trong `~/workspace/musAI/nghien-cuu/`). **Trạng thái: v1, chờ phê duyệt cuối ở
  checkpoint 2.**

## CHƯA XÁC MINH

- Số custom skill "dùng được" ngày 2026-12-06 — validator CHƯA CHẠY LẠI (C CHƯA XÁC MINH #1).
- Việt Nam có trong danh sách hỗ trợ chính thức của sản phẩm Muse không; Việt Nam có
  nằm trong "eligible countries" của Muse Mail không; handle Muse Mail đã chọn có trống
  không; VM này có phải confidential VM không (D §2/§5).
- Chi tiết tab / widget / thiết bị ghép nối trên các client surface — `client-surfaces.md`
  (637 dòng) chưa đọc toàn văn (C CHƯA XÁC MINH #7).
- Version app iOS / Android hiện tại; giá gói Power/Maximum hiện tại (Help Center đọc
  2026-11-06, chưa xác minh lại 2026-12-06); ngày rollout Wonder Full cho consumer;
  có app Windows không (chỉ nguồn thứ cấp).
- Danh sách 15 connector nêu tên của Muse for Small Business ở mức chính thức (chỉ nguồn
  thứ cấp); ưu đãi giới thiệu — con số token cụ thể.
- Mâu thuẫn thuật ngữ "custom skill" (Meta: không có cơ chế cài chính thức; VM này:
  file SKILL.md + skill.yaml nội bộ) — chờ user chốt ở checkpoint D.
- Tính năng mới trên browser / mobile app sau 2026-11-07.
- Điều kiện / hạn của ưu đãi token (tới 2026-11-07 vẫn CHƯA XÁC MINH theo tài liệu tutor).

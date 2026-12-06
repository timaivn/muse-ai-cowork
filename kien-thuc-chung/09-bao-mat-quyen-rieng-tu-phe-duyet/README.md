# 09 — Bảo mật, quyền riêng tư, phê duyệt

**Hỏi gì:** Phê duyệt rời rạc (R2: mỗi push / deploy / spend cần phê duyệt
riêng), Secure Vault giữ secret ra sao, dữ liệu cá nhân đi đâu
(`~/docs/data-handling.md`), PDPD Việt Nam (Luật 91/2025/QH15) ảnh hưởng
gì, dữ liệu nào không bao giờ được đưa vào file (secret, CCCD, SĐT thật)?

**Nguồn đọc đầu tiên:** `~/AGENTS.md` (R2, R3), `~/docs/privacy-and-credentials.md`,
`~/docs/data-handling.md`, `~/workspace/phaply-doanhnghiep/` (SSOT pháp lý).

**File nghiên cứu trong nhóm này:**

- `2026-12-06-spec-day-du.md` — spec đầy đủ nhóm 09 (bước E, spec MuseAI v1),
  viết ngày 2026-12-06 theo outline §9 đã duyệt ở checkpoint D. Gồm §9.1
  quy tắc phê duyệt (R2) · §9.2 HITL / permission choices (Guidelines §3.3)
  · §9.3 Secure Vault + surrogate token · §9.4 Sentinel + Secure VM (trỏ về
  nhóm 02 §2.1) · §9.5 data handling (connector) · §9.6 Muse Mail + quyền
  riêng tư (trỏ về hồ sơ D, không chép tên/địa chỉ/mã) · §9.7 training
  opt-out (CHƯA XÁC MINH) · §9.8 bug bounty + Amazon (CHƯA XÁC MINH độc lập).
  **Trạng thái: v1, chờ phê duyệt cuối ở checkpoint 2.** Nguồn chính đã đọc:
  outline `~/workspace/musAI/nghien-cuu/2026-12-06-spec-outline.md` §9,
  B `2026-12-06-B-platform-muse-ai-docs.md` (§5, §7, §18),
  C `2026-12-06-C-docs-noi-bo-va-tutor-diff.md` (§2, §5.8, §6),
  D `2026-12-06-D-muse-mail-mailbox.md` (§4–§6),
  `~/AGENTS.md` (R2, R3), `~/workspace/musAI/GLOSSARY.md`.

**Phạm vi:** spec v1 chỉ phủ quy tắc phê duyệt / bảo mật / data handling
của app Muse và Connector Platform theo outline §9. Nghiên cứu pháp lý
(PDPD Việt Nam, Luật 91/2025/QH15) là research, không phải tư vấn pháp lý,
và không thuộc phạm vi lượt viết spec này — câu hỏi PDPD vẫn mở, chờ lượt
nghiên cứu riêng.

## CHƯA XÁC MINH

- Nội dung Guidelines §3.4 "Respect the scope of approval" và toàn văn
  §4 (từ 4.3 trở đi), §5, §6 — không nằm trong snippet trang gốc
  (B §5; B CHƯA XÁC MINH #2).
- `~/docs/data-handling.md` (sửa 2026-11-10) và
  `~/docs/privacy-and-credentials.md` (sửa 2026-11-19) có đổi nội dung so
  với bản tutor đọc hay không — C chỉ đọc mở đầu/heading (C §5.8, NGHI NGỜ).
- Việt Nam có nằm trong "eligible countries" của Muse Mail không; VM này
  có phải confidential VM không (D §5).
- Training opt-out — training có mặc định bật, user tắt thủ công hay không;
  cần kiểm chứng từ Help Center (B §18; B CHƯA XÁC MINH #16).
- Bug bounty tới $300K cho VM escape; Amazon chặn Muse mua hàng trên
  Amazon.com từ 09/2026 — nguồn thứ cấp đơn lẻ (techsifted), chưa xác minh
  độc lập (B §18; B CHƯA XÁC MINH #15).
- Tuyên bố của Meta rằng Muse không thấy password / payment details;
  credentials nằm ngoài runtime của agent (surrogate token); one-time-use
  cards che số thẻ thật — chỉ có nguồn thứ cấp (B §7, B §18).
- Muse Secure VM + Sentinel ở mức nguồn chính thức — chưa có nguồn chính
  thức trong `~/docs/` (B §7; C §6 #1).
- Danh sách 15 connector của Muse for Small Business ở mức chính thức —
  chỉ có nguồn thứ cấp (C §6 #2).
- PDPD Việt Nam (Luật 91/2025/QH15) ảnh hưởng gì tới cách Muse xử lý dữ
  liệu — chưa có lượt nghiên cứu riêng trong nhóm này.

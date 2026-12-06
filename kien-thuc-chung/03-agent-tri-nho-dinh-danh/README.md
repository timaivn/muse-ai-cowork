# 03 — Agent, trí nhớ, định danh

**Hỏi gì:** Agent là ai (tên TìmAI, persona trong `~/SOUL.md` /
`~/IDENTITY.md`), nhớ gì về user (`~/MEMORY.md`, `~/memory/people/`,
`~/memory/groups/`), alignment / proactivity hoạt động ra sao, main chat
khác side chat thế nào?

**Nguồn đọc đầu tiên:** `~/SOUL.md`, `~/IDENTITY.md`, `~/USER.md`,
`~/MEMORY.md`, `~/dreams/alignment/derived/ALIGNMENT_SYNTHESIS.md`,
`~/docs/memory.md`, `~/PROACTIVE_PREFERENCES.md`.

**File nghiên cứu trong nhóm này:**

- `2026-12-06-spec-day-du.md` — spec đầy đủ nhóm 03 (bước E, spec MuseAI
  v1), viết ngày 2026-12-06 theo outline §3 đã duyệt ở checkpoint D.
  Nội dung: §3.1 bảng file định danh + trí nhớ (số dòng đo lại
  2026-12-06 ~12:21 +07: `~/MEMORY.md` 243 dòng, `~/AGENTS.md` 245 dòng,
  `~/SOUL.md` 14 dòng, `~/IDENTITY.md` 9 dòng, `~/USER.md` 11 dòng,
  `~/workspace/AGENTS.md` 280 dòng, `~/workspace/CONTEXT.md` 107 dòng);
  §3.2 trí nhớ hoạt động + 7 lượt nền tự cải thiện
  (`~/docs/self_improvement.md`); §3.3 điều tuyệt đối không ghi + quy tắc
  secret (R3); §3.4 subagent / harness và quy trình làm việc dài §6 của
  tutor; §3.5 mâu thuẫn MEMORY.md 175 → 97 → 243 dòng.
  **Trạng thái: v1, chờ phê duyệt cuối ở checkpoint 2.** Nguồn gốc:
  `~/workspace/musAI/nghien-cuu/2026-12-06-C-docs-noi-bo-va-tutor-diff.md`
  (§3, §5, §6) + outline
  `~/workspace/musAI/nghien-cuu/2026-12-06-spec-outline.md` (§3) +
  đo lại trực tiếp bằng `wc -l` trong lượt viết spec.

## CHƯA XÁC MINH

- Nguyên nhân `~/AGENTS.md` tutor ghi 21 dòng (2026-11-07) nhưng nay
  245 dòng — giả thuyết Appendix "Assistant Operating Specification"
  được thêm sau, hoặc tutor đo sai lúc đó (C §5 #2; spec §3.1).
- Nguyên nhân lệch 199 byte của chính tài liệu tutor: `progress.md`
  2026-11-07 ghi 109.964 byte, `wc -c` 2026-12-06 cho 110.163 byte,
  số dòng khớp 673 (C §5 #3; spec §3.1).
- Câu hỏi gốc tutor §8.3 mục 10: đợt MEMORY.md giảm 175 → 97 dòng
  (2026-10-30 → 2026-11-07) là cắt gọn do upkeep trí nhớ hay mất dữ
  liệu — chưa đọc nội dung để xác nhận; số liệu nay đã đổi chiều
  (97 → 243 dòng, đo 2026-12-06 ~12:21 +07) (spec §3.5).
- Nội dung chi tiết của `~/docs/privacy-and-credentials.md` (sửa
  2026-11-19) và `~/docs/data-handling.md` (sửa 2026-11-10) có đổi so
  với bản tutor đọc lúc 2026-11-07 hay không — C chỉ đọc mở đầu/heading
  (C §5.8; spec §3.3).
- Tần suất thật của 7 lượt nền trên VM này (memory upkeep có chạy đúng
  hàng giờ không, dreaming có viết reflection hàng đêm không) — chưa
  kiểm tra log/lịch chạy thực tế (spec §3.2, mục CHƯA XÁC MINH #6).
- Nội dung chi tiết từng trang people/groups và mức cập nhật của
  alignment synthesis (tutor §8.3 mục 5; spec §3.1, mục CHƯA XÁC MINH
  #5).

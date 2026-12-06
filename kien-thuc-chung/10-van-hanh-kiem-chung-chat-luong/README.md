# 10 — Vận hành, kiểm chứng, chất lượng

**Hỏi gì:** Kiểm chứng một tính năng / một bản build ra sao (E2E trên
browser thật, QC, audit log JSONL), lỗi thì khôi phục thế nào (retry
deployment, rollback, kiểm tra lại sau thay VM), "AI slop" nhận biết ra
sao, log nào là ground truth khi trí nhớ và log lệch nhau?

**Nguồn đọc đầu tiên:**
`~/workspace/ideas/museai-vm-scan-reconcile-optimize-system-architecture/`,
skill `e2e-verification`, skill `log-investigator`,
`~/workspace/custom-skills/open-code-review-delegate/`.

**File nghiên cứu trong nhóm này:**

- `2026-12-06-spec-day-du.md` — spec đầy đủ nhóm 10 (bước E, spec MuseAI v1), viết ngày 2026-12-06 từ 5 lượt nghiên cứu A–E cùng ngày: phương pháp đo (§10.1), lịch sử tài liệu (§10.2), bảng đối chiếu số liệu 3 thời điểm (§10.3), 10 mâu thuẫn giữa các nguồn (§10.4), những gì tutor thiếu và trạng thái xử lý (§10.5), sự cố trong lượt nghiên cứu (§10.6), danh sách CHƯA XÁC MINH hợp nhất 52 mục (§10.7), quy tắc cập nhật spec (§10.8). **Trạng thái: v1, chờ phê duyệt cuối ở checkpoint 2.**

## CHƯA XÁC MINH

- **Tổng hợp nhất của nhóm: 52 mục CHƯA XÁC MINH (U-01–U-52)** — xem §10.7 trong `2026-12-06-spec-day-du.md` (mục này đồng thời là mục CHƯA XÁC MINH cuối file của spec đó). Gộp và khử trùng từ A §9 (12 mục) + B (19 mục) + C (12 mục) + D (7 mục chưa xác minh; 1 mục đã chốt — tên ưu tiên cho display name, ĐÃ CHỐT 2026-12-06 11:43, xem hồ sơ D §7, không tính vào tổng) + E (7 mục). Đây là checklist nợ kiểm chứng cho các lượt nghiên cứu sau, không phải lỗi của spec.
- Các mục lớn nhất trong 52 mục: trạng thái kết nối của toàn bộ 215 connector hệ thống + 15 custom connector chưa kiểm tra (U-02); toàn văn trang platform.muse.ai/docs chưa đọc được (U-22); validator số custom skill dùng được chưa chạy lại (U-12); extension nào chặn platform.muse.ai chưa xác định được (U-47); manifest thật của extension Muse trên máy user chưa đọc được (U-46); Việt Nam có đủ điều kiện dùng Muse Mail không (U-40).
- Ngoài 52 mục trên, còn 5 quyết định chờ user chốt ở checkpoint D (D-Q1 thuật ngữ "custom skill", D-Q2 6 mục B chưa xác minh, D-Q3 nhóm 07+08, D-Q4 status check 230 connector, D-Q5 phạm vi chương Connector Platform) — xem §10.7b trong file spec; chúng là quyết định về phạm vi, không tính vào tổng CHƯA XÁC MINH.

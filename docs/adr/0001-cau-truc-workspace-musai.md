# ADR-0001: Cấu trúc workspace musAI

- **Ngày:** 2026-12-06
- **Người quyết:** user (yêu cầu tạo workspace `~/workspace/musAI` để nghiên cứu toàn bộ kiến trúc nghiệp vụ về MuseAI, VM MuseAI)
- **Trạng thái:** Accepted

## Bối cảnh

Trước 2026-12-06, kiến thức về MuseAI nằm rải rác: tài liệu kiến trúc ở
`~/workspace/tutor/kien-truc-he-thong-muse-ai.md`, lượt cập nhật ở
`~/workspace/ideas/muse-ai-kien-truc-cap-nhat-2026-11-07/`, tài liệu kỹ thuật
2026-10-28 ở `~/workspace/ideas/muse-ai-kien-truc-va-tro-ly-ca-nhan/`,
snapshot VM ở `~/workspace/AGENTS.md`, goal bàn giao ở
`~/workspace/goals/muse-ai-architecture-documentation/`. Không có một
workspace duy nhất làm hub nghiên cứu "kiến trúc nghiệp vụ" — tức là không
chỉ kỹ thuật chạy như thế nào, mà còn: ai dùng, dùng để làm gì, luồng việc
end-to-end, mô hình kinh doanh, bảo mật và vận hành.

## Quyết định

1. Tạo workspace `~/workspace/musAI` (đúng tên user đặt, giữ nguyên chữ hoa/thường).
2. Cấu trúc: 1 folder kiến thức chung `kien-thuc-chung/` chia 10 nhóm
   (`01`–`10`, xem `kien-thuc-chung/README.md`) + folder `nghien-cuu/` ghi
   log từng lượt + `docs/adr/` cho quyết định khó đảo.
3. File context theo mẫu `miniapp-zalo` (đã chứng minh 2026-11-28):
   `AGENTS.md` (SSOT cách làm việc), `CONTEXT.md`, `CONTEXT-MAP.md`,
   `GLOSSARY.md`, `CLAUDE.md`, `README.md`.
4. Trỏ tới, không copy: tài liệu tutor, goal, `~/workspace/AGENTS.md` và
   các lượt nghiên cứu cũ giữ nguyên chỗ cũ; workspace này chỉ trỏ đường
   dẫn tới chúng.

## Hệ quả

- Nghiên cứu mới về MuseAI viết trong `kien-thuc-chung/NN-<nhom>/`, log
  lượt nghiên cứu trong `nghien-cuu/`.
- Thêm nhóm kiến thức mới cần ADR hoặc quyết định ghi trong `nghien-cuu/`
  — không tự thêm thư mục theo phỏng đoán.
- Tạo workspace không phê duyệt bất kỳ bước nghiên cứu, sửa tài liệu,
  cài skill, tạo cron hay chi tiền nào.

## Các phương án đã cân nhắc

- **Nhét vào `~/workspace/tutor/`:** bỏ — tutor là thư mục tài liệu học,
  không phải hub nghiên cứu nghiệp vụ + kinh doanh.
- **Nhét vào goal `muse-ai-architecture-documentation`:** bỏ — goal sở hữu
  tài liệu bàn giao (2 tài liệu), không sở hữu nghiên cứu nền.
- **Copy toàn bộ tài liệu cũ sang đây:** bỏ — sẽ drift (2 bản lệch nhau);
  trỏ tới là đúng.

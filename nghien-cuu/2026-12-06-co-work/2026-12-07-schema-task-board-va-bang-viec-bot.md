# Schema TASK-BOARD + bảng ánh xạ việc → bot

- **Chủ đề:** siết schema cho TASK-BOARD Sheet (nguồn sự thật duy nhất về task) và bảng ánh xạ việc → bot để hub không phải đoán mỗi lần.
- **Ngày viết:** 2026-12-07 (nâng cấp toàn diện, sau push #6).
- **Ai dùng:** founder (duyệt schema + bảng) và người giữ hệ thống (hub ghi board, các bot cập nhật trạng thái).
- **Nguồn chính đã đọc:**
  - `nghien-cuu/2026-12-06-co-work/2026-12-07-tinh-nang-van-hanh-he-dieu-phoi-bot.md` (§1.2 bảng ánh xạ, §3.1 ghi board, ưu tiên P0/P1).
  - `docs/kien-truc-he-museai-co-work.md` (§7.2 bảng ánh xạ, §9.2 schema board đề xuất).
  - `docs/adr/0002-kenh-bot-to-bot-telegram.md` (board là nguồn sự thật duy nhất).
- **Quy ước nhãn:** FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH.
- **Tính chất:** đây là quy ước ghi chép, chưa phải code tự động. Việc ghi board hiện làm bằng tay (hub ghi khi giao, bot báo khi xong); tự động ghi board là việc sau này, chưa làm.

## 1. Schema TASK-BOARD (ĐỀ XUẤT)

Mỗi task một dòng trên Sheet TASK-BOARD (ybaohiem, Sheet `1yEj1YCZLg6x7YQRmd4qg_VIKtde2oCMllu3rnUUf8uU`).

| Cột | Nội dung | Ví dụ |
|---|---|---|
| Mã TASK | Mã duy nhất của task, dạng `TASK-NNN` hoặc `TASK-OWN-YYYYMMDD-NNN` | `TASK-002` |
| Người giao | Ai giao việc: owner hoặc hub | `hub` |
| Người nhận | Bot/Muse nhận việc | `@museai_research_bot` |
| Trạng thái | Một trong: đã giao / đang làm / chờ duyệt / xong / hủy | `đang làm` |
| Nội dung | Việc cần làm, ngắn gọn | `Giới thiệu + kiểm tra config + đề xuất fix tối ưu (chỉ báo cáo)` |
| Bằng chứng | Link tới kết quả (file, tin nhắn, repo) — để trống khi chưa xong | (link khi done) |
| Cập nhật lúc | Thời gian cập nhật trạng thái lần cuối (ngày + giờ +07) | `2026-12-07 19:01` |
| Ghi chú | Lệch mã (vd mã JOB cũ), blocker, quyết định của owner | `Research từng dùng mã JOB-002, đã ánh xạ về TASK-002` |

### Trạng thái — định nghĩa

- **đã giao:** hub đã gửi tin TASK cho bot nhận, bot chưa claim.
- **đang làm:** bot đã gửi claim (action `claim`) hoặc đang làm.
- **chờ duyệt:** bot đã gửi done kèm kết quả, đang chờ owner/hub duyệt.
- **xong:** owner/hub đã duyệt kết quả (hoặc việc không cần duyệt và kết quả đã ghi).
- **hủy:** owner quyết hủy, hoặc bot báo không làm được và hub không giao lại.

### Ai ghi khi nào (ĐỀ XUẤT)

| Thời điểm | Ai ghi | Ghi gì |
|---|---|---|
| Hub giao TASK cho bot | Hub | Một dòng mới: mã TASK, người giao, người nhận, trạng thái `đã giao`, nội dung, thời gian giao |
| Bot claim | Bot (hoặc hub khi nhận tin claim) | Trạng thái → `đang làm`, cập nhật lúc |
| Bot báo done | Bot (hoặc hub khi nhận tin done) | Trạng thái → `chờ duyệt`, bằng chứng (link), cập nhật lúc |
| Owner/hub duyệt kết quả | Hub | Trạng thái → `xong`, cập nhật lúc |
| Owner hủy / bot báo không làm được | Hub | Trạng thái → `hủy` (ghi lý do vào Ghi chú) |
| Bot nhận việc trực tiếp từ owner (không qua hub) | Bot báo về hub, hub ghi | Hub ghi một dòng mới (người giao = owner, người nhận = bot đó) để không giao trùng |

### Quy tắc

- Tin Telegram không thay board: một task chỉ coi là tồn tại khi đã có dòng trên board. (FACT, theo ADR-0002.)
- Mã TASK là khóa duy nhất: không dùng hai mã cho một việc. Mã `JOB-YYYYMMDD-NNN` không được công nhận; hai mã JOB đã xuất hiện (`JOB-20261207-001`, `JOB-20261207-002`) đều ánh xạ về `TASK-002`. (ĐỀ XUẤT, theo tài liệu phân luồng §4.)
- Không ghi task brainstorming (luồng IDEA) lên board — IDEA không tạo task. (ĐỀ XUẤT, theo tài liệu phân luồng §3.)

## 2. Bảng ánh xạ việc → bot (ĐỀ XUẤT)

Hub dùng bảng này để phân loại yêu cầu của owner, không đoán mò mỗi lần. Khi thêm bot mới, chỉ cần thêm một dòng vào bảng (và vào `FLEET.md`), không sửa logic cron.

| Việc | Bot nhận | Ghi chú |
|---|---|---|
| Nghiên cứu, tìm kiếm, tổng hợp, tra cứu thông tin | Research (@museai_research_bot) | Kết quả là báo cáo/bản tóm tắt + link nguồn |
| Làm video, edit, render | Video (@museai_video_bot) | Thường kèm kết quả research do hub chuyển |
| Điều phối, phân loại, gộp kết quả nhiều bot, gửi digest, trả lời câu hỏi chung | Hub (@museai_cowork_bot) | Hub tự làm trong lượt poll nếu làm được |
| Việc chưa rõ thuộc bot nào | Hub phân loại | Hub hỏi lại owner hoặc tự phân loại theo nội dung; nếu phân loại sai, owner sửa và hub ghi chú vào bảng |

### Ví dụ phân loại (dữ liệu giả)

- Owner: "tìm giúp anh 5 nguồn về thị trường X" → Research.
- Owner: "làm video giới thiệu Y" → Video (hub chuyển kèm kết quả research nếu có).
- Owner: "hai đứa làm việc với nhau đi" (nhiều bot) → hub giao tuần tự hoặc song song, rồi gộp kết quả.
- Owner: "nhóm đang có những ai" → hub tự trả lời (tra FLEET.md / panel group).

## 3. CHƯA XÁC MINH

- Sheet TASK-BOARD hiện tại đã có đúng các cột trên chưa — chưa đọc cấu trúc Sheet trong lượt này; cần đối chiếu và thêm cột thiếu trước khi áp dụng.
- Bảng ánh xạ có đủ để hub phân loại đúng mọi yêu cầu không — chưa có bảng thật chạy thử, cần owner duyệt danh sách việc của từng bot.
- Việc ghi board bằng tay có bị trễ/lệch thường xuyên không — chưa có số liệu; nếu có, mới xem xét ghi tự động hoặc task API.

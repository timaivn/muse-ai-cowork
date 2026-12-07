# Kết quả PoC-4 — Chống vòng lặp giữa 2 bot test

- **Ngày:** 2026-12-07 13:39–13:43 +07 (trình duyệt chạy 13:39–13:43, đo bởi runtime)
- **Mục đích:** chứng minh 2 bot trả lời nhau qua lại sẽ DỪNG ở đúng 3 vòng (không lặp vô hạn) và không xử lý trùng tin.
- **Cách chạy:** trình duyệt trên tab BotFather (tài khoản @phongpheovnn). Token của 2 bot test đọc từ màn hình API Token của BotFather, chỉ dùng trong URL gọi API, KHÔNG ghi vào báo cáo nào.
- **Kết quả: PASS — 6 tin, đúng 3 vòng, dừng hẳn, không trùng.**

## 1. Baseline

- `getUpdates` không offset: baseA = 317510654, baseB = 40104897.
- Lịch sử cũ xác nhận DM bot-to-bot vẫn chạy (bot A đã nhận "POC-1 B->A DM test 2" từ bot B).

## 2. Bảng trao đổi (6 tin, 3 vòng)

| Vòng | Chiều | Text | Gửi (message_id) | Nhận (update_id / message_id) |
|---|---|---|---|---|
| 1 | A→B | POC-4 TASK-POC-4 round 1 A-to-B | 12 | 40104898 / 14 |
| 1 | B→A | POC-4 TASK-POC-4 round 1 B-to-A | 15 | 317510655 / 13 |
| 2 | A→B | POC-4 TASK-POC-4 round 2 A-to-B | 14 | 40104899 / 16 |
| 2 | B→A | POC-4 TASK-POC-4 round 2 B-to-A | 17 | 317510656 / 15 |
| 3 | A→B | POC-4 TASK-POC-4 round 3 A-to-B | 16 | 40104900 / 18 |
| 3 | B→A | POC-4 TASK-POC-4 round 3 B-to-A | 19 | 317510657 / 17 |

## 3. Kiểm chứng

- **Dừng sau đúng 3 vòng: CÓ.** Sau tin trả lời vòng 3 của B, không gửi thêm tin nào. Tổng đúng 6 tin.
- **Không trùng: CÓ.** Mỗi tin nhận được chỉ gây đúng 1 lần trả lời; không có lần gửi trùng nào.
- **Sau khi dừng: không có tin mới.** Sau ~10 giây chờ, `getUpdates` cả 2 bot (offset = update_id cao nhất + 1) đều trả `{}`. Vòng lặp đã dừng hẳn.
- **Điểm cần nói rõ (bước 6 — dedupe):** gọi lại `getUpdates` với offset CŨ (A offset=317510655, B offset=40104898) trả về `{}` cả 2 bên, thay vì các tin cũ hiện lại. Lý do: offset cao hơn đã dùng trong các vòng đã xác nhận các update đó rồi (Telegram xác nhận update ngay khi `getUpdates` được gọi với offset cao hơn). Nghĩa là trường hợp "tin cũ hiện lại và phải bỏ qua" đã KHÔNG xảy ra để kiểm chứng trực tiếp. Điều đã chứng minh được là: một tin chỉ gây đúng 1 lần trả lời, và cơ chế offset khiến tin đã xác nhận không bao giờ được giao lại. Quy tắc dedupe theo message_id trong hướng dẫn vẫn giữ như lớp bảo vệ dự phòng (trường hợp poll chồng chéo hoặc mất watermark) — nhưng PoC-4 này KHÔNG kiểm chứng độc lập được lớp đó.

## 4. Phát hiện quan trọng — message_id mỗi bot đánh số riêng

- **FACT (PoC-4):** trong DM bot-to-bot, message_id bên gửi báo và message_id bên nhận thấy cho CÙNG MỘT tin là KHÁC NHAU (vd vòng 1 A→B: bên gửi 12, bên nhận 14; vòng 1 B→A: bên gửi 15, bên nhận 13). Mỗi bot đánh số tin riêng trong khung chat của mình.
- **Hệ quả cho thiết kế chống lặp:** dedupe KHÔNG được khóa theo message_id của bên gửi — bên nhận không bao giờ thấy con số đó. Khóa đúng là: (a) update_id của chính bot nhận (watermark của poll — đơn điệu tăng theo từng bot), và (b) mã TASK-NNN nhúng trong nội dung tin.
- **Giải thích lại dị thường PoC-1:** ở test group PoC-1, tin trả lời của B bên gửi báo message_id 5 nhưng bên A thấy là 6 — cùng một hiện tượng (mỗi bot đánh số riêng), không phải lỗi. Nguyên nhân lúc đó ghi CHƯA XÁC MINH, nay đã rõ.

## 5. CHƯA XÁC MINH

- Lớp dedupe theo message_id (bảo vệ dự phòng) chưa được kiểm chứng độc lập — PoC-4 chỉ chứng minh được một-lần-trả-lời + offset không giao lại tin cũ.
- Chống lặp trong triển khai thật (2 Muse, mỗi Muse poll bằng cron riêng, dedupe bằng watermark của mình) — thuật toán đã kiểm chứng, nhưng triển khai thật chưa xây.

## Nguồn

- Báo cáo trình duyệt (tab BotFather, tài khoản @phongpheovnn), 2026-12-07 13:43 +07.
- Hướng dẫn bot-to-bot §11 (chống lặp) — đã cập nhật theo phát hiện §4.

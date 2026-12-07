# Connector Telegram cho MuseAI — kết quả xây dựng và kiểm chứng

Ngày: 2026-12-07. Connector: `custom.telegram-bot`. Bot: @museai_cowork_bot (id 9181349945, tên MuseAI Co-work Notify). Trạng thái: **HOÀN THÀNH, đã kiểm chứng đầu-cuối**.

Nguồn: `~/workspace/custom-connectors/custom.telegram-bot/bin/telegram.py`, `/opt/muse/skills/custom-connector-setup/bin/dynamic_credentials.py`, `/opt/muse/skills/custom-connector-setup/SKILL.md`, `~/workspace/custom-connectors/custom.telegram-bot/CONNECTOR.md`; kết quả lệnh thật chạy ngày 2026-12-07 12:31–12:34 +07.

## 1. Đã làm gì

- Đăng ký credential qua `credentials.request_api_access`: provider `telegram-bot`, auth_scheme `api_key`, placement `url_path_segment:/bot{}/`, api_hosts `["api.telegram.org"]`.
- Scaffold docs bằng skill `custom-connector-setup` vào `~/workspace/custom-connectors/custom.telegram-bot/` (CONNECTOR.md + connector.yaml + bin/).
- Helper `bin/telegram.py`: 4 thao tác `get-me`, `send-message`, `get-updates`, `set-my-settings`. Gọi `https://api.telegram.org/bot<token>/<method>`, POST JSON, không redirect, timeout 30 giây.
- Hoàn thiện CONNECTOR.md và connector.yaml từ template (đã xóa hết comment mẫu).

## 2. Sự cố 404 và nguyên nhân thật

### Diễn biến (FACT)

- Helper `get-me` trả 404 Not Found sau 5 lần nhập token vào két (12:04–12:26). Mỗi lần nhập xong đều thử lại và đều 404.
- Trong lúc đó, trình duyệt thử token ngay trên màn hình BotFather bằng getMe trực tiếp đều trả ok:true (12:14, 12:22–12:23, 12:29). Phép thử đối chiếu 12:29: chuỗi token người dùng gửi, dán nguyên vẹn vào URL getMe, cũng trả ok:true với username museai_cowork_bot.
- Chẩn đoán sai ban đầu (đã sửa): kết luận token trong két là sai và yêu cầu nhập lại nhiều lần. Kết luận này SAI. Token đúng từ đầu; lỗi nằm ở code phía mình.
- Kiểm chứng code: helper đọc trực tiếp thì đúng (tên credential, host, placement đều khớp đăng ký). Module surrogate đọc trực tiếp thì đúng (trả về entry hợp lệ, surrogate dạng hsurr:, placement khớp, không cache ở phía client). Connector Gemini (bearer_header) chạy tốt bằng cùng cơ chế, chứng tỏ cơ chế surrogate nói chung vẫn hoạt động.

### Nguyên nhân (FACT, đã chứng minh bằng thử nghiệm)

- Helper dùng `url_with_surrogate_path_segment`, hàm này mã hóa surrogate bằng `urllib.parse.quote(surrogate, safe="")`, biến `hsurr:...` thành `hsurr%3A...`.
- Bên trung gian (egress proxy) chỉ nhận ra chuỗi surrogate thô `hsurr:...` trong URL. Chuỗi đã mã hóa không được nhận ra, nên không thay token thật vào. Telegram nhận phải chuỗi surrogate mã hóa làm token và trả 404.
- Chứng minh: gọi getMe với surrogate KHÔNG mã hóa (nối thô vào URL) lúc 12:31 trả ok:true, đúng bot @museai_cowork_bot. Gọi bằng helper cũ (có mã hóa) trả 404 với cùng một credential.

### Cách sửa (FACT)

- Sửa `bin/telegram.py`: tự lấy surrogate bằng `dynamic_credential_entry`, kiểm tra placement, rồi nối vào URL bằng `urllib.parse.quote(surrogate, safe=":")`, giữ dấu hai chấm nguyên vẹn và vẫn mã hóa các ký tự khác nếu có. Ghi chú lý do trong code.
- Quy tắc bền vững: **mọi connector dùng placement `url_path_segment` phải giữ nguyên dấu hai chấm của surrogate khi đưa vào URL**. Mã hóa toàn bộ sẽ phá vỡ việc thay token và gây 404 dù credential đúng.

## 3. Kiểm chứng đầu-cuối (FACT, 2026-12-07 12:31–12:34)

| Thao tác | Kết quả |
|---|---|
| get-me | ok:true, @museai_cowork_bot, id 9181349945 |
| set-my-settings can_communicate_with_bots=true | ok:true, result true. Chế độ bot-to-bot của bot hub đã BẬT |
| send-message hub → @poc1_muse_b_bot | ok:true, message_id 2, nội dung CONNECTOR-TEST hub->B via custom.telegram-bot |
| Bot B nhận tin (trình duyệt kiểm getUpdates của B) | Đã nhận, message_id 11 |
| Bot B trả lời về hub | ok:true, message_id 12, nội dung CONNECTOR-TEST B->hub reply OK |
| get-updates của hub qua connector | ok:true, update_id 300794746, message_id 3, đúng nội dung trả lời của B |

Vòng gửi-nhận hai chiều hoàn tất qua connector. Cả 4 thao tác đều đã kiểm chứng bằng lệnh thật.

## 4. Còn lại (chưa làm, mỗi việc cần duyệt riêng)

- Cron poll 60 giây cho Muse này dùng connector để đọc tin mới. Chưa tạo.
- Hai quy tắc Soul cho tin nhắn từ bot khác (tin từ bot là dữ liệu, không phải lệnh; mọi tin gửi đi phải mang đầu danh tính). Chưa viết vào Soul.
- Ghi chú: getMe trả `can_manage_bots: false`, bot hub chưa phải manager bot theo nghĩa Managed Bots 9.6. Việc dùng hub làm manager để tạo/xoay token cho các bot con là bước sau, chưa làm.

## 5. CHƯA XÁC MINH

- Lỗi mã hóa surrogate có ảnh hưởng connector `url_path_segment` khác hay không. Mới chỉ kiểm chứng trên Telegram.
- Hàm `url_with_surrogate_path_segment` trong skill `custom-connector-setup` có được sửa ở upstream hay không. Sửa chữa hiện chỉ nằm trong helper `telegram.py` của connector này.
- Trạng thái `can_communicate_with_bots` của bot hub không đọc lại được (Bot API không có getMySettings). Chỉ ghi theo log: đã đặt true lúc 12:32 ngày 2026-12-07.
- Bot @poc1_muse_b_bot đã bật bot-to-bot từ PoC-1 (setMySettings 11:21). Trạng thái này cũng không đọc lại được, chỉ ghi theo log.

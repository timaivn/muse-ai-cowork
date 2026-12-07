# Review: chigwell/telegram-mcp — có dùng cho co-work MuseAI được không?

- Nguồn đọc: https://github.com/chigwell/telegram-mcp (README toàn văn, commit `629c950`, đọc 07/12/2026 12:06 +07).
- Kết luận ngắn: **KHÔNG dùng cho fleet co-work. Giữ connector Bot API trực tiếp (`custom.telegram-bot`) đã làm.**

## 1. Nó là gì

- MCP server chạy bằng Telethon (MTProto client), 80+ tool: đọc/gửi/sửa/xóa tin, quản lý group/channel, contacts, media, poll, reaction, bấm inline button, export lịch sử chat, tra cứu số điện thoại, lịch sử cuộc gọi, phiên âm voice.
- Dự án nghiêm túc: 2.150 sao, 560 fork, 861 commit, 241 release, Apache-2.0, tạo 20/03/2025, CI + coverage gate 80%.
- Transport: stdio (mặc định, 1 process/client), streamable HTTP (server chung `127.0.0.1:8765/mcp`, Bearer token tùy chọn), SSE cũ. Có Docker (server chung được khuyên).
- An toàn làm khá kỹ: giới hạn mặt tool (`TELEGRAM_EXPOSED_TOOLS=read-only/all/none±...`), allowlist chat, file-path roots (mặc định cấm), flood gate (gửi 30/phút...), chống prompt injection (JSON có cấu trúc, `sanitize_user_content`, annotation MCP, mô tả tool cảnh báo không coi field Telegram là chỉ thị), khóa session chống `AuthKeyDuplicatedError`, kiểm tra `TELEGRAM_EXPECTED_USERNAME`, hỗ trợ proxy, đa tài khoản.

## 2. Điểm quyết định: nó đăng nhập BẰNG TÀI KHOẢN NGƯỜI, không phải bot

- Auth duy nhất trong tài liệu: `TELEGRAM_API_ID` + `TELEGRAM_API_HASH` (lấy ở my.telegram.org/apps) + `TELEGRAM_SESSION_STRING` (tạo bằng QR hoặc số điện thoại + mã xác minh).
- Từ `bot_token` xuất hiện **0 lần** trong toàn bộ README — không có đường đăng nhập bằng bot token.
- Chính tài liệu Security Notes ghi: "A Telegram session string grants access to the account it belongs to" — session string cho toàn quyền tài khoản đó.
- Dòng troubleshooting: "Bot-only tool rejected: regular user accounts cannot manage bot command settings" — xác nhận đây là client tài khoản người.

## 3. Vì sao không hợp kiến trúc co-work (phương án 1 đã chốt)

1. **Mất danh tính từng Muse.** Thiết kế co-work yêu cầu 1 Muse = 1 bot, mọi tin mang `[from: tên Muse/vai trò | TASK-NNN]` để audit theo người. Với telegram-mcp, Muse gửi tin **dưới tên tài khoản của user (Phong)** — người đọc group không phân biệt được tin của Muse nào, audit theo người vỡ.
2. **Quyền quá lớn (ngược least privilege).** Bot token chỉ điều khiển được 1 bot. Session người dùng đọc được mọi chat/DM, quản lý group, contacts, lịch sử cuộc gọi, xóa tin... Tài liệu tự thừa nhận: giới hạn tool "is not a Telegram session sandbox" — session vẫn giữ toàn quyền trong process. Cho mỗi Muse nhân viên cầm session kiểu này là đi ngược nguyên tắc tối thiểu của doc 05/doc 06.
3. **Không tham gia được bot-to-bot.** Bot-to-bot là tính năng của Bot API (bot bật `can_communicate_with_bots`). Một client Telethon chỉ là "người dùng nhắn cho bot" — không trở thành 1 bot trong fleet, kết quả PoC-1/PoC-2 không chuyển sang được.
4. **Vận hành nặng hơn hẳn.** Cần server chạy dài (stdio mỗi client, hoặc HTTP server chung, hoặc Docker) + babysit session: session bị cắt thì phải tạo lại bằng QR/điện thoại bên ngoài server; 2 process chung 1 session có thể làm Telegram vô hiệu session cả 2. Connector Bot API trực tiếp không cần server nào, chỉ là gọi HTTPS.
5. **Rủi ro khóa tài khoản.** Tài liệu tự cảnh báo Telegram "throttles and may flag accounts that open many parallel sessions" — automation tài khoản người bị soi kỹ hơn bot.

## 4. Chỗ nó CÓ ích (phạm vi hẹp, quyết riêng sau)

- **Cho riêng founder, dùng cá nhân** (không phải fleet): đọc/tóm tắt chat Telegram của chính mình, nháp trả lời chưa gửi, triage tin chưa đọc — đúng các workflow mẫu trong thư mục `skills/` của repo. Chế độ `read-only` + allowlist chat hẹp.
- **Làm sidecar chỉ-đọc để quan sát** group bot-to-bot (founder đọc lưu lượng qua tool thay vì mở Telegram) — giá trị thêm thấp vì founder vốn đã là thành viên group.
- **Học mẫu an toàn của nó** để áp vào connector + Soul rule của mình: allowlist tool, allowlist chat, sanitize nội dung, flood gate, JSON schema cho tin nhiệm vụ.

## 5. Bẫy cần tránh nếu sau này đụng tới

- **KHÔNG `pip install telegram-mcp` / `uvx telegram-mcp`**: tên đó trên PyPI là project khác, không phải repo này — chính README cảnh báo nhập credential vào đó là đưa tài khoản cho code lạ. Chỉ clone từ GitHub ở tag/commit đã chốt.
- Session string / file `.session` = toàn quyền tài khoản: không commit, không đưa vào file chung, không gửi qua chat.

## 6. Đề xuất

- **Fleet co-work: không dùng telegram-mcp.** Tiếp tục `custom.telegram-bot` (Bot API trực tiếp, 1 bot/Muse, không server, không session người dùng).
- **Cá nhân founder: có thể cân nhắc sau**, chỉ ở chế độ read-only + allowlist, cần duyệt riêng (kể cả việc tạo api_id/api_hash và session string cho tài khoản @phongpheovnn).

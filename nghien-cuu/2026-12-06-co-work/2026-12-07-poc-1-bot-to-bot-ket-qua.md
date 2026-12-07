# Kết quả PoC-1 — kiểm chứng live Telegram bot-to-bot

- **Chủ đề:** PoC-1 theo §6 bước 1 trong file nghiên cứu `2026-12-07-telegram-bot-to-bot-va-slack-nghien-cuu.md` (đọc kỹ §1.2, §1.3, §1.4, §7 U-01/U-05 trước khi làm).
- **Ngày giờ chạy (lượt chuẩn bị):** 2026-12-07, 11:12–11:20 +07 (04:12–04:20 UTC).
- **Phê duyệt:** user duyệt lúc 11:10 +07: "Chốt phương án 1, chạy PoC-1 (2 bot test)".
- **Trạng thái tổng: CHƯA HOÀN THÀNH — TẮC Ở BƯỚC 1 (BROWSER).** Không bot test nào được tạo, không lần test DM/group nào được chạy, U-01 và U-05 chưa có câu trả lời. Lý do + việc đã làm xong nằm dưới đây. Không có token nào được tạo/nhận/ghi trong lượt này.

## 1. Việc đã làm được (không cần browser)

### 1.1 Kiểm tra mạng VM → Bot API: PASS

- `curl https://api.telegram.org/bot123456:INVALID/getMe` trả về đúng JSON của Telegram: `{"ok":false,"error_code":401,"description":"Unauthorized"}` (HTTP 401). Tức VM tới được `api.telegram.org` qua egress proxy, Bot API phản hồi bình thường. Bước 2 (curl test) sẽ chạy được ngay khi có token thật.
- Công cụ sẵn có: `curl`, `jq`, `python3` đều có trên VM.

### 1.2 Kiểm tra đường tạo bot không qua browser: KHÔNG CÓ

- Bot API không có method tạo bot (chỉ @BotFather tạo được).
- VM không có telethon/pyrogram/telegram-cli hay tool Telegram nào (`pip3 list` + `python3 -c "import telethon/pyrogram"` đều lỗi; `which telegram-cli` không có). Đường MTProto user-API cũng cần api_id/api_hash + xác thực số điện thoại của user — không có trong phạm vi task, không thử.
- Kết luận: tạo bot test **chỉ còn đường duy nhất là Telegram Web qua browser task (Muse for Chrome)** — và subagent không vận hành được trình duyệt. Phần này bàn giao cho parent ở §2.

### 1.3 Script test Bước 2–3 đã chuẩn bị sẵn

- File script: `/tmp/poc1_test.sh` (lưu tạm, không phải file bàn giao — toàn bộ lệnh cũng chép lại trong §3 dưới đây để lượt chạy sau không phụ thuộc /tmp).
- Script nhận token qua biến môi trường (`POC_A_TOKEN`, `POC_B_TOKEN`), **không bao giờ in token ra màn hình/log** (mọi request log đều che token, chỉ ghi URL đã bỏ token + body).
- Script làm đúng các bước trong task: getMe 2 bot → A sendMessage DM tới `@username B` → B getUpdates → B sendMessage DM tới `@username A` → A getUpdates → group mention `/task@B` → B getUpdates → A gửi tin thường → B reply (`reply_to_message_id`) → A getUpdates. Nhóm chạy Bước 3 chỉ khi có `POC_GROUP_ID`.

## 2. PHẦN BỊ TẮC — Bước 1: tạo 2 bot test + bật mode (CẦN BROWSER TASK CỦA PARENT)

Parent cần giao browser task (Muse for Chrome, Telegram Web https://web.telegram.org/a/, phiên @phongpheovnn đã đăng nhập) làm đúng các việc sau. Đây là brief đầy đủ, không cần tra thêm:

1. Mở @BotFather → `/newbot` → tên hiển thị **"PoC Muse A"**, username thử `poc1_muse_a_bot` (nếu đã có người dùng thì đổi hậu tố số, ví dụ `poc1_muse_a1_bot`, và **ghi đúng username cuối cùng tạo được**).
2. Mở @BotFather → `/newbot` → tên hiển thị **"PoC Muse B"**, username thử `poc1_muse_b_bot` (cùng quy tắc đổi hậu tố nếu trùng).
3. Với **cả hai bot**: bật "Bot-to-Bot Communication Mode" qua @BotFather (tìm trong Bot Settings / `/mybots` → chọn bot → Bot Settings; **ghi đúng đường menu thực tế thấy trên màn hình** — nếu không thấy mục này thì ghi đúng những gì BotFather hiển thị và dừng lại báo, không đoán).
4. Lấy token của từng bot từ BotFather (tin nhắn `/newbot` trả về, hoặc lệnh `/token`).
5. Tạo 1 group Telegram mới tên **"PoC-1 bot-to-bot"**, chỉ thêm 2 bot test + tài khoản @phongpheovnn (để quan sát). Ghi lại group ID nếu nhìn thấy được (không bắt buộc — group ID lấy được sau từ `getUpdates`).
6. **Trả về cho parent (KHÔNG đưa token vào chat thường):** 2 username cuối cùng + 2 token (truyền qua kênh an toàn — Secure Vault / thẻ xác nhận, theo quy tắc token của task) + xác nhận mode đã bật cho cả hai bot (kèm đường menu đã thấy) + ghi chú nếu gặp lỗi gì.
7. **Nếu BotFather báo hết slot (trần 20 bot): DỪNG NGAY, ghi rõ lỗi, KHÔNG tự xóa bất kỳ bot nào** (xóa bot cần phê duyệt riêng của user). Tài khoản này đã chạm trần 1 lần ngày 2026-12-06 17:22 và user đã xóa bớt sau đó — khả năng còn slot là có, nhưng không chắc.

**Sau khi parent nhận được 2 token:** giao lại cho 1 subagent chạy tiếp Bước 2–4 với script `/tmp/poc1_test.sh` (hoặc lệnh trong §3) — token chỉ truyền qua biến môi trường trong lượt chạy đó, không ghi vào file/báo cáo/chat. Sau khi test xong: thu hồi token bằng `/revoke` qua BotFather và ghi "đã thu hồi" (không ghi giá trị token). **2 bot test KHÔNG xóa sau khi xong** — dọn dẹp là câu hỏi riêng sau; hiện tại 2 bot chưa được tạo nên chưa có gì để giữ/xóa.

## 3. Bước 2–4 sẽ chạy như thế nào (đã chuẩn bị, chưa chạy)

### Bước 2 — DM bot-to-bot bằng Bot API HTTP (curl từ VM)

- Kiểm tra mạng trước bằng `getMe` cho cả 2 bot (token sai → 401).
- Bot A `sendMessage` DM tới bot B với `chat_id` = username bot B (vd `@poc1_muse_b_bot`); ghi đúng request đã gửi (KHÔNG kèm token) + response.
- Bot B `getUpdates`: ghi `update_id`, `chat_id` thực tế, nội dung tin — xem có thấy tin của A không.
- Chiều ngược B → A y hệt.
- Trả lời U-01: (a) dạng `chat_id` chính xác ở tầng Bot API HTTP là gì; (b) có cần bot nhận từng `/start` bot gửi trước không — thử gửi DM khi chưa `/start`; nếu lỗi thì `/start` rồi gửi lại, ghi rõ cả hai lần.
- Nếu DM bằng username thất bại, thử theo thứ tự, ghi rõ từng lần: (i) `chat_id` = user ID số của bot nhận (lấy từ `getUpdates` khi bot nhận xuất hiện trong group, ghi rõ nguồn ID); (ii) gửi qua group trước rồi lấy ID từ đó.

Lệnh mẫu (token thay bằng biến môi trường, không ghi giá trị thật):

```bash
export POC_A_TOKEN='<token A>' POC_B_TOKEN='<token B>'
export POC_A_USER='poc1_muse_a_bot' POC_B_USER='poc1_muse_b_bot'
curl -s https://api.telegram.org/bot$POC_A_TOKEN/getMe
curl -s -X POST https://api.telegram.org/bot$POC_A_TOKEN/sendMessage \
  -H "Content-Type: application/json" \
  -d "{\"chat_id\":\"@${POC_B_USER}\",\"text\":\"POC-1 A->B DM test 1\"}"
curl -s -X POST https://api.telegram.org/bot$POC_B_TOKEN/getUpdates \
  -H "Content-Type: application/json" -d '{"timeout":0}'
# Chiều ngược: đổi vai A <-> B và lặp lại.
```

### Bước 3 — Test group

- Group "PoC-1 bot-to-bot" (tạo ở Bước 1 qua Telegram Web, chỉ 2 bot + @phongpheovnn).
- Mention: bot A gửi `/task@<username bot B>` vào group → bot B `getUpdates` có thấy không.
- Reply: bot A gửi 1 tin thường → bot B reply trực tiếp (`reply_to_message_id` = message_id tin của A) → bot A `getUpdates` có thấy reply không.
- Ghi rõ: bot nào cần bật mode (1 hay cả 2), bot có cần làm admin / tắt Privacy Mode không (thử với setting mặc định trước; chỉ đổi setting nếu test mặc định thất bại, và ghi rõ đã đổi gì).

### Bước 4 — Kết luận về mâu thuẫn FAQ (U-05)

- FAQ chính thức vẫn ghi "bots will not be able to see messages from other bots regardless of mode". Kết quả test live Bước 2–3 là bằng chứng quyết định: ghi rõ FAQ đúng hay trang bot-to-bot + changelog đúng, dựa trên kết quả test thật.

## 4. Kết quả hiện tại (tóm tắt)

| Hạng mục | Kết quả |
|---|---|
| Mạng VM → api.telegram.org | ✅ PASS (401 JSON đúng chuẩn Telegram với token giả) |
| Tạo 2 bot test qua BotFather | ❌ CHƯA LÀM — cần browser task của parent (§2) |
| Bật Bot-to-Bot Mode cho 2 bot | ❌ CHƯA LÀM — cùng Bước 1 |
| DM bot-to-bot (2 chiều) | ❌ CHƯA TEST — chờ token |
| Group mention / reply | ❌ CHƯA TEST — chờ token + group |
| U-01 (dạng chat_id; có cần /start?) | ❌ CHƯA CÓ CÂU TRẢ LỜI |
| U-05 (FAQ đúng hay sai?) | ❌ CHƯA CÓ CÂU TRẢ LỜI |
| Token | Không có token nào được tạo/nhận/ghi trong lượt này |
| 2 bot test | Chưa được tạo — không có gì để giữ/xóa lúc này |

## 5. CHƯA XÁC MINH

- Toàn bộ U-01–U-12 trong file nghiên cứu vẫn chưa xác minh (PoC-1 chưa chạy được bước test nào).
- Tài khoản @phongpheovnn hiện còn bao nhiêu slot bot trống — chưa biết; chỉ biết đã chạm trần 1 lần (06/12 17:22) và user đã xóa bớt sau đó. Nếu BotFather báo hết slot thì PoC-1 dừng ở Bước 1.
- Vị trí chính xác của mục "Bot-to-Bot Communication Mode" trong BotFather (Bot Settings) — chưa nhìn thấy trực tiếp; chỉ biết theo tài liệu Telegram là bật qua @BotFather.
- Script `/tmp/poc1_test.sh` chưa được chạy lần nào (chưa có token để chạy) — cú pháp chưa kiểm chứng bằng chạy thật; các lệnh curl trong §3 là lệnh chuẩn đã dùng cho bước kiểm tra mạng (chỉ khác endpoint/body).

## Nguồn

- File nghiên cứu: `~/workspace/musAI/nghien-cuu/2026-12-06-co-work/2026-12-07-telegram-bot-to-bot-va-slack-nghien-cuu.md` (§1.2, §1.3, §1.4, §6 bước 1, §7 U-01/U-05).
- Lệnh cấm dùng browser automation để đưa Muse vào Telegram (doc 03) vẫn giữ — PoC này chỉ dùng Bot API + BotFather, không có Muse nào tham gia.

## 6. Bổ sung 11:17–11:20 +07 — BotFather không có mục mode + test DM

### 6.1 Browser task tạo bot (11:13–11:17, Muse for Chrome, Telegram Web @phongpheovnn)

- **2 bot test ĐÃ TẠO XONG:** "PoC Muse A" @poc1_muse_a_bot (id 9034896641), "PoC Muse B" @poc1_muse_b_bot (id 9160940098). Username yêu cầu được chấp nhận ngay lần đầu, không cần đổi hậu tố. **Trần 20 bot KHÔNG chặn** lần này (dù 06/12 từng chặn).
- **Bot-to-Bot Communication Mode — KHÔNG CÓ trong Bot Settings.** Đường menu thực tế: /mybots → chọn bot → Bot Settings. Cả 2 bot đều chỉ hiện đúng 11 mục: Inline Mode; Secretary Mode; Allow Groups?; Group Privacy; Group Admin Rights; Channel Admin Rights; Payments; Domain; Menu Button; Configure Mini App; Paid Broadcast; « Back to Bot. Không có mục nào tên "Bot-to-Bot Communication Mode" hay tương tự.
- **Secretary Mode đã kiểm tra, KHÔNG bật (đúng):** đang tắt ở cả 2 bot. Tài liệu chính thức xác nhận đây là tính năng khác — bot làm thư ký, xử lý tin nhắn thay chủ tài khoản (core.telegram.org/bots/features, mục Secretary Mode). Bật nhầm sẽ sai tính năng.
- **Group "PoC-1 bot-to-bot" CHƯA TẠO** (dừng theo đúng lệnh khi không thấy mục mode).
- Token 2 bot đã lấy qua BotFather, chỉ dùng thoáng qua cho probe §6.3, KHÔNG ghi vào file/báo cáo/chat nào; sẽ thu hồi sau khi PoC xong. Bot @museai_cowork_bot không bị đụng tới.

### 6.2 Đối chiếu tài liệu chính thức (đọc lại 11:17–11:19, crawl 04:17 UTC)

- Trang `core.telegram.org/api/bots/bot-to-bot` và `core.telegram.org/bots/features` §Bot-to-Bot Communication đều ghi: bật *Bot-to-Bot Communication Mode* "in @BotFather" — **nhưng không ghi đường menu chính xác**, chỉ ghi chung "@BotFather".
- DM: gửi bằng `sendMessage` với `@username` bot nhận; **cần mode bật ở CẢ người gửi VÀ người nhận**, nếu không trả lỗi `USER_BOT_TO_BOT_DISABLED` (chỉ áp dụng cho private chat).
- Group: cần **ít nhất 1 bot** bật mode để nhận tin qua mention `/command@Bot` hoặc reply trực tiếp; bot có mode + admin hoặc tắt Group Privacy thì nhận được mọi tin từ bot khác trong group.
- Mâu thuẫn mới (ghi nhận, chưa có lời giải): tài liệu nói bật trong @BotFather, nhưng Bot Settings trên Telegram Web ngày 07/12 không có mục này. Khả năng: rollout dần theo tài khoản, hoặc mục chỉ hiện trên app điện thoại/desktop, hoặc ở một lệnh BotFather khác — tất cả CHƯA XÁC MINH.

### 6.3 Probe DM bằng Bot API HTTP (11:19, curl từ VM, token qua biến môi trường)

- `getMe` cả 2 bot: **OK** (đúng id + username) — token hoạt động.
- A → B `sendMessage` (`chat_id` = `@poc1_muse_b_bot`): **không trả về nội dung (response rỗng; nghi timeout 20s)**. B `getUpdates` sau đó = `[]` — B không nhận được gì.
- B → A `sendMessage` (`chat_id` = `@poc1_muse_a_bot`): **`{"ok":false,"error_code":400,"description":"Bad Request: USER_BOT_TO_BOT_DISABLED"}`**. A `getUpdates` = `[]`.
- Kết luận: DM bot-to-bot **đang bị chặn đúng như tài liệu mô tả khi mode tắt** — lỗi `USER_BOT_TO_BOT_DISABLED` là bằng chứng trực tiếp mode đang TẮT ở cả 2 bot. Đường Bot API HTTP tới được Telegram bình thường (getMe + lỗi 400 chuẩn đều về).

### 6.4 Lưu ý về script `/tmp/poc1_test.sh` (lỗi log)

- Script có lỗi: hàm `call()` in `POST $url` trong đó URL chứa token (`https://api.telegram.org/bot<TOKEN>/...`), trái với comment trong script nói "che token". **Không chạy script nguyên bản.** Probe §6.3 chạy lệnh curl trực tiếp, chỉ in nhãn đã che token + JSON response (response không chứa token).

### 6.5 Trạng thái PoC-1 sau lượt này

- **TẮC ở bước bật mode** — chưa tìm ra chỗ bật "Bot-to-Bot Communication Mode" trong BotFather. Chưa test được DM thành công hay group (cả hai đều cần mode).
- U-01 (dạng `chat_id` đúng; có cần `/start` trước không): **chưa trả lời** — bị chặn bởi mode trước khi tới bước chứng minh `@username` dùng được.
- U-05 (FAQ cũ "bot không thấy tin từ bot khác" đúng hay sai): **chưa trả lời** — cần bật mode rồi test lại mới kết luận được.
- Việc tiếp theo: tìm chỗ bật mode (thử BotFather trên app điện thoại của user, hoặc tra thêm tài liệu/blog về vị trí mục này); sau đó chạy lại probe DM + tạo group test mention/reply.

## 7. Bổ sung 11:21 +07 — BẬT MODE BẰNG API, DM CHẠY ĐƯỢC CẢ 2 CHIỀU ✅

### 7.1 Tìm ra đường bật mode: `setMySettings` (Bot API 10.5)

- Tìm kiếm 11:21 cho thấy: từ **Bot API 10.5 (22/11/2026)** bot tự đổi được setting của mình bằng method **`setMySettings`**, tham số **`can_communicate_with_bots`** (Boolean) — "Pass True to allow the bot to communicate with other bots in groups, private chats, and through business accounts". Nhiều nguồn thứ cấp độc lập đồng thuận (omni.z-api, conferbot, tg-bot-sdk, telegram-bot-api.info, gramless). Trang anchor chính thức `core.telegram.org/bots/api#setmysettings` không mở được qua trình đọc (Page not found) — tham số này xác minh bằng test live §7.2, chưa đối chiếu trực tiếp trang reference chính thức.
- **Lưu ý quan trọng (nhiều nguồn đồng thuận): KHÔNG có `getMySettings`, và `can_communicate_with_bots` KHÔNG đọc lại được qua `getMe`/`BotFullInfo`** — set xong chỉ có cách ghi log lại giá trị đã gửi. Vận hành fleet sau này phải ghi lại mỗi lần set, không trông chờ đọc lại từ Telegram.

### 7.2 Test live (11:21, curl từ VM, token qua biến môi trường, không ghi token)

- A `setMySettings {"can_communicate_with_bots":true}` → `{"ok":true,"result":true}`.
- B `setMySettings {"can_communicate_with_bots":true}` → `{"ok":true,"result":true}`.
- A → B `sendMessage` (`chat_id` = `@poc1_muse_b_bot`, text "POC-1 A->B DM test 2") → **`{"ok":true}`, `message_id` 1**, chat private với bot B.
- B `getUpdates` → **thấy tin của A** (`update_id` 40104887, `from` @poc1_muse_a_bot, text đúng).
- B → A `sendMessage` (`chat_id` = `@poc1_muse_a_bot`, text "POC-1 B->A DM test 2") → **`{"ok":true}`, `message_id` 2**.
- A `getUpdates` → **thấy tin của B** (`update_id` 317510651, `from` @poc1_muse_b_bot, text đúng).
- Toàn bộ lượt chạy 15,7 giây (lượt probe trước 39,5 giây — lần gửi A→B response rỗng ở lượt trước là trục trặc thoáng qua, không phải lỗi thật).

### 7.3 Kết luận PoC-1 — phần DM: PASS

- **DM bot-to-bot CHẠY ĐƯỢC CẢ 2 CHIỀU qua Bot API HTTP**, `chat_id` = `@username` của bot nhận.
- **U-01 ĐÃ TRẢ LỜI:** (a) dạng `chat_id` đúng ở tầng Bot API HTTP là `@username` (vd `@poc1_muse_b_bot`); (b) **KHÔNG cần bot nhận `/start` trước** — 2 bot chưa từng `/start` nhau mà tin vẫn tới.
- **U-05 ĐÃ TRẢ LỜI: FAQ cũ SAI (lỗi thời).** Câu "bots will not be able to see messages from other bots regardless of mode" không còn đúng với bot đã bật mode — test live cho thấy bot nhận thấy rõ tin từ bot khác qua `getUpdates`. Trang bot-to-bot + changelog 10.0 mới là đúng.
- **Đường bật mode đáng tin cho fleet: `setMySettings` qua API** (không cần BotFather UI). BotFather trên Telegram Web ngày 07/12 không hiện mục này — đó là thiếu sót của giao diện BotFather Web (hoặc rollout), không phải tính năng không tồn tại. Đường BotFather Mini App (nguồn thứ cấp membertel) chưa kiểm chứng trực tiếp.
- **Còn lại của PoC-1: test group** (mention `/task@Bot` + reply trực tiếp) — đang chờ tạo group "PoC-1 bot-to-bot" qua trình duyệt (đã giao 11:21), rồi chạy test bằng API và ghi kết quả vào file này.

## 8. Bổ sung 11:23 +07 — TEST GROUP: mention PASS, reply PASS (có 1 giới hạn) — PoC-1 HOÀN THÀNH

### 8.1 Group đã tạo (browser 11:21–11:23)

- Group **"PoC-1 bot-to-bot"**, id **-5156740993** (group thường, chưa phải supergroup), link mời riêng `https://t.me/+B_81WQRDGpplMDY1`. Thành viên đúng 3: Tuấn Phong (owner) + @poc1_muse_a_bot + @poc1_muse_b_bot. Không thêm ai khác; @museai_cowork_bot không bị đụng tới; không đặt avatar/mô tả/quyền đặc biệt; không gửi tin nào vào group trước test.

### 8.2 Test mention: PASS

- A gửi `/task@poc1_muse_b_bot POC-1 group mention test` vào group → `{"ok":true}`, `message_id` 4.
- B `getUpdates` → **thấy tin** (`update_id` 40104890, `from` @poc1_muse_a_bot, chat group -5156740993, entity `bot_command`, đúng text).

### 8.3 Test reply: PASS với tin đã nhận; FAIL với tin chưa nhận (giới hạn đã rõ)

- A gửi tin thường vào group → `{"ok":true}`, `message_id` 5.
- B reply vào tin 5 → **`{"ok":false,"error_code":400,"description":"Bad Request: message to be replied not found"}`** (thử 2 lần, cùng lỗi). Lý do khớp với mô hình privacy của Telegram: tin thường của bot khác (không mention, không reply) **không được giao cho B** (B không phải admin, Group Privacy đang bật mặc định) nên B không thấy tin 5 trong `getUpdates` của mình — và Telegram không cho bot reply vào một tin mà bot đó chưa từng nhận. Đây là giới hạn thật, không phải lỗi test.
- B reply vào tin 4 (tin mention mà B đã nhận) → **`{"ok":true}`**, A `getUpdates` → **thấy reply của B** (`update_id` 317510654, `reply_to_message.message_id` 4 nguyên vẹn, đúng text). **Reply trong group CHẠY ĐƯỢC** khi reply vào tin bot đã nhận.
- Lưu ý nhỏ (CHƯA XÁC MINH, không ảnh hưởng kết luận): response `sendMessage` của B ghi reply là `message_id` 5, nhưng update A nhận được ghi cùng tin đó là `message_id` 6 (cùng text, cùng thời gian, cùng `reply_to_message`) — lệch 1, chưa rõ nguyên nhân.

### 8.4 Kết luận cuối PoC-1: PASS

| Hạng mục | Kết quả |
|---|---|
| Tạo 2 bot test | ✅ PASS (11:17, không chạm trần 20 bot) |
| Bật mode bằng `setMySettings` | ✅ PASS (11:21, cả 2 bot, `result: true`) |
| DM 2 chiều (`chat_id` = `@username`) | ✅ PASS (11:21, cả 2 chiều, không cần `/start`) |
| Group mention `/task@Bot` | ✅ PASS (11:23, B thấy tin, entity `bot_command`) |
| Group reply (vào tin đã nhận) | ✅ PASS (11:23, A thấy reply, `reply_to_message` nguyên vẹn) |
| Group reply (vào tin chưa nhận) | ❌ FAIL có lý do — Telegram không cho bot reply tin nó chưa thấy (cần mention trước, hoặc bot làm admin / tắt Group Privacy mới thấy mọi tin) |
| U-01 (`chat_id`? cần `/start`?) | ✅ Trả lời: `@username` dùng được; KHÔNG cần `/start` |
| U-05 (FAQ cũ đúng hay sai?) | ✅ Trả lời: FAQ cũ SAI/lỗi thời — bot đã bật mode thấy rõ tin bot khác |

**PoC-1 hoàn thành 11:23.** Bot-to-bot qua Bot API HTTP đã chứng minh chạy được ở cả 2 bối cảnh cần cho co-work (DM + group mention/reply). Giới hạn thực tế cho thiết kế: trong group, bot chỉ reply được tin nó đã nhận (mention/reply tới nó) — muốn bot thấy mọi tin thì phải làm admin hoặc tắt Group Privacy (chưa test biến thể này; có thể làm PoC-1b nếu cần). BotFather Web không hiện mục bật mode — đường bật chính thức dùng được là `setMySettings` qua API.

## 9. Quyết định sau PoC-1 (user, 07/12 11:33)

- User chọn **giữ nguyên 2 bot test + token** để dùng tiếp cho **PoC-2** (không thu hồi token, không xóa bot/group).
- PoC-2 (theo file nghiên cứu §6): script poll `getUpdates` theo chu kỳ (vd 60 giây) trong khi bot A gửi 5 tin — đo độ trễ thực, kiểm tra không mất update nào qua offset. PoC-2 cần duyệt riêng trước khi chạy.

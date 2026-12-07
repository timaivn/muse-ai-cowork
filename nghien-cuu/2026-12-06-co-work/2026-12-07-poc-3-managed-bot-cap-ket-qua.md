# Kết quả PoC-3 — Managed bot có tính vào trần 20 bot không, và tài khoản nào sở hữu fleet

- **Chủ đề:** trả lời U-02 trong file nghiên cứu bot-to-bot (managed bot tạo qua manager bot có tính vào trần 20 bot/tài khoản Telegram không), điều kiện để một bot thành manager bot, và tài khoản Telegram nào nên sở hữu fleet bot cho co-work.
- **Ngày tra cứu:** 2026-12-07.
- **Trạng thái:** nghiên cứu tài liệu — KHÔNG tạo bot, KHÔNG chạm BotFather, KHÔNG dùng token nào, KHÔNG test live.
- **Nguồn chính đã đọc (toàn văn, ngày 2026-12-07):**
  - `core.telegram.org/api/bots/managed-bots` (tài liệu MTProto chính thức) — đọc 2026-12-07.
  - `core.telegram.org/method/bots.createBot` (trang method chính thức) — đọc 2026-12-07.
  - `core.telegram.org/api/config` (client configuration, giá trị mặc định) — đọc 2026-12-07.
  - `core.telegram.org/bots/features` §Managed Bots + §Transfer ownership (tài liệu chính thức) — đọc 2026-12-07.
  - `core.telegram.org/bots/api` (Bot API reference: `setMySettings`, `getManagedBotToken`, class `User`) — đọc 2026-12-07.
  - `core.telegram.org/bots/api-changelog` §Bot API 9.6 (2026-04-03) + §10.3 — đọc 2026-12-07.
  - Nguồn thứ cấp đối chiếu: thehype.news "Telegram Managed Bots: Build AI Agents in Two Taps"; aihola.com "Telegram Bot API 9.6 Adds Managed Bots Feature"; docs.menubuilder.cc "Limits and restrictions of Telegram"; telegram-bot-api.info "Telegram Bot API 10.5: What's New".
- **File nền đã đọc:** `2026-12-07-telegram-bot-to-bot-va-slack-nghien-cuu.md` (§1.4, §1.5, §7 U-02/U-08), `2026-12-07-huong-dan-telegram-bot-to-bot.md` (§4, §16), `2026-12-07-poc-1-bot-to-bot-ket-qua.md` (§1, §9).
- **Quy ước nhãn:** FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH (theo `~/workspace/musAI/AGENTS.md`).

## 0. Kết luận trước

- **Câu 1 — ĐÃ TRẢ LỜI (tài liệu chính thức): CÓ, managed bot tính vào trần bot sở hữu của tài khoản user đã tạo nó.** Managed bot không phải đường vòng qua trần 20 bot. Trần là 20 bot (mặc định) / 40 bot (Premium) — con số lấy từ trang config chính thức của Telegram.
- **Câu 2 — ĐÃ TRẢ LỜI (tài liệu chính thức):** một bot thành manager bot bằng cách bật "Bot Management Mode" — hoặc trong BotFather Mini App, hoặc bằng tham số `can_manage_bots` của `setMySettings` (Bot API 10.5). Bot hub @museai_cowork_bot hiện có `can_manage_bots: false` nên chưa phải manager bot, nhưng CÓ THỂ thành manager mà không cần tạo bot mới.
- **Câu 3 — ĐỀ XUẤT:** pilot 2–3 Muse cứ dùng @phongpheovnn (trần chưa phải điểm chặn ở quy mô này); quyết tài khoản fleet trước khi vượt ~15 bot. Xem §3.
- **Câu 4 — Không cần test live cho câu 1** (tài liệu chính thức đã trả lời). Việc kiểm chứng còn lại chỉ là bật manager mode cho hub và đọc lại bằng `getMe` — xem §4.

## 1. Câu 1 — Managed bot có tính vào trần 20 bot/tài khoản không? CÓ

### 1.1 Chuỗi bằng chứng (FACT, tài liệu chính thức)

1. **Managed bot vẫn thuộc sở hữu hoàn toàn của user đã tạo nó.** Trang MTProto "Managed bots" viết nguyên văn: *"A **managed bot** is a bot that is fully owned by the user that created it using `bots.createBot`. It can be managed by the user using @BotFather as for all owned bots, but it can also be managed by the **manager bot**, specified in the `manager_id` parameter of `bots.createBot`."*
2. **Tạo managed bot cũng bị chặn bởi trần "owned bots".** Trang method `bots.createBot` liệt kê lỗi: *"`BOT_CREATE_LIMIT_EXCEEDED` — The current user already owns the maximum allowed number of owned bots, as specified by `bots_create_limit_default` and `bots_create_limit_premium`; if the current user doesn't have Telegram Premium, upgrading to Premium will allow them to create more bots."* Trang MTProto "Managed bots" ghi cùng lỗi với cùng cách diễn đạt.
3. **Trần đó là trần trên số bot user sở hữu — không phân biệt đường tạo.** Lỗi nói "already owns the maximum allowed number of **owned bots**", không nói "bots created via @BotFather". Managed bot là owned bot của user tạo nó (điểm 1), nên việc tạo nó khi đã đủ trần sẽ trả về đúng lỗi này.
4. **Con số của trần (FACT, trang config chính thức):** `core.telegram.org/api/config`, mục giá trị mặc định của client configuration:
   - `"bots_create_limit_default": 20`
   - `"bots_create_limit_premium": 40`
   
   Tức một tài khoản Telegram sở hữu tối đa **20 bot** (mặc định) hoặc **40 bot** (có Premium). Tên key `double_limits__bots_create` trong trang managed-bots khớp với quan hệ gấp đôi này.

### 1.2 Đối chiếu với thực tế dự án

- **FACT (kinh nghiệm live 2026-12-06):** tài khoản @phongpheovnn đã chạm trần 20 bot ngày 2026-12-06 17:22 — BotFather từ chối `/newbot`, user phải xóa bớt bot mới tạo tiếp được. Con số 20 khớp với `bots_create_limit_default` ở trên.
- **SUY LUẬN:** BotFather từ chối `/newbot` và `bots.createBot` trả `BOT_CREATE_LIMIT_EXCEEDED` là hai mặt của cùng một trần "owned bots" — cùng một bộ đếm. Không có bằng chứng nào cho thấy tạo qua manager bot dùng một bộ đếm riêng; tài liệu nói ngược lại (điểm 1–3 ở §1.1).

### 1.3 Hệ quả thiết kế

- **Managed bot KHÔNG phải đường vòng qua trần.** Muốn fleet vượt 20 bot thì phải dùng tài khoản thứ hai (hoặc Premium để lên 40) — xem §3. Dùng manager bot chỉ tiết kiệm thao tác tạo/xoay token, không tiết kiệm slot.
- **Trần tính theo tài khoản của user XÁC NHẬN tạo bot, không tính theo manager bot.** Người mở link `t.me/newbot/{manager}/{tên}` và bấm xác nhận là người sở hữu bot mới — bot đó tính vào trần của tài khoản người đó. Manager bot có thể thuộc một tài khoản khác (tài liệu features ghi: *"You can choose an existing third-party bot as a manager"*).
- **U-02 ĐÃ TRẢ LỜI.** U-02 trong file nghiên cứu và mục §16 của hướng dẫn giờ có đáp án: CÓ, tính vào trần.

## 2. Câu 2 — Một bot muốn thành manager bot thì cần điều kiện gì?

### 2.1 Điều kiện duy nhất: cờ `bot_can_manage_bots` phải bật (FACT, tài liệu chính thức)

- Trang MTProto "Managed bots": *"The manager bot must have the `user.bot_can_manage_bots` flag set, which indicates that the bot can manage bots created by users through this flow, and can be toggled through @BotFather."* Nếu cờ chưa bật, `bots.createBot` trả lỗi `MANAGER_PERMISSION_MISSING`.
- Trang Bot API reference, mô tả method `getManagedBotToken`: *"Available for bots that enabled management of other bots in the @BotFather Mini App or using the parameter `can_manage_bots` of the method `setMySettings`."*
- Không có điều kiện nào khác trong tài liệu: không cần đăng ký, không cần whitelist, không cần gói trả phí, không cần bot phải là bot của một tài khoản cụ thể nào.

### 2.2 Hai đường bật — cả hai đều chính thức

**Đường A — BotFather Mini App (tài liệu chính thức, trang features §Managed Bots):**
> *"To make your own management bot, simply do the following: 1. Choose one of your existing bots or create a new bot via @BotFather. 2. Open the bot's settings in BotFather's MiniApp and enable 'Bot Management Mode'."*

Nguồn thứ cấp độc lập đồng thuận (thehype.news, aihola.com): mở setting của bot trong BotFather Mini App (`https://t.me/BotFather?startapp`), bật "bot management mode".

**Đường B — `setMySettings` qua Bot API (tài liệu chính thức, Bot API reference):**
- Bảng tham số của `setMySettings`: *"`can_manage_bots` | Boolean | Optional | Pass *True* to allow creating other bots that will be controlled by the bot or *False* to disallow it".*
- Tức bot tự bật cờ của chính nó bằng token của nó — cùng mẫu với cách PoC-1 đã bật `can_communicate_with_bots` (Bot API 10.5). Đường này dùng được qua connector hiện có, nhưng helper hiện tại chỉ có cờ `--can-communicate-with-bots`; muốn dùng đường B cần thêm cờ `--can-manage-bots` cho helper (việc nhỏ, chưa làm trong nghiên cứu này).

**Kiểm chứng sau khi bật (FACT):** gọi `getMe` — object trả về có trường `can_manage_bots` (`True, if other bots can be created to be controlled by the bot`, theo class `User` trong Bot API reference). Khác với `can_communicate_with_bots` (không đọc lại được), cờ này **đọc lại được** qua `getMe`.

### 2.3 Bot hub hiện tại có thành manager được không? CÓ

- **FACT (hồ sơ connector, 2026-12-07 12:31):** `getMe` của @museai_cowork_bot trả về `can_manage_bots: false` — hub hiện **không phải** manager bot.
- **SUY LUẬN:** không cần tạo bot mới. Hub chỉ cần bật cờ bằng một trong hai đường ở §2.2 (Mini App, hoặc `setMySettings` khi helper đã có cờ tương ứng), rồi kiểm chứng bằng `getMe` thấy `can_manage_bots: true`.
- **Lưu ý quan trọng (FACT, tài liệu chính thức):** bật manager mode cho hub KHÔNG có nghĩa hub tự tạo được bot một mình. Tạo managed bot vẫn cần **một user xác nhận**: người dùng mở link `https://t.me/newbot/{manager_bot_username}/{new_username}?name={new_name}`, thấy cửa sổ tạo bot với username/tên đã điền sẵn (sửa được), rồi bấm xác nhận — lúc đó bot mới được tạo và manager nhận update `ManagedBotUpdated`. Trang MTProto ghi rõ: *"Only users can invoke `bots.checkUsername` and `bots.createBot`: bots and Mini Apps can request the creation of a managed bot using peer requests."* Nói cách khác: manager bot chỉ nhận token sau khi có người bấm xác nhận; không có đường "hub tự tạo bot trong đêm" mà không có người.
- Sau khi bot con được tạo, manager dùng `getManagedBotToken` để lấy token, `replaceManagedBotToken` để xoay token, `getManagedBotAccessSettings` / `setManagedBotAccessSettings` để xem/sửa access settings (Bot API 9.6 + 10.3). Manager cũng nhận update `ManagedBotUpdated` mỗi khi bot con được tạo hoặc đổi token.

## 3. Câu 3 — Tài khoản Telegram nào nên sở hữu fleet bot?

### 3.1 Sự thật nền (FACT)

- Trần tính theo tài khoản sở hữu (owner), không theo manager bot (§1). Một tài khoản: 20 bot (mặc định) / 40 bot (Premium) — theo trang config chính thức.
- Pilot 2–3 Muse = 3–4 bot (gồm hub) — còn xa trần 20 trên bất kỳ tài khoản nào.
- Số bot @phongpheovnn hiện sở hữu: **15 bot, còn trống 5 slot (trần 20)** — đếm bằng `/mybots` trong BotFather ngày 2026-12-07 13:39 (3 trang: 6+6+3, mới nhất trước). Danh sách: @poc1_muse_b_bot, @poc1_muse_a_bot, @museai_cowork_bot, @timaivn_facebook_bot, @solo_SAAS_bot, @solo_rnd_bot, @solo_ceo_bot, @TrolyTimAI_bot, @timaivn_bot, @trolykinhdoanh_bot, @bigthinkvn_bot, @consendinhcao_bot, @Vegiare_bot, @BaohiemViet_bot, @Tienbooking_Bot.
- Chuyển quyền sở hữu bot có sẵn (FACT, trang features §Transfer ownership): *"You can transfer ownership of your bot to another user. To do this, send `/mybots`, select your bot, then transfer ownership. You can only transfer a bot to users who have interacted with it at least once. Transferring ownership will give full control of the bot to another user – they will be able to access the bot's messages and even delete it. The transfer is permanent."* Giới hạn "tối đa 5 bot/ngày" chỉ có ở nguồn thứ cấp (menubuilder) — CHƯA XÁC MINH ở mức chính thức.
- Một tài khoản Telegram gắn với một số điện thoại (Telegram FAQ, theo nguồn thứ cấp đối chiếu: *"Each phone number is a separate account on Telegram"*); tài khoản thứ hai cần số điện thoại thứ hai. Một app Telegram chứa được tối đa 3 tài khoản (4 với Premium) — cùng nguồn.

### 3.2 Bốn phương án

**Phương án A — Dùng tiếp @phongpheovnn (tài khoản founder)**
- Ưu: không cần tài khoản/số điện thoại mới; founder nắm trực tiếp mọi bot; hub + 2 bot test đã ở đây, không phải chuyển gì; pilot chạy ngay được.
- Nhược: đã chạm trần 1 lần — số slot còn lại không rõ, có thể cạn nhanh khi fleet lớn; bot cá nhân và bot công ty trộn chung một tài khoản; nếu tài khoản founder bị hạn chế thì toàn bộ fleet chết theo (mọi bot đều thuộc tài khoản đó); founder là điểm tập trung duy nhất.
- Trần thực tế: 20 bot (40 nếu tài khoản có Premium).

**Phương án B — Tài khoản riêng cho fleet (tài khoản công ty, số điện thoại riêng)**
- Ưu: trần 20 bot mới hoàn toàn, tách khỏi bot cá nhân của founder; ranh giới cá nhân/công ty rõ; tài khoản do IT/founder giữ (SIM + 2FA + recovery), offboard gọn; tài khoản founder gặp vấn đề thì fleet không ảnh hưởng.
- Nhược: cần thêm một số điện thoại thật để đăng ký (mỗi số = một tài khoản); thêm một tài khoản phải bảo mật và giữ SIM/khôi phục; bot đã tạo trên @phongpheovnn phải chuyển quyền sở hữu sang tài khoản mới (chuyển vĩnh viễn, chỉ chuyển được cho user đã từng tương tác với bot; giới hạn số bot/ngày CHƯA XÁC MINH).
- Trần thực tế: 20 bot (40 nếu tài khoản fleet có Premium).

**Phương án C — Manager ở @phongpheovnn, từng nhân viên sở hữu bot của chính mình**
- Cách làm: hub @museai_cowork_bot làm manager; mỗi nhân viên mở link `t.me/newbot/museai_cowork_bot/<tên>` trên tài khoản Telegram của chính mình và bấm xác nhận — bot của Muse đó thuộc sở hữu tài khoản nhân viên, tính vào trần 20 của nhân viên đó.
- Ưu: trần phân tán theo từng người — fleet tổng có thể vượt 20 mà không cần tài khoản fleet riêng; đúng nguyên tắc "mỗi Muse một bot, owner là người dùng Muse đó"; nhân viên rời đi thì bot của họ xử lý theo offboard của chính người đó.
- Nhược: mỗi nhân viên phải có tài khoản Telegram và tự xác nhận tạo bot (thêm một bước onboard); manager (hub) có thể lấy token của MỌI bot con qua `getManagedBotToken` — ai cầm token hub thì lấy được token toàn fleet (xem cảnh báo ở §3.3); quản trị phân tán hơn, khó kiểm kê tập trung.
- Trần thực tế: 20 bot/người (40 với Premium của người đó).

**Phương án D — Premium để nhân đôi trần (cộng thêm vào A hoặc B)**
- Cách làm: mua Premium cho tài khoản sở hữu fleet → trần 20 thành 40 (con số chính thức ở §1.1).
- Ưu: rẻ và nhanh hơn lập tài khoản mới; không phải chuyển bot.
- Nhược: chỉ trì hoãn điểm chạm trần (40 vẫn là trần cứng); giá Premium CHƯA XÁC MINH (chưa tra trong nghiên cứu này); mỗi tài khoản cần Premium riêng (theo nguồn thứ cấp — CHƯA XÁC MINH ở mức chính thức).
- Trần thực tế: 40 bot/tài khoản.

### 3.3 ĐỀ XUẤT

- **Pilot (2–3 Muse): dùng phương án A — @phongpheovnn, không làm gì thêm.** Trần 20 chưa phải điểm chặn ở quy mô 3–4 bot; lập tài khoản mới lúc này là chi phí không cần thiết. Trước khi pilot, đếm số bot hiện có bằng `/mybots` để biết còn bao nhiêu slot (việc nhỏ, founder tự làm).
- **Quyết tài khoản fleet trước khi vượt ~15 bot trên một tài khoản** (ngưỡng đề xuất, chừa dư cho bot hệ thống/hub/bot test). Khi đó chọn B (tài khoản fleet riêng) nếu công ty muốn tách bạch, hoặc C (mỗi nhân viên sở hữu bot mình) nếu muốn phân tán trần theo người. Phương án D (Premium → 40) là biện pháp mua thời gian, không phải chiến lược dài hạn.
- **Ai giữ danh sách token (FACT, doc 05 §5):** ghi vào Drive `/MuseAI/05-CONNECTORS.md` (service, mục đích, key owner, ngày build, ngày review kế); token từng bot nằm trong Secure Vault của Muse đó, không bao giờ qua chat. Quy tắc này không đổi dù chọn phương án nào.
- **Cảnh báo tập trung quyền (SUY LUẬN, từ tài liệu chính thức):** manager bot lấy được token của mọi bot con qua `getManagedBotToken` và xoay được token qua `replaceManagedBotToken`. Ai cầm token hub thì thực chất cầm được token toàn fleet. Token hub vì vậy là credential nhạy cảm nhất trong fleet — giữ theo chuẩn cao nhất (Secure Vault, chỉ founder/IT, review 6 tháng/lần theo doc 05 §5). Nếu dùng phương án C, cần quy định rõ: hub chỉ lấy token bot con đúng lúc onboard rồi bàn giao cho Muse đó, không lưu token con ở nơi khác.

## 4. Câu 4 — Test live: không cần cho câu 1

- **Câu 1 đã có đáp án từ tài liệu chính thức (§1), nên KHÔNG đề xuất test live nào cho câu 1.** Test "tạo managed bot khi tài khoản đã đủ 20 bot để xem có bị chặn không" là thừa: trang method `bots.createBot` đã ghi rõ lỗi `BOT_CREATE_LIMIT_EXCEEDED` cho đúng trường hợp này, và dự án đã chứng kiến trần 20 hoạt động live (06/12).
- **Việc kiểm chứng còn lại (không phải PoC-3, chỉ là một bước bật/tắt nhỏ):** bật manager mode cho hub @museai_cowork_bot rồi đọc lại bằng `getMe` để thấy `can_manage_bots: true`. Đường làm: (a) founder mở BotFather Mini App, bật "Bot Management Mode" cho hub; hoặc (b) gọi `setMySettings --can-manage-bots true` bằng token hub (cần thêm cờ này vào helper `telegram.py` trước). Chi phí: 0 slot bot (hub đã có sẵn, chỉ đổi setting). Rủi ro: thấp — chỉ là một cờ setting, bật/tắt được; không tạo/xóa bot nào. Bước này cần phê duyệt riêng (chạm vào setting của bot hub) — chưa làm trong nghiên cứu này.
- **Đường tạo managed bot qua link chưa test live:** các bước "mở link → xác nhận → manager nhận update `ManagedBotUpdated` → `getManagedBotToken` lấy token" mới chỉ đọc trong tài liệu, chưa chạy thật. Khi onboard Muse đầu tiên bằng đường managed bot thì test luôn trong bước onboard đó, không cần một PoC riêng.

## 5. CHƯA XÁC MINH

- Số bot tài khoản @phongpheovnn hiện sở hữu và số slot còn trống — ĐÃ ĐẾM 2026-12-07 13:39: 15 bot, còn trống 5 slot (trần 20); danh sách đầy đủ ở §3.1.
- Giới hạn chuyển quyền sở hữu bot "tối đa 5 bot/ngày" — chỉ có ở nguồn thứ cấp (menubuilder, danh sách giới hạn thực nghiệm); tài liệu chính thức chỉ ghi cơ chế chuyển, không ghi giới hạn ngày.
- Giá Telegram Premium (để tính phương án D) — chưa tra trong nghiên cứu này.
- Nút "Bot Management Mode" trong BotFather Mini App chưa nhìn thấy trực tiếp — chỉ có mô tả trong tài liệu chính thức + 2 nguồn thứ cấp đồng thuận; chưa mở Mini App để xem.
- Tham số `can_manage_bots` của `setMySettings` chưa test live — mới chỉ đọc trong Bot API reference (trang chính thức); helper `telegram.py` hiện chưa có cờ này.
- Đường tạo managed bot qua link `t.me/newbot/{manager}/{tên}` chưa test live — mới chỉ đọc tài liệu (features + MTProto).
- Mỗi tài khoản cần Premium riêng để được nhân đôi trần (không dùng chung một gói Premium cho nhiều tài khoản) — chỉ có ở nguồn thứ cấp, chưa đối chiếu trang Premium FAQ chính thức.
- Tài khoản Telegram nào sở hữu fleet (U-08) — ĐÃ QUYẾT ĐỊNH 2026-12-07 13:33: @phongpheovnn (phương án A); founder tự xóa bớt bot nếu cần slot.

## Nguồn

- Tài liệu chính thức Telegram (đọc 2026-12-07): `core.telegram.org/api/bots/managed-bots`; `core.telegram.org/method/bots.createBot`; `core.telegram.org/api/config` (giá trị mặc định `bots_create_limit_default: 20`, `bots_create_limit_premium: 40`); `core.telegram.org/bots/features` (§Managed Bots, §Transfer ownership); `core.telegram.org/bots/api` (setMySettings, getManagedBotToken, class User); `core.telegram.org/bots/api-changelog` (Bot API 9.6, 2026-04-03; 10.3, 2026-08-24).
- Nguồn thứ cấp (đối chiếu, đọc 2026-12-07): thehype.news "Telegram Managed Bots: Build AI Agents in Two Taps"; aihola.com "Telegram Bot API 9.6 Adds Managed Bots Feature"; docs.menubuilder.cc "Limits and restrictions of Telegram"; telegram-bot-api.info "Telegram Bot API 10.5: What's New".
- File dự án: `2026-12-07-telegram-bot-to-bot-va-slack-nghien-cuu.md` (U-02, U-08); `2026-12-07-huong-dan-telegram-bot-to-bot.md` (§4, §16); `2026-12-07-poc-1-bot-to-bot-ket-qua.md` (§1, §9); `2026-12-07-connector-telegram-ket-qua.md` (getMe hub: `can_manage_bots: false`).
- Trích dẫn nguyên văn trong file này lấy từ các trang trên, đọc ngày 2026-12-07; các trang có thể thay đổi sau ngày này.

# GLOSSARY.md — musAI

SSOT thuật ngữ của workspace musAI. Đọc file này trước khi đặt tên,
thiết kế, hoặc viết nghiên cứu. Gặp thuật ngữ mới thì thêm vào đây trước
(ghi nguồn + ngày), rồi mới dùng trong file khác. Cấm dùng synonym.

Ngôn ngữ: tiếng Việt; thuật ngữ tiếng Anh giữ nguyên kèm giải nghĩa
tiếng Việt ở lần nhắc đầu trong mỗi file.

## A. Thuật ngữ chính thức (đã xác minh nguồn)

- **MuseAI / Muse AI** — trợ lý cá nhân của Meta; mỗi người dùng có một agent riêng. Nguồn: `~/docs/muse.md`, tài liệu tutor 2026-11-07.
- **Muse Spark** — model đứng sau Muse (theo system prompt). Tên gọi trong tài liệu tutor: Muse Spark, developed by Meta.
- **Muse Wonder** — model frontier của Meta; gói trả phí (kể cả free trial) dùng Wonder để chạy conversation chính, build artifact/app, scheduled runs, subagent và background work. Gói miễn phí chạy trên Muse Spark. Nguồn: `~/docs/muse.md` (sửa 2026-12-05), đọc ngày 2026-12-06 (C §2). Công bố 2026-10-12.
- **Muse Mail** — hộp thư riêng của agent tại muse.ai, tách biệt với email của user; có cho user gói trả phí ở nước đủ điều kiện, đang mở dần, không có trên confidential VM. Chỉ mail worker gửi từ hộp thư này. Nguồn: `~/docs/muse.md` (sửa 2026-12-05) + `/opt/hatch/connectors/muse_mail/CONNECTOR.md`, kiểm chứng 2026-12-06 (hồ sơ D).
- **TìmAI** — tên agent của user trong workspace này (xem `~/IDENTITY.md`: Name: TìmAI, Gender: nữ, Character: chân thành). Đây là tên riêng của agent này, không phải tên sản phẩm chung.
- **VM MuseAI (VM)** — máy tính riêng (Linux VM) mà mỗi agent chạy trên đó; có filesystem, terminal, browser, internet; thư mục home bền vững qua thay VM, còn `/tmp` và các đường dẫn ngoài home là ephemeral.
- **Skill** — playbook có sẵn cho một loại việc (vd: đặt vé máy bay, làm podcast, viết tài liệu). Định nghĩa sống trong file `SKILL.md` của skill đó; đọc file gốc trước khi dùng, không dùng tóm tắt từ trí nhớ.
- **System skill** — skill đi kèm hệ thống, sống ở `/opt/muse/skills/`.
- **Custom skill** — skill cài thêm cho user này, sống ở `~/workspace/custom-skills/` (số nhiều; đường dẫn số ít `~/workspace/custom-skill` đã gỡ ngày 2026-10-27, không tạo lại).
- **Custom skill — mâu thuẫn thuật ngữ (ĐÃ CHỐT theo D-Q1, 2026-12-06 12:18)** — (1) Theo Meta (B §4/§8): không có cơ chế cài skill chính thức trong app Muse; skills do Meta phát triển và đã có sẵn. (2) Theo cách gọi nội bộ trên VM này: file SKILL.md + skill.yaml trong `~/workspace/custom-skills/`, do user/Muse viết thêm (166 dùng được, đo 2026-12-06, A §2). Quyết định D-Q1: giữ từ "custom skill" nghĩa nội bộ VM, nhưng MỌI chỗ dùng đều ghi rõ "cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta".
- **Connector** — cầu nối ra một platform ngoài (Gmail, Google Calendar, GitHub, Facebook…). Định nghĩa sống trong file `CONNECTOR.md` của connector đó. Có file `CONNECTOR.md` không có nghĩa là đã kết nối — phải kiểm tra trạng thái kết nối trong phiên hiện tại.
- **Muse Connector Platform (Connector Platform)** — cổng developer tại platform.muse.ai để bên thứ ba nộp connector (API hoặc MCP server) cho Muse; trang /docs là "Connector Guidelines" cho người nộp, không phải tài liệu hướng dẫn dùng Muse. Nguồn: B 2026-12-06 (lượt 2 web search, snippet trang gốc crawl ~04/12/2026).
- **Directory connector** — connector công khai đã qua review 3 giai đoạn của Meta rồi mới niêm yết trên directory. Nguồn: B §5/§9, 2026-12-06.
- **Custom connector (private)** — connector riêng user nhờ Muse tự viết cho một dịch vụ chưa có trong directory, từ API / MCP server / CLI; Meta không review ("Meta doesn't review custom connectors or how they use your information"). Nguồn: B §9, 2026-12-06.
- **HITL (human-in-the-loop)** — phê duyệt của user trước hành động: reads/writes mặc định Ask on first use; user có thể chọn Always allow cho tool không nhạy cảm; sensitive write hỏi mọi lần (chỉ Allow once / Deny). Nguồn: B §5 (guidelines §3.3), 2026-12-06.
- **Cron** — công việc chạy theo lịch khi user vắng mặt (nhắc việc, kiểm tra định kỳ, tạo bản nháp…). Quản lý bằng tool `cron.*`; một lịch chạy xong thì lịch tiếp theo mới bắt đầu.
- **Cron poll** — cron chạy theo chu kỳ để đọc tin mới từ một nguồn (polling), vd cron poll Telegram gọi `getUpdates` mỗi 60 giây để xem có tin mới không. Nguồn: hướng dẫn bot-to-bot §8, kiểm chứng PoC-2 ngày 2026-12-07.
- **space_action** — một kind thực thi của cron: scheduler gọi thẳng action đã publish của một Space, không khởi động agent turn; chạy lặng, không báo chat, lỗi chỉ nằm trong run history. Đối lập với kind `agent` (chạy một agent turn với body là yêu cầu, có thể báo cáo vào chat). Nguồn: mô tả namespace tool `cron` (trường `execution`), đọc 2026-12-07.
- **ctx.agent.spawnTask** — cầu nối để một artifact action (vốn chạy lặng, typed) nhét thêm công việc mở cần suy luận/công cụ, bằng cách spawn một agent task. Nguồn: mô tả namespace tool `cron` (trường `execution`), đọc 2026-12-07; chi tiết cú pháp/giới hạn CHƯA XÁC MINH.
- **refresh_triggers** — tham số lúc tạo/sửa artifact để khai báo các lịch refresh lặng thuộc về artifact đó (vd mỗi sáng 07:00 chạy action refreshEpisodes); truyền qua lệnh create/edit thay vì tự add cùng schedule bằng `cron.add`. Nguồn: mô tả namespace tool `cron` (trường `execution`), đọc 2026-12-07.
- **Allowlist** — danh sách (ở đây: Telegram user id dạng số) được phép thực hiện một hành động; ngoài danh sách thì bị từ chối. Nguồn: nghiên cứu điều chỉnh thời gian cron, 2026-12-07.
- **Idempotency (tính lũy đẳng)** — gọi lại nhiều lần với cùng tham số cho cùng kết quả, không tạo tác dụng phụ trùng (vd chỉ gọi `cron.update` khi chu kỳ mới khác chu kỳ hiện tại). Nguồn: nghiên cứu điều chỉnh thời gian cron, 2026-12-07.
- **Dedupe (khử trùng)** — bỏ qua các bản ghi đã xử lý, vd chỉ xử lý mỗi `update_id`/`message_id` một lần. Nguồn: hướng dẫn bot-to-bot §11, 2026-12-07.
- **Nhật ký thay đổi (audit log)** — bản ghi có cấu trúc của mỗi lần đổi cấu hình: ai đổi, lúc nào, từ giá trị nào sang giá trị nào, bằng đường nào, kết quả ra sao. Nguồn: nghiên cứu điều chỉnh thời gian cron, 2026-12-07.
- **Scoped permissions (quyền theo phạm vi)** — quyền riêng của từng cron job; xóa job thì thu hồi quyền của nó. Phạm vi cụ thể gồm những gì thì doc không liệt kê (CHƯA XÁC MINH). Nguồn: mô tả namespace tool `cron`, đọc 2026-12-07.
- **Confirmation card (thẻ phê duyệt)** — thẻ hiện trong app để user bấm duyệt một hành động. `cron.add` thành công có thể trả `embed_token` cho thẻ xác nhận của nó; mô tả của `cron.update` không có câu tương đương. Nguồn: mô tả namespace tool `cron`, đọc 2026-12-07.
- **Watermark** — mốc đã đọc tới đâu (vd thời gian hoặc `update_id` cuối đã xử lý), lưu trong file state để lần poll sau đọc tiếp, không đọc trùng. Nguồn: tiền lệ cron `zalo-inbox-poll` (`watermark_ms` trong file state), đọc 2026-12-07.
- **Hook** — tự động hoá chạy khi có sự kiện (khác cron chạy theo giờ).
- **Subagent** — agent con được agent chính giao một việc dài / nhiều bước, chạy nền; kết quả trả về qua handoff.
- **Goal** — mục tiêu bền vững user đang theo đuổi; mỗi goal có workspace riêng ở `~/workspace/goals/<goal-slug>/` và file `GOAL.md`.
- **Tracking / Tracked item** — cam kết / kế hoạch cụ thể cần theo dõi tới khi có kết quả (đặt chỗ, giao hàng, nhắc việc…); khác goal ở chỗ nó có điểm kết thúc cụ thể.
- **Memory / Trí nhớ** — hiểu biết bền vững agent giữ về user: `~/MEMORY.md` + `~/memory/`; không phải transcript hay log giao dịch.
- **Artifact / Space** — tài liệu, trang web hoặc app tương tác agent tạo ra để bàn giao cho user (vd: webapp, deck, spreadsheet).
- **Space (tên mới của web artifact) / Spaces (tính năng)** — hai nghĩa khác nhau, không được nhầm: "Space" là tên mới của web artifact theo `~/docs/spaces.md` (sửa 2026-12-04); "Spaces" là tính năng tự xây không gian được nhắc trong tutor §5.9 (2026-11-06). Nguồn: C §5.6, 2026-12-06.
- **Sentinel** — agent riêng chạy cùng VM nhưng tách biệt ở tầng hệ thống, phải duyệt mọi traffic ra internet của Muse ("không có gì được ra internet nếu Sentinel chưa duyệt"). Nguồn: bài ra mắt 2026-09-08, qua C §6 (2026-12-06); tutor không nhắc tới.
- **Muse Secure VM** — cách gọi của Meta cho VM Linux riêng của mỗi user trên cloud (browser, file system, terminal, storage riêng; credentials của connector sống trong đó). Nguồn: B §7 (nguồn thứ cấp, nhiều nguồn khớp nhau), 2026-12-06.
- **Confidential VM** — VM mã hóa, Meta không đọc được dữ liệu VM; Muse Mail không có trên đó; mô tả là chỉ đang thử nghiệm với nhóm nhỏ tester. Nguồn: B §7 (NGUỒN-THỨ-CẤP, CHƯA XÁC MINH độc lập), 2026-12-06.
- **Muse Code** — coding agent CLI của Meta (terminal, binary `muse`, skills SKILL.md, `META_API_KEY`) — sản phẩm KHÁC app Muse cá nhân; không dùng làm nguồn cho spec app, trừ khi nói rõ là Muse Code. Nguồn: B ("Những gì KHÔNG được nhầm"), 2026-12-06.
- **Bot-to-Bot Communication Mode** — chế độ cho phép bot nhận tin từ bot khác: group qua mention `/command@Bot` hoặc reply trực tiếp, DM qua `@username`, business qua connection. DM cần bật ở cả người gửi và người nhận, group cần ít nhất 1 bot bật. Bật bằng `setMySettings` (`can_communicate_with_bots: true`, Bot API 10.5) hoặc qua @BotFather — BotFather trên Telegram Web ngày 07/12 không hiện mục này. Kiểm chứng live DM 2 chiều PASS ngày 07/12 (PoC-1). Nguồn: core.telegram.org/api/bots/bot-to-bot + /bots/features, đọc 07/12.
- **Secretary Mode** — chế độ cho phép user nối bot vào tài khoản của mình để bot xử lý tin nhắn đến và trả lời thay chủ tài khoản (trong giới hạn chủ cho phép). KHÁC với Bot-to-Bot Communication Mode — không bật nhầm. Nguồn: core.telegram.org/bots/features, đọc 07/12.
- **setMySettings** — method Bot API 10.5 (22/11/2026) để bot tự đổi setting của mình (privacy, inline, group, topics, `can_communicate_with_bots`…); không có `getMySettings`, và `can_communicate_with_bots` không đọc lại được qua `getMe`/`BotFullInfo` — set xong phải ghi log lại giá trị đã gửi. Nguồn: Bot API 10.5, kiểm chứng live 07/12.
- **Managed bot (bot được quản lý)** — bot do một user tạo ra (qua method MTProto `bots.createBot` hoặc link `t.me/newbot/{manager}/{tên}`) và được một manager bot chỉ định quản lý; bot này vẫn thuộc sở hữu hoàn toàn của user đã tạo nó — không phải của manager bot — và tính vào trần bot sở hữu của user đó (20 mặc định, 40 với Premium). Nguồn: `core.telegram.org/api/bots/managed-bots` + `/api/config` (`bots_create_limit_default: 20`, `bots_create_limit_premium: 40`), đọc 2026-12-07.
- **Manager bot (bot quản lý)** — bot có cờ `bot_can_manage_bots` bật, được phép quản lý bot khác thay mặt owner: lấy/xoay token bot con (`getManagedBotToken` / `replaceManagedBotToken`), nhận update `ManagedBotUpdated` khi bot con được tạo hoặc đổi token, xem/sửa access settings của bot con. Bật bằng "Bot Management Mode" trong BotFather Mini App hoặc tham số `can_manage_bots` của `setMySettings` (Bot API 10.5). Nguồn: `core.telegram.org/bots/features` §Managed Bots + `/bots/api` (setMySettings, getManagedBotToken), đọc 2026-12-07.
- **Bot Management Mode** — chế độ trong BotFather Mini App bật cờ `can_manage_bots` cho một bot, biến nó thành manager bot. Nguồn: `core.telegram.org/bots/features` §Managed Bots, đọc 2026-12-07.
- **Teleteam** — từ của founder (2026-12-07) chỉ đội bot Telegram của co-work: bot hub @museai_cowork_bot + một bot riêng cho mỗi Muse. Tài khoản sở hữu fleet: @phongpheovnn (quyết định U-08, 2026-12-07).
- **Phân luồng tin nhắn (message routing)** — chia tin nhắn bot-to-bot thành các luồng theo loại (brainstorming / phân công / khác), mỗi luồng có định dạng mã và cách xử lý riêng. Nguồn: nghiên cứu phân luồng 2026-12-07 (`nghien-cuu/2026-12-06-co-work/2026-12-07-phan-luong-tin-nhan-bot-to-bot.md`).
- **Luồng brainstorming (IDEA)** — luồng trao đổi ý tưởng tự do giữa các bot, mã `IDEA-YYYYMMDD-NNN`; không tạo task, không hành động, chỉ đọc và trả lời ý tưởng trong giới hạn lượt. Nguồn: nghiên cứu phân luồng 2026-12-07.
- **Luồng phân công (TASK)** — luồng giao việc có cấu trúc giữa các bot, mã `TASK-NNN` kèm action hợp lệ (claim, done, hỏi, báo cáo); là luồng duy nhất được hành động theo. Nguồn: hướng dẫn bot-to-bot §9–§10 + nghiên cứu phân luồng 2026-12-07.
- **Luồng khác (NOTE)** — tin nhắn còn lại (trạng thái, xác nhận, câu hỏi, tin không khớp schema TASK/IDEA); chỉ ghi nhận + báo cáo về chat chính, không tự trả lời, không hành động. Nguồn: nghiên cứu phân luồng 2026-12-07.
- **Mã luồng (lane code)** — tiền tố trong chữ ký tin nhắn cho biết tin thuộc luồng nào: `TASK-NNN`, `IDEA-YYYYMMDD-NNN`, `NOTE-YYYYMMDD-NNN`. Nguồn: nghiên cứu phân luồng 2026-12-07.
- **Hub (điều phối chung / orchestrator)** — MuseAI + bot Telegram làm điều phối chung của fleet: nhận yêu cầu từ owner, phân loại, chuyển việc cho bot nghiệp vụ đúng, gộp kết quả báo về owner. Trong hệ này hub là MuseAI (máy này, TìmAI) + bot @museai_cowork_bot. Nguồn: tài liệu kiến trúc hệ MuseAI Co-work 2026-12-07 (`docs/kien-truc-he-museai-co-work.md`).
- **Bot nghiệp vụ (business bot)** — bot Telegram gắn với một MuseAI làm một chức năng nghiệp vụ (vd Research, Video), khác với bot hub làm điều phối. Nguồn: tài liệu kiến trúc hệ MuseAI Co-work 2026-12-07.
- **Kiến trúc hệ thống (system architecture)** — mô tả đầy đủ các thành phần của một hệ thống, cách chúng nối với nhau, giao thức giao tiếp, trạng thái, bảo mật và giới hạn. Tài liệu kiến trúc của hệ này: `docs/kien-truc-he-museai-co-work.md`. Nguồn: tài liệu kiến trúc 2026-12-07.
- **Heartbeat** — tin báo "vẫn online" một bot gửi định kỳ về hub để hub biết bot còn sống; hub không thấy heartbeat quá ngưỡng thì báo owner. Nguồn: tài liệu tính năng vận hành 2026-12-07 (ĐỀ XUẤT, chưa triển khai).
- **Handoff (bàn giao giữa các bot)** — việc một bot chuyển kết quả của mình cho bot khác (trực tiếp hoặc qua hub) để bot sau làm tiếp; kết quả handoff gồm mã TASK gốc + trạng thái + tóm tắt + bằng chứng. Nguồn: tài liệu tính năng vận hành 2026-12-07 (ĐỀ XUẤT, chưa triển khai).
- **Task API** — API có cấu trúc lưu task (tạo/claim/done) mà mọi Muse gọi được qua HTTPS, thay cho việc ghi task bằng tay lên Sheet; ứng viên số 1 là Cloudflare Worker + D1. Nguồn: nghiên cứu GitHub 2026-12-07 (ĐỀ XUẤT, chưa triển khai).
- **Triển khai theo vai trò (role deployment)** — cách mỗi MuseAI tự thiết lập và vận hành theo đúng chức năng của mình trong fleet (hub điều phối, Research nghiên cứu, Video sản xuất video): mỗi vai trò có bộ bước nối bot, luật trả lời, loại task nhận và cách báo cáo riêng. Nguồn: tài liệu kiến trúc hệ MuseAI Co-work §14, 2026-12-07.
- **Surrogate (`hsurr:`)** — chuỗi tham chiếu đứng thay cho credential thật trong code và request. Helper chỉ cầm surrogate; Sentinel/authd thay nó bằng credential thật khi request được duyệt ra ngoài. Không bao giờ ghi credential thật vào file, log hay lệnh. Nguồn: `/opt/muse/skills/custom-connector-setup/bin/dynamic_credentials.py`, kiểm chứng 2026-12-07.
- **Thay surrogate (surrogate swap)** — việc Sentinel/authd thay chuỗi `hsurr:` bằng credential thật ngay trước khi request rời khỏi VM, chỉ áp dụng cho request đã duyệt tới host đã đăng ký. Nếu chuỗi surrogate bị mã hóa URL (dấu `:` thành `%3A`), bên trung gian không nhận ra nó và không thay, request tới nơi mang token rác. Nguồn: skill `custom-connector-setup`, kiểm chứng 2026-12-07 (connector Telegram 404 vì lỗi này).
- **url_path_segment** — cách đặt API key vào đường dẫn URL, vd `https://api.telegram.org/bot<token>/<method>`. Khi đặt surrogate vào đường dẫn phải giữ nguyên dấu hai chấm của nó, chỉ mã hóa các ký tự khác nếu cần. Nguồn: skill `custom-connector-setup`, kiểm chứng 2026-12-07.
- **Muse for Small Business** — bộ kỹ năng + connector cho doanh nghiệp nhỏ, công bố 2026-09-29, phạm vi Mỹ + Canada, nguyên tắc "nothing publishes, sends, or spends without your approval". Danh sách 15 connector nêu tên chỉ có ở nguồn thứ cấp — vẫn CHƯA XÁC MINH ở mức chính thức. Nguồn: C §6, 2026-12-06.
- **Feed / Ideas** — Feed là tờ báo cá nhân theo một brief duy nhất; Ideas là gợi ý chỉ xây khi user chọn.
- **Secure Vault** — nơi lưu mật khẩu / API key; user nhập qua form bảo mật, agent không bao giờ thấy giá trị.
- **FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH** — nhãn bằng chứng dùng chung với tài liệu tutor (xem tài liệu tutor mục "Cách đọc").

## B. Thuật ngữ nghiệp vụ (dùng trong nhóm 07 + 08 — định nghĩa chờ nghiên cứu xác minh)

- **Kiến trúc nghiệp vụ (business architecture)** — cách một sản phẩm tổ chức giá trị cho người dùng: ai dùng, dùng để làm gì, luồng việc end-to-end ra sao, ai trả tiền, chi phí ở đâu. Không đồng nghĩa với kiến trúc kỹ thuật (server, code, database).
- **Use case** — một việc người dùng thật làm với MuseAI từ đầu tới cuối (vd: chuẩn bị podcast sáng, đặt vé, quản lý bán hàng).
- **Persona** — chân dung một nhóm người dùng (vd: người không biết code, founder solo, sale BĐS…), dùng để thiết kế use case — phải ghi rõ nguồn (user nói, hay suy luận).
- **SaaS** — Software as a Service: phần mềm dùng qua đăng ký / thuê bao, không mua đứt. Dùng khi nói về mô hình bán skill / bán MuseAI cho nhiều người — phải ghi rõ đây là ý tưởng / đề xuất hay mô hình đã có, không mặc định là đã có.

## C. Thuật ngữ trong workspace này

- **musAI** — tên thư mục workspace này (`~/workspace/musAI`), do user đặt ngày 2026-12-06. Không đổi tên.
- **kien-thuc-chung** — folder kiến thức chung, dùng lại được, chia 10 nhóm `01`–`10`.
- **nghien-cuu** — folder log từng lượt nghiên cứu trong workspace này.
- **ADR** — Architecture Decision Record: một file một quyết định khó đảo, sống ở `docs/adr/`.

## F. Cụm từ KHÔNG dùng (đã xác minh là sai / không chính thức / không tìm thấy)

- (Trống lúc tạo 2026-12-06 — thêm vào đây khi gặp, ghi rõ nguồn + ngày đã tra.)
- Không dùng "team MuseAI / nhiều Muse làm chung như một công ty" như một tính năng đã có — theo tài liệu tutor, Muse là cá nhân tuyệt đối, không có trò chuyện nhóm giữa nhiều người dùng; mọi đề xuất kiểu này phải ghi là ĐỀ XUẤT và đối chiếu lại.
- Không dùng số snapshot cũ (vd: số skill / connector ngày 2026-12-02) như số hiện tại — đếm lại và ghi ngày đo mới.

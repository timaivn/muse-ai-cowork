# 01 — Tổng quan sản phẩm MuseAI (spec đầy đủ, v1)

- **Chủ đề:** MuseAI là gì, ra mắt khi nào, dùng ở đâu, model nào, gói đăng ký nào, Muse Mail, Muse for Small Business, và đính chính lịch sử 2026-11-21 — nhóm kiến thức chung 01 trong 10 nhóm của workspace musAI.
- **Ngày tra cứu:** 2026-12-06.
- **Trạng thái:** v1, chờ phê duyệt cuối ở checkpoint 2 (theo nhật ký lượt nghiên cứu `~/workspace/musAI/nghien-cuu/2026-12-06-spec-day-du.md`).
- **Nguồn chính đã đọc:**
  - A — `~/workspace/musAI/nghien-cuu/2026-12-06-A-kiem-ke-vm.md` (kiểm kê VM bằng lệnh thật, đo 2026-12-06 11:23–11:31 +07).
  - B — `~/workspace/musAI/nghien-cuu/2026-12-06-B-platform-muse-ai-docs.md` (Muse Connector Platform, lượt 2 web search 2026-12-06 12:10 +07).
  - C — `~/workspace/musAI/nghien-cuu/2026-12-06-C-docs-noi-bo-va-tutor-diff.md` (đọc 36 file `~/docs/` + tài liệu tutor 673 dòng, ngày 2026-12-06).
  - D — `~/workspace/musAI/nghien-cuu/2026-12-06-D-muse-mail-mailbox.md` (hồ sơ Muse Mail, đo 2026-12-06 11:29–11:30 +07).
  - Outline đã duyệt — `~/workspace/musAI/nghien-cuu/2026-12-06-spec-outline.md` (§0 + §1).
  - Tài liệu sản phẩm gốc — `~/docs/muse.md` (223 dòng, sửa 2026-12-05), đọc qua C §2.
  - Tài liệu tutor — `~/workspace/tutor/kien-truc-he-thong-muse-ai.md` (673 dòng, ngày đo 2026-11-07), đọc qua C §3.
- **Quy ước trong file này:** thuật ngữ theo `~/workspace/musAI/GLOSSARY.md` (SSOT thuật ngữ). Mọi chỗ dùng từ "custom skill" đều ghi rõ là **cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta** (xem §0.3 và §1.1). Ví dụ trong file dùng dữ liệu giả và ghi rõ là ví dụ. Không có dữ liệu cá nhân thật, không có secret/token trong file này.

## 0. Cách đọc spec, phạm vi, bảng số chốt, những gì không phải Muse

### 0.1 Cách đọc

- **Nhãn bằng chứng** dùng chung với tài liệu tutor (FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH), theo `~/workspace/musAI/AGENTS.md` mục "Kiểm chứng nghiên cứu" và `GLOSSARY.md` — FACT.
- **Mọi con số đều kèm ngày đo.** Số không có ngày đo thì chưa dùng được làm số hiện tại; số snapshot cũ (vd: số skill/connector ngày 2026-12-02) không được đọc như số hiện tại — FACT (quy ước đã chốt từ tutor; `GLOSSARY.md` §F).
- **Phân biệt nguồn:**
  - **Nguồn chính thức:** `~/docs/muse.md`, muse.ai, Meta news, App Store changelog — đây là nguồn quyết định khi nói về tính năng sản phẩm.
  - **Nguồn thứ cấp:** bài review, mirror cộng đồng, gist — ghi rõ là NGUỒN-THỨ-CẤP và, nếu chưa đối chiếu nguồn gốc, gắn CHƯA XÁC MINH.
  - **Snippet search index:** nội dung chỉ thấy qua kết quả tìm kiếm (không đọc được toàn văn trang gốc) — ghi rõ là snippet, không trình bày như đã đọc toàn văn.
- **Cụm từ không tìm thấy** trên bất kỳ trang nào đã đọc thì ghi rõ "không tìm thấy", không dùng nó như thuật ngữ chính thức — FACT (quy ước theo `~/workspace/musAI/AGENTS.md`).
- **Khi nguồn mâu thuẫn nhau:** ghi cả hai nguồn kèm ngày, nêu mâu thuẫn, không tự chọn một bên rồi giấu bên còn lại — FACT (quy ước theo `~/workspace/musAI/AGENTS.md`).

### 0.2 Phạm vi — hai nửa của spec

Spec này gồm hai nửa khác nhau về đối tượng đọc và về nguồn; không gán nội dung nửa này cho nửa kia — FACT (đính chính 2026-12-06 12:10 +07, B "Tổng kết lượt 2"):

- **(a) App Muse cá nhân + VM này** — đối tượng đọc là người dùng cuối. Nguồn chính: A (kiểm kê VM) + C (docs nội bộ `~/docs/` + tài liệu tutor).
- **(b) Muse Connector Platform** — cổng developer tại platform.muse.ai để bên thứ ba nộp connector (API hoặc MCP server) cho Muse. Đối tượng đọc là developer nộp connector. Nguồn chính: B.

**Đính chính:** giả định ban đầu "platform docs là tài liệu tổng quan về MuseAI" là **SAI** — FACT (B lượt 2, 2026-12-06 12:10 +07). Trang `/docs` của platform.muse.ai là "Muse — Connector Guidelines — Meta", tức hướng dẫn cho người nộp connector, không phải tài liệu hướng dẫn dùng Muse. Search index chỉ trả về đúng 1 trang platform.muse.ai (`/docs`); `site:platform.muse.ai` = 0 kết quả; sitemap đầy đủ KHÔNG lấy được (B "Tổng kết lượt 2"). Vì vậy phần app người dùng (skills, tools, VM, Feed/Ideas, goals, memory, voice, pricing, security) lấy từ A + C, không gán cho platform docs.

### 0.3 Bảng số chốt — ba thời điểm

Bảng đối chiếu tài liệu tutor (2026-11-07) → snapshot (2026-12-02) → đo mới (2026-12-06). Mỗi số ghi ngày đo + lệnh đo (A §0) hoặc nguồn (C §0.2). FACT (đo 2026-12-06), trừ lưu ý riêng về "custom skill dùng được" ở cuối bảng.

| Hạng mục | Tutor 2026-11-07 | Snapshot 2026-12-02 | Đo mới 2026-12-06 |
|---|---|---|---|
| System skill (`/opt/muse/skills/`) | 56 thư mục | 57 thư mục, 57/57 có `SKILL.md` | **57 thư mục, 57/57 có `SKILL.md`** (A §0, lệnh `ls -d /opt/muse/skills/*/ \| wc -l`) |
| Custom skill (`~/workspace/custom-skills/`) — cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta | 51 thư mục | 168 thư mục / 162 dùng được / 165 có `SKILL.md` | **172 thư mục, 169 có `SKILL.md`, 167 có `skill.yaml`, 166 dùng được** (A §0/§2) — xem lưu ý validator bên dưới |
| Connector hệ thống (`/opt/hatch/connectors/`) | 79 thư mục | 209 thư mục, 209/209 có `CONNECTOR.md` | **215 thư mục, 215/215 có `CONNECTOR.md`** (A §0/§3) |
| Custom connector (`~/workspace/custom-connectors/`) | 3 | 11 | **15 thư mục, 15/15 có `CONNECTOR.md`** (A §0/§4) |
| Cron (`cron.list`) | 35 job | 43 schedule | **43 schedule** (A §0) |
| Goal (thư mục trên disk) | 33 thư mục | 88 thư mục, 88/88 có `GOAL.md` | **101 thư mục, 101/101 có `GOAL.md`** (A §0) |
| Disk `/home/hatch` | 150G total, đã dùng 13G, trống 137G | 150G total, đã dùng 51G, trống 99G | **150G total, đã dùng 55G, trống 96G (37%)** (A §0, lệnh `df -h`) |
| File `~/docs/` | 31 file | 36 file (kể cả thư mục con) | **36 file (21 file cấp một + 15 file trong thư mục con)** (A §0; C §0.2/§1) |

**Lưu ý về số "custom skill dùng được" — CHƯA XÁC MINH (C CHƯA XÁC MINH #1):** số 166 dùng được ngày 2026-12-06 được tính theo cách đếm 2026-12-02 (172 thư mục − 3 folder workspace không có `SKILL.md` − 3 backup snapshot = 166; A §2). Validator `quick_validate.py` **CHƯA CHẠY LẠI ngày 2026-12-06** (C §0.2, C CHƯA XÁC MINH #1) — tức con số "dùng được" này chưa được kiểm chứng lại bằng validator trong lượt đo này, chỉ mới đếm thư mục + file `SKILL.md`/`skill.yaml`. Đếm lại bằng validator trước khi trích dẫn sang ngày khác.

**Lưu ý về disk:** nguyên nhân tăng disk đã dùng 13G (2026-11-07) → 51G (2026-12-02) → 55G (2026-12-06) là CHƯA XÁC MINH (C CHƯA XÁC MINH #5). Trong lượt C, lệnh `du -sh ~/workspace` dừng giữa chừng nên chưa đo được; A đo được `~/workspace` 70G và `~/workspace/tools` 11G ngày 2026-12-06 (A §0).

### 0.4 Những gì KHÔNG phải Muse (để khỏi nhầm nguồn)

Các sản phẩm/tên sau lọt vào kết quả search nhưng **không phải app Muse cá nhân của Meta và không dùng làm nguồn cho spec này** — FACT (B, "Những gì KHÔNG được nhầm", 2026-12-06):

| Tên trong kết quả search | Đây là gì | Vì sao loại |
|---|---|---|
| **Muse Code** (dev.meta.ai) | Coding agent CLI của Meta (terminal, binary `muse`, skills dạng thư mục `SKILL.md`, `META_API_KEY`) | Cùng hãng Meta nhưng là **sản phẩm khác** app Muse cá nhân; chỉ dùng khi nói rõ là Muse Code (vd: giá Wonder Full qua gói Muse Code, xem §1.4) |
| **Gateway suncodevn** (museai.suncodevn.com, "Muse AI Studio" / "Muse AI API Gateway") | Gateway bên thứ ba (Việt Nam), reverse-engineer Noise protocol của Muse để bán REST API (`/api/v1/chat`, `/api/v1/generate-image`, `/api/v1/video/generate`, trả phí theo request) | Không phải của Meta; FAQ của chính họ nói Meta chưa có REST API cho dev bên thứ ba (B §10) |
| **musehub.ai** ("MuseHub") | Nền tảng versioning/state riêng (content-addressed objects, snapshot, Ed25519, MSign auth) | Dự án khác, không liên quan Meta |
| **ai696.cc** ("MuseAI" Open API) | Nền tảng tạo ảnh/video AI có API riêng (key `mk_…`, 120 req/phút) | Sản phẩm khác, không liên quan Meta |
| win4r/MuseAI-Skills (GitHub) | Mirror cộng đồng của docs nội bộ `~/docs/` | Chỉ là bản sao, không phải nguồn chính thức |

## 1. Tổng quan sản phẩm

### 1.1 Muse là gì — khung một user, một agent, một VM

- **Muse là trợ lý cá nhân của Meta; mỗi user có một agent chạy trên một máy tính riêng (VM), giữ giữa các cuộc trò chuyện; hoàn toàn cá nhân — không có group chat hay shared chat** — FACT (`~/docs/muse.md` sửa 2026-12-05, qua C §2; C §1 ghi CÒN ĐÚNG, khớp tutor §1).
- **Sơ đồ các lớp vẫn khớp cấu trúc sản phẩm:** skill / connector / browser / VM / cron-goal-tracking / Feed-Ideas-Artifact — FACT (C §1, CÒN ĐÚNG so với tutor §1.2).
- **Quy tắc phê duyệt** (mỗi lần đăng/gửi cần phê duyệt mới) vẫn khớp `~/docs/connectors.md` và quy tắc R2 trong `~/AGENTS.md` — FACT (C §1).
- **Điểm tutor THIẾU, nay đã ghi nhận:** sơ đồ §1.2 của tutor không nhắc **Sentinel** — lớp kiểm soát truy cập internet ("không có gì được ra internet nếu Sentinel chưa duyệt", FACT theo bài ra mắt 2026-09-08, qua C §1) — và không nhắc Muse Home Link, Mac computer use, Muse Mail (C §1, THIẾU). Các mục này thuộc nhóm 02 (Sentinel, Home Link) và nhóm 01 §1.6 (Muse Mail); spec v1 chỉ ghi nhận sự thiếu, không mô tả chi tiết ở đây.
- **Về từ "custom skill" trong spec này:** mỗi khi spec nhắc tới custom skill, đó là **cơ chế nội bộ của VM này** — file `SKILL.md` + `skill.yaml` trong `~/workspace/custom-skills/`, do user/Muse viết thêm để agent đọc và làm theo — **không phải tính năng cài đặt chính thức của Meta** (GLOSSARY.md, mục "Custom skill — mâu thuẫn thuật ngữ"). Theo Meta (B §4/§8, hai nguồn thứ cấp độc lập khớp nhau): "Skills are developed by Meta and are already part of Muse" — không có nút upload/cài skill chính thức trong app Muse (tính đến 10/2026). Mâu thuẫn thuật ngữ này ĐÃ CHỐT theo D-Q1 ngày 2026-12-06 12:18 (giữ từ "custom skill" nghĩa nội bộ VM, mọi chỗ dùng ghi rõ cơ chế nội bộ VM, không phải tính năng cài đặt chính thức của Meta); spec v1 ghi cả hai phía.

### 1.2 Ra mắt + khu vực

- **Ra mắt 2026-09-08** — FACT (`~/docs/muse.md`, qua C §2).
- **Có ở US, Canada, Nhật Bản, Singapore** (theo `muse.md`) — FACT (C §2).
- **Việt Nam có trong danh sách hỗ trợ chính thức không: CHƯA XÁC MINH.** `muse.md` không liệt kê danh sách quốc gia đầy đủ; không suy đoán từ việc user đang dùng được từ Việt Nam (múi giờ Asia/Saigon) — CHƯA XÁC MINH (C §2; outline §1.2). Danh sách 4 nước trên là danh sách nước sản phẩm có mặt theo `muse.md`, không phải danh sách đầy đủ mọi nước được hỗ trợ.

### 1.3 Client surfaces — dùng Muse ở đâu

- **Web:** muse.ai — FACT (`~/docs/muse.md`, qua C §2).
- **Mobile:** iOS (App Store), Android (Google Play) — FACT (`~/docs/muse.md`, qua C §2). Version app iOS/Android hiện tại là CHƯA XÁC MINH (C CHƯA XÁC MINH #8; tutor ghi iOS 14.3 / Android cập nhật 2026-10-30, nay đã cũ).
- **Mac app:** ai.meta.com/muse/download/ — FACT (`~/docs/muse.md`, qua C §2).
- **Muse for Chrome:** muse.ai/chrome-extension — FACT (`~/docs/muse.md`, qua C §2). Quy tắc R1 trong `~/AGENTS.md`: dùng Muse for Chrome trước cho mọi việc cần browser; chi tiết thuộc nhóm 02 (§2.5 theo outline).
- **Các tab Chat, Feed, Ideas, Goals, Library** có trên các bề mặt — FACT theo `~/docs/spaces.md` (sửa 2026-12-04; C §5 #8, đính chính research B 2026-11-07 ghi CHƯA XÁC MINH). Bản cũ chỉ có Chat, Feed, Ideas, Goals, Library; chỉ app/web mới nhất mới có mục spaces (`spaces.md`, qua C §1).
- **Chi tiết tab / widget / thiết bị ghép nối: CHƯA XÁC MINH đầy đủ (C CHƯA XÁC MINH #7).** File `~/docs/client-surfaces.md` dài 637 dòng (sửa 2026-12-04) mô tả chi tiết tab, side chat, cử chỉ, tìm kiếm chat, màn hình trạng thái, phê duyệt, cài đặt, widget, thiết bị đã ghép nối — nhưng C chỉ đọc heading + mở đầu + đoạn liên quan, chưa đọc toàn văn (C §1; outline §1.3). Nội dung chi tiết các file `~/docs/` đã sửa sau 2026-11-07 so với bản lúc đó cũng CHƯA XÁC MINH (C CHƯA XÁC MINH #7).
- **Không có app Windows: CHƯA XÁC MINH ở mức chính thức** — chỉ có nguồn thứ cấp (C §5.9; B §12.3 theo C).

### 1.4 Model: Muse Spark 1.3 / Muse Wonder

- **Gói trả phí (kể cả free trial) chạy trên Muse Spark và Muse Wonder; Wonder chạy conversation chính, build artifact/app, scheduled runs, subagent và background work; gói miễn phí chạy trên Muse Spark (một số tài khoản được Wonder mà không cần gói trả phí)** — FACT (`~/docs/muse.md` sửa 2026-12-05, qua C §2).
- **Muse Spark 1.3 là bản hiện tại** — FACT (`~/docs/muse.md`, qua C §2; C §7.1). Runtime của lượt nghiên cứu này ghi model là Muse Spark 1.3 — khớp với mô tả gói miễn phí, nhưng tên model không cho biết gói của user; phải chạy skill `subscription_status` trước khi nói về gói (C §2).
- **Muse Wonder công bố 2026-10-12** — FACT (C §2).
- **Đính chính tutor §5.9:** tutor (2026-11-07) ghi Muse Wonder là "Chưa" — nay LỖI THỜI; `muse.md` (2026-12-05) đã ghi rõ Wonder chạy các công việc trên cho gói trả phí (C §5.9).
- **Wonder Full cho subscriber Muse Code — NGUỒN-THỨ-CẤP:** Wonder Full hiện có cho subscriber Muse Code, gói Power $50/tháng / Maximum $200/tháng (theo techsifted, qua B §17). Đây là giá của Muse Code, không phải giá gói Muse — xem §1.5.
- **Ngày rollout Wonder Full cho consumer: CHƯA XÁC MINH** — chưa có ngày công bố (tính đến 11/2026, B §17; B CHƯA XÁC MINH #14).

### 1.5 Gói đăng ký + trạng thái tài khoản đo ngày 2026-12-06

- **Gói miễn phí có giới hạn sử dụng (không công bố con số); gói trả phí theo tháng, tự gia hạn; hạn mức làm mới theo lịch reset, không reset sớm, không tự reset được** — FACT (`~/docs/muse.md`, qua C §2). Mua gói tại muse.ai, Apple App Store hoặc Google Play Store (D §5, theo `muse.md`).
- **Giá Power $20/tháng (500M tokens/tuần) / Maximum $100/tháng (3B tokens/tuần) — CHƯA XÁC MINH lại ngày 2026-12-06.** Nguồn là Meta Help Center đọc 2026-11-06 (research B §7, qua C §5.9); `muse.md` KHÔNG ghi giá nên không mâu thuẫn, nhưng chưa xác minh lại ngày 2026-12-06 (C §5.9; B §17: ba nguồn thứ cấp khớp nhau — techsifted, toolradar kiểm tra 30/09/2026 từ muse.ai, aiagentslist — nhưng giá có thể đổi). Quy tắc lấy giá: lấy từ skill `subscription_status`, không lấy từ web search (C §2; D §5).
- **Trạng thái tài khoản đo 2026-12-06 (D §1, agent chính đo 11:29 +07 — số của một tài khoản tại một thời điểm, không dùng làm số chung):** không có subscription (gói free); 100% free weekly limit đã dùng; reset 08/12 11:59 +07; additional tokens 9% used (28B tokens left). Nguồn: `subscription-status status`, đo ngày 2026-12-06 (D §1; B §17 ghi lại cùng số đo này).
- **Ưu đãi giới thiệu (referral): CHƯA XÁC MINH.** `~/docs/referrals.md` (sửa 2026-11-17) không hứa con số token cụ thể ("số tiền thưởng không có trong lời mời thì là chưa biết"); nguồn thứ cấp duy nhất không đủ để khẳng định ưu đãi 1 tỷ token (C §5 #9, qua outline §8.2). Không trích ưu đãi token vào spec này.

### 1.6 Muse Mail — tính năng sản phẩm (hồ sơ đầy đủ ở D)

- **Muse Mail là hộp thư riêng của agent tại muse.ai, tách biệt với email của user; có cho user gói trả phí ở nước đủ điều kiện, đang mở dần cho thêm tài khoản, không có trên confidential VM** — FACT (`~/docs/muse.md` sửa 2026-12-05, qua C §2 và D §3/§5). Chỉ mail worker mới gửi từ hộp thư này; mọi agent khác phải giao việc gửi/trả lời cho mail worker qua `mail.handoff` (D §4, theo `/opt/hatch/connectors/muse_mail/CONNECTOR.md`).
- **Trạng thái tài khoản này — mailbox CHƯA tạo được (FACT, đo 2026-12-06 11:29–11:30 +07):** cả hai lệnh `mailbox get` (11:29 +07) và `mailbox check --handle <handle đã chọn>` (11:30 +07, hồ sơ D §2) đều bị chặn ở tầng eligibility với lỗi `connector_manifest_account_not_eligible` — "Muse Mail is not available for this account under current product eligibility. Reconnecting or retrying will not make it available." — `terminal_for_attempt: true` (D §1/§2). Lỗi này là lỗi đủ điều kiện tài khoản, không phải câu trả lời về handle có trống hay không.
- **Handle đã chọn có trống không: CHƯA XÁC MINH** — lệnh check bị chặn ở tầng eligibility nên chưa tới bước kiểm tra handle (D §2; D CHƯA XÁC MINH).
- **Việt Nam có đủ điều kiện dùng Muse Mail không: CHƯA XÁC MINH** — `muse.md` chỉ nói "ở nước đủ điều kiện" mà không liệt kê danh sách nước; danh sách US/Canada/Nhật/Singapore ở §1.2 là danh sách nước sản phẩm có mặt, không phải danh sách nước đủ điều kiện dùng Muse Mail (D §5).
- **VM này có phải confidential VM không: CHƯA XÁC MINH** — `muse.md` nói Muse Mail không có trên confidential VM; lỗi hiện tại là lỗi eligibility ở tầng tài khoản, không nhắc tới VM, nên rào cản đang thấy là tài khoản — nhưng không loại trừ được yếu tố VM cho tới khi tài khoản đủ điều kiện rồi thử lại (D §5).
- **Đường mở duy nhất:** nâng gói trả phí rồi chạy lại `mailbox get`. Quy trình tạo đầy đủ và link nâng cấp trỏ về hồ sơ D §5–§7 — không chép lại quy trình vào spec này. Lưu ý: ngay cả sau khi nâng gói, vẫn chưa chắc chắn 100% là tạo được mailbox (mở dần — "reaching more accounts gradually" — có thể phải chờ thêm dù đã trả phí; D §5).
- **Đề xuất địa chỉ + display name đã chốt với user ngày 2026-12-06 11:43 — xem hồ sơ D §7.** Theo quy tắc không dữ liệu cá nhân thật trong `kien-thuc-chung/`, spec này không chép tên user hay địa chỉ đề xuất đầy đủ; hồ sơ D §7 giữ đề xuất và ghi rõ yêu cầu tạo không phải là phê duyệt — khi đủ điều kiện vẫn phải đưa đề xuất ra hỏi user một câu ngắn và chờ yes rồi mới chạy `mailbox create` (D §7).
- **Phương án thay thế hôm nay (D §8, đo 2026-12-06 11:30 +07):** Gmail đã kết nối (dùng được ngay — `status` trả `connected`); Outlook chưa kết nối (`not_connected`, cần user bấm link kết nối và đăng nhập bằng tài khoản Microsoft của mình); hộp thư trên domain riêng `timai.vn` chưa dùng được ngay vì chưa có MX (theo khảo sát Cloudflare 2026-12-04: domain chưa có hạ tầng nhận mail hoạt động).
- **Tutor ghi "Chưa phát hành" (2026-11-07) nay LỖI THỜI** — `muse.md` (2026-12-05) đã ghi Muse Mail đã có cho user gói trả phí ở nước đủ điều kiện, đang mở dần (C §5.9).

### 1.7 Muse for Small Business

- **Muse for Small Business là bộ kỹ năng + connector cho doanh nghiệp nhỏ, công bố 2026-09-29, phạm vi Mỹ + Canada, nguyên tắc "nothing publishes, sends, or spends without your approval"** — FACT theo nguồn đã đọc trong C §6 #2 (research B §8).
- **Danh sách 15 connector nêu tên chỉ có ở nguồn thứ cấp — CHƯA XÁC MINH ở mức chính thức** (C §6 #2; outline §1.7). Spec v1 không liệt kê danh sách 15 connector đó như FACT.
- Ý nghĩa kinh doanh của bộ này thuộc nhóm 08 (§8.4 theo outline) — ở đây chỉ ghi vị trí sản phẩm, không chép lại.

### 1.8 Đính chính lịch sử 2026-11-21 (Muse Mail)

- Ngày 2026-11-21 ~16:54 +07, user xin tạo hộp thư agent tại muse.ai và được trả lời là "không tạo được vì muse.ai là domain của Meta" — câu trả lời này là **chưa đủ** — FACT (đính chính đã báo user 2026-12-06 11:29, D §3).
- **Rào cản thật là điều kiện tài khoản:** cơ chế Muse Mail CÓ tồn tại (theo `~/docs/muse.md` sửa 2026-12-05, trích ở D §3); tài khoản hiện tại chưa đủ điều kiện vì đang dùng gói free, không có subscription (D §1/§3). Chi tiết đầy đủ xem hồ sơ D §3.

## CHƯA XÁC MINH (nhóm 01)

Những gì chưa kiểm chứng được của nhóm này (đánh số theo nguồn gốc; mục nào đã có trong C CHƯA XÁC MINH thì ghi rõ số đó):

1. **Số custom skill "dùng được" ngày 2026-12-06** — validator `quick_validate.py` CHƯA CHẠY LẠI (C CHƯA XÁC MINH #1; xem §0.3). Chỉ mới đếm thư mục + file `SKILL.md`/`skill.yaml` (A §2).
2. **Việt Nam có trong danh sách hỗ trợ chính thức của sản phẩm Muse không** (C §2; §1.2).
3. **Việt Nam có nằm trong "eligible countries" của Muse Mail không** (D §5; §1.6).
4. **Handle Muse Mail đã chọn có trống không** — lệnh check bị chặn ở tầng eligibility (D §2; §1.6).
5. **VM này có phải confidential VM không** (D §5; §1.6).
6. **Sau khi nâng gói trả phí, tài khoản này có được mở Muse Mail ngay không** — mở dần, có thể phải chờ thêm dù đã trả phí (D §5; §1.6).
7. **Chi tiết tab / widget / thiết bị ghép nối trên các client surface** — `~/docs/client-surfaces.md` (637 dòng, sửa 2026-12-04) chưa đọc toàn văn (C CHƯA XÁC MINH #7; §1.3).
8. **Version app iOS / Android hiện tại; giá gói Power/Maximum hiện tại** (Help Center đọc 2026-11-06, chưa xác minh lại 2026-12-06 — C CHƯA XÁC MINH #8; §1.3/§1.5).
9. **Ngày rollout Wonder Full cho consumer** — chưa có ngày công bố (B §17; B CHƯA XÁC MINH #14; §1.4).
10. **Không có app Windows: CHƯA XÁC MINH ở mức chính thức** — chỉ có nguồn thứ cấp (C §5.9; §1.3).
11. **Danh sách 15 connector nêu tên của Muse for Small Business ở mức chính thức** — chỉ có ở nguồn thứ cấp (C §6 #2; §1.7).
12. **Ưu đãi giới thiệu (referral) — con số token cụ thể** — `referrals.md` không hứa con số; nguồn thứ cấp duy nhất không đủ để khẳng định (C §5 #9; §1.5).
13. ~~**Mâu thuẫn thuật ngữ "custom skill"** — hai nghĩa (Meta: không có cơ chế cài skill chính thức; VM này: file SKILL.md + skill.yaml nội bộ) chờ user chốt ở checkpoint D.~~ — **ĐÃ CHỐT theo D-Q1 ngày 2026-12-06 12:18** (giữ nghĩa nội bộ VM, mọi chỗ dùng ghi rõ cơ chế nội bộ VM — GLOSSARY.md; outline §4.4; §1.1). Giữ lại dòng này để ghi nhận.
14. **Nguyên nhân tăng disk đã dùng 13G → 51G → 55G** (C CHƯA XÁC MINH #5; §0.3).

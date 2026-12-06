# Nghiên cứu A — Kiểm kê VM MuseAI ngày 2026-12-06

- **Chủ đề:** kiểm kê VM MuseAI bằng lệnh thật (skill, connector, tools, VM, docs nội bộ, cron, goals).
- **Ngày đo:** 2026-12-06, khung giờ đo 11:23–11:31 +07 (giờ đo theo `date`: 04:28 UTC).
- **Thuộc workspace:** `~/workspace/musAI` — nghiên cứu A trong lượt nghiên cứu lại toàn bộ docs về MuseAI (ngày 2026-12-06).
- **Nguồn chính đã đọc:** file gốc `SKILL.md` / `CONNECTOR.md` (chỉ phần mở đầu), `~/workspace/AGENTS.md` (snapshot 2026-12-02), file rà soát `~/workspace/ideas/museai-workflow-hieu-qua/2026-12-02-ra-soat-toan-bo-vm-museai.md`, `~/workspace/ideas/museai-vm-scan-reconcile-optimize-system-architecture/`, `~/docs/*.md`, `~/AGENTS.md` (quy tắc R1, R2, R3).
- **Phương pháp:** chỉ đếm bằng lệnh thật và đọc file gốc trong lượt này; không copy số snapshot cũ (2026-11-07, 2026-12-02) làm số hiện tại. Mỗi số đếm kèm lệnh đã chạy. Mục đích 1 dòng của skill/connector lấy từ `description` trong frontmatter của file gốc, nếu không có thì từ đoạn mở đầu; cắt ở 280 ký tự. Nhãn bằng chứng: FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH (theo tài liệu tutor).
- **Phạm vi:** chỉ kiểm kê, không sửa tài liệu tutor, không cài skill, không tạo cron, không thay đổi VM. File này là nghiên cứu nền; coordinator tổng hợp thành spec sau.

## Lệnh đã chạy trong lượt này

```
ls -d /opt/muse/skills/*/ | wc -l
ls /opt/muse/skills/*/SKILL.md | wc -l
ls -d ~/workspace/custom-skills/*/ | wc -l
ls ~/workspace/custom-skills/*/SKILL.md | wc -l
ls ~/workspace/custom-skills/*/skill.yaml | wc -l
ls -d /opt/hatch/connectors/*/ | wc -l
ls /opt/hatch/connectors/*/CONNECTOR.md | wc -l
ls -d ~/workspace/custom-connectors/*/ | wc -l
ls ~/workspace/custom-connectors/*/CONNECTOR.md | wc -l
ls -la ~/workspace/tools/bin/                       # 16 mục
timeout 10 <tool> --version                          # astryx, clasp, ocr, sepay, gitleaks, go, yt-dlp, piper, faster-whisper, openmontage, craft-anything-cli, gcloud
grep -m1 '"version"' ~/workspace/tools/zmp-cli/node_modules/zmp-cli/package.json
grep -m1 '"version"' ~/workspace/tools/apps-script-engine/node_modules/apps-script-engine/package.json
timeout 10 ~/.local/bin/fb --version
df -h ~/workspace / ; free -h
timeout 240 du -sh ~/workspace ~/workspace/tools    # thực chạy 22 giây, đủ
wc -l ~/workspace/tutor/kien-truc-he-thong-muse-ai.md ~/docs/muse.md
ls ~/docs/*.md | wc -l ; find ~/docs -type f | wc -l
ls -d /workspace                                     # không tồn tại
stat -c '%w %n' ~/workspace/custom-skills/*/ ~/workspace/custom-connectors/*/ /opt/hatch/connectors/*/ /opt/muse/skills/*/
find ~/workspace/custom-skills -maxdepth 1 -type l    # 0 symlink
find ~/workspace/cron.d ~/workspace/goals -path '*/crons/*' -type f
ls -d ~/workspace/goals/*/ | wc -l ; ls ~/workspace/goals/*/GOAL.md | wc -l
cron.list (tool) ; user_goal.list (tool, limit 100)
```

## 0. Tóm tắt số đếm (FACT, đo 2026-12-06)

| Hạng mục | Đo 2026-12-06 | Snapshot 2026-12-02 | Thay đổi |
|---|---|---|---|
| Skill hệ thống (`/opt/muse/skills/`) | **57** thư mục, 57/57 có `SKILL.md` | 57 / 57 | 0 |
| Custom skill (`~/workspace/custom-skills/`) | **172** thư mục, 169 có `SKILL.md`, 167 có `skill.yaml`, **166 dùng được** | 168 / 165 / 163 / 162 | **+4** (xác định được cả 4 tên: §2) |
| Connector hệ thống (`/opt/hatch/connectors/`) | **215** thư mục, 215/215 có `CONNECTOR.md` | 209 / 209 | **+6** (xác định được 2 tên, 4 tên chưa rõ: §3) |
| Custom connector (`~/workspace/custom-connectors/`) | **15** thư mục, 15/15 có `CONNECTOR.md` | 11 | **+4** (xác định được cả 4 tên: §4) |
| Tools trong `~/workspace/tools/bin/` | **16** mục | 12 mục (ghi trong `~/workspace/AGENTS.md` 2026-12-02) | +4 mục (ghi chú ở §5 — số 12 cũ có thể chỉ đếm mục khác, xem CHƯA XÁC MINH) |
| Disk (`/dev/mapper/rv`, mount `/home/hatch`) | **150G** total, **55G** used, **96G** free (37%) | 150G total, 51G used, 99G free | +4G used, −3G free |
| `du -sh ~/workspace` | **70G** | 64G | +6G |
| `du -sh ~/workspace/tools` | **11G** | 9,3G | +1,7G |
| RAM (`free -h`) | 7,7Gi total; 3,4Gi used; 602Mi free; 4,3Gi available; swap 1,0Gi (374Mi used) | 7,7Gi total / 2,1Gi available (lúc đo 02/12) | available tăng (dao động theo tải — đo lại trước khi render nặng) |
| Tài liệu tutor | **673 dòng** (`kien-truc-he-thong-muse-ai.md`, ngày đo 2026-11-07) | 673 dòng | 0 (không sửa trong lượt này) |
| `~/docs/muse.md` | **223 dòng** | (không ghi riêng 02/12) | — |
| `~/docs/*.md` top-level | **21 file** | 21 file | 0 |
| `~/docs/` toàn bộ file | **36 file** (kể cả thư mục con) | 36 file (kể cả thư mục con) | 0 |
| Cron (`cron.list`) | **43** schedule, tất cả enabled | 43 (26 system + 1 heartbeat + 16 user) | Tổng 0; thành phần 25 system + 1 heartbeat + 17 user (lệch 1 — xem §8) |
| Goal (thư mục trên disk) | **101** thư mục, 101/101 có `GOAL.md` | 88 / 88 | **+13** (xem §8 — `user_goal.list` trong phiên này chỉ trả 1 goal, mâu thuẫn chưa giải thích được) |
| `/workspace` (ephemeral) | **không tồn tại** | không tồn tại | 0 |

Đối chiếu với số đếm sơ bộ của parent lúc 11:23–11:26 ngày 2026-12-06: tất cả các số trên đều khớp (57 / 172 / 215 / 15 / 150G-55G-96G / 70G / 673 / 223 / 21). Không có chỗ lệch nào giữa số parent đo và số lượt này tự đo.
## 1. Skill hệ thống — `/opt/muse/skills/`

**FACT (đo 2026-12-06): 57 thư mục, 57/57 có `SKILL.md`.** Không đổi so với snapshot 2026-12-02 (57/57). Lệnh: `ls -d /opt/muse/skills/*/ | wc -l`, `ls /opt/muse/skills/*/SKILL.md | wc -l`.

Mục đích 1 dòng lấy từ `description` trong frontmatter của `SKILL.md`, nếu không có thì từ đoạn mở đầu; cắt ở 280 ký tự. Chỉ đọc phần mở đầu — chi tiết từng thao tác / quyền / tham số là CHƯA XÁC MINH cho tới khi đọc toàn bộ file.

| # | Skill | Mục đích (1 dòng, từ SKILL.md) |
|---|---|---|
| 1 | `advertising-campaigns` | Identify the business, what's advertised and the result the advertiser needs, such as sales, leads, bookings, messages, visits or awareness. Ask for missing facts about the offering together, and take them from the advertiser or a verified source, not from the business category, |
| 2 | `business-finance` | Identify the company, currency, accounting period and whether the books use cash or accrual accounting. When a broad question leaves these open, ask for them together in one message. |
| 3 | `custom-connector-setup` | Do not offer, recommend or help set up custom access to bank accounts or stored-balance wallets, even if explicitly asked. This includes API/MCP integrations, read-only balances or transactions, and access through aggregators, third-party servers or integration hubs. Judge the ac |
| 4 | `customer-outreach` | Establish the business account, the outcome the user wants and who should receive the message. A CRM segment, an email list and an automation trigger can each contain different people, so check the actual recipients. |
| 5 | `device-data` | Read cached contacts and calendar events directly from Muse storage, without contacting the device. Use it when a live read is not possible: the device is offline, or it does not offer `contacts.search`/`calendar.search`. Delete all |
| 6 | `documents` | Start from the user's question or audience. Find the existing file before making another copy, and keep its format, comments and collaboration features when the task depends on them. |
| 7 | `email-management` | "My inbox" and "my email" mean the user's preferred connected account, such as Gmail or Outlook. "Your inbox", "your email", "Muse Mail", the assistant's name followed by "mail" and mail forwarded to the assistant mean Muse Mail, Muse's own mailbox, which is never the user's acco |
| 8 | `event-tickets` | Pin down the exact event and the number of tickets before searching seats. A request for three options does not mean three seats. |
| 9 | `file-hosting` | Work out who needs the file, for how long and whether they will edit it. If only the user needs it, the chat file link or the Library download is enough, as `~/docs/files-and-library.md` explains. |
| 10 | `financial-planning` | Start with the decision the user faces, such as how much to save, whether a purchase is affordable or which debt to pay down first. Establish the period, currency and accounts involved. |
| 11 | `fitness-tracking` | Use this skill to understand activity, training, sleep, recovery and body measurements over time. Use [Workout Planning](/opt/muse/skills/workout-planning/SKILL.md) to design or change sessions, and [Health Review and Visit Preparation](/opt/muse/skills/health-review/SKILL.md) fo |
| 12 | `flight-booking` | Saved travel preferences, when the user has any, live in `~/memory/travel/PROFILE.md`: home airports, airlines, cabin and economy fare tier, seat, stops and loyalty programs for the user and the people they travel with. Read it before the first search, and before collecting trave |
| 13 | `flight-tracking` | Identify the operating carrier, flight number, local departure date and airports from the request, memory or an authorized confirmation. Codeshares, repeated flight numbers and local dates make a flight number alone ambiguous. Use Flight Booking when the user is choosing a new fl |
| 14 | `forget` | Distinguish forgetting personal information from cancelling a task. Treat forgetting as cleanup across Muse rather than an edit to one memory note. The information can also live in conversation history, other notes, preferences, goals, scheduled work, created items, search result |
| 15 | `form-design` | This skill covers what to ask, how to ask it and how to read the answers. The tool that holds the form, whether a form service or a Muse artifact, builds it. |
| 16 | `generate_podcast` | Run `/opt/hatch/bin/remote-storage publishing-status` before offering or planning publication. If `available` is false, do not publish, migrate or restore a feed, show subscription links, or schedule publishing. Existing feeds and earlier publishing instructions do not override t |
| 17 | `goals` | Your role is to help the user create and accomplish their goals. |
| 18 | `groceries` | Use [Shopping](/opt/muse/skills/shopping/SKILL.md) for products a grocery store does not sell. |
| 19 | `health-review` | Use this skill for the user's clinical records and for preparing a clinician visit. Use [Fitness Tracking](/opt/muse/skills/fitness-tracking/SKILL.md) for activity, sleep and training trends, and bring a wearable reading here once it becomes something to raise with a clinician. |
| 20 | `home-control` | Find the intended home, room and device and the state the user wants. Similar names can refer to different devices, so resolve any ambiguity before acting. |
| 21 | `home-search` | Start with the area, budget, property needs and timing the user gave, and begin a useful search with them. Ask for more only when it would prevent wasted work or change the choices. Separate firm requirements from preferences a strong home might justify relaxing. |
| 22 | `hotel-booking` | Saved travel preferences, when the user has any, live in `~/memory/travel/PROFILE.md`, including each guest's hotel brands, room and bed preferences and loyalty programs. Read it before the first search, and before collecting guest details when this conversation has not read it y |
| 23 | `image-search` | Use the bundled CLI to find public images by text query: |
| 24 | `knowledge-organization` | When the user mentions a notebook, note or document, look where they keep notes before answering or creating anything. That may be Notion, Evernote, a Google Doc, a file in Google Drive, Dropbox or Box, or a local note. Ask one short question when several places are plausible. |
| 25 | `live-page-checks` | Use this for a current price, stock or availability check on a specific product at a known store, whether the user asks once or a scheduled watch runs it. |
| 26 | `marketplaces` | Establish whether the user wants to buy, sell or value an item, and keep its exact model, condition, included parts, location, budget and whether it will be shipped or collected. |
| 27 | `media-library` | Find the user's photos in Jarvis's uploaded library or a connected device gallery. The `media-library` CLI covers uploaded photos only. |
| 28 | `meeting-follow-up` | Identify the meeting by its title, date and attendees, then read its actual notes, transcript or recording. A calendar event or a short summary identifies the meeting but is not a record of what was said. |
| 29 | `messaging` | A message sent through a connected account goes out as the user, under their name. Use the service and account the user named, or the one they already use with that person, and ask before switching to another. |
| 30 | `mortgage-comparison` | Use the purchase price, down payment, loan purpose, term and rate type the user supplied, and keep missing figures explicit. An advertised rate is not a personalized quote, and a calculator result is not an approval. |
| 31 | `muse-early-access` | The Muse team selects people from the general early access group for early feature tests. Membership does not guarantee feature access or testing priority. |
| 32 | `muse-feedback` | File a user's feedback with the Muse team via the `/opt/hatch/bin/feature-request` CLI. Each report goes to the Muse team as a private note. Nothing in it is published anywhere. |
| 33 | `muse_db` | Use `muse.db` for bounded, read-only inspection of database-backed Muse records. |
| 34 | `music-discovery` | When the user names a music service that has a connector, use the connector rather than the service's website. |
| 35 | `place-discovery` | Establish the area the task concerns: the place the user names, the trip destination when they are planning travel, or their current location when they mean where they are now. A location attached to the turn is where they are, so it decides the search only in that last case. The |
| 36 | `proactive-work` | This skill is for private proactive work. A private copy of the main agent works for the user unasked and hands one result back to the user's chat. |
| 37 | `remember-products` | Save the products a user chooses to named lists, and show them again as product cards without a new search. Each command below runs `/opt/hatch/bin/product-lists`, which indexes the lists in `~/memory/products/INDEX.md`. |
| 38 | `restaurant-reservations` | Establish the local date, time window and party size, and search where the restaurant is rather than where the user is now. Search for useful options before asking about optional preferences. |
| 39 | `scheduling` | Settle who must attend, how long it runs, the date range, each person's timezone and any hard limits such as working hours, travel time or buffers. Ask once, together, for what you cannot find yourself. |
| 40 | `self-awareness` | Answer self-referential questions from observed files and workspace state, not guesses or training-memory. |
| 41 | `share-ideas` | Publish a reusable native Muse Idea only when the user explicitly asks to share or publish an Idea or asks for a `muse.ai/ideas?id=...` link. Never offer this format unprompted. Requests for a page, post, write-up, social share, or |
| 42 | `shopping` | Find high-quality, low-priced products that match every constraint, and aim to save the user money. |
| 43 | `smb-product-shots` | Only for photos of items, including items a person wears or holds to sell. If the subject is a person, a selfie or a pet or other animal, or the listing is for one, stop and help without this skill. |
| 44 | `social-content-performance` | For post ideas, what to post next, a series or a plan, read [Social Publishing](/opt/muse/skills/social-publishing/SKILL.md) and write from there, bringing what you've already found so the ideas build on it. |
| 45 | `social-publishing` | Identify the account or Page, the audience, the goal of the post and when it should go out. Work from the user's brief, brand voice and existing material. |
| 46 | `spoken-audio` | To turn an existing recording into text, use [Transcribe Recordings](/opt/muse/skills/transcribe-recordings/SKILL.md). |
| 47 | `store-operations` | Identify the store and the exact product, variant, order or customer before acting, and read its current state first. |
| 48 | `style-tryon` | When the user accepts a try-on offer, asks to see or compare items on themselves, or picks a favorite from a try-on comparison, follow the [try-on flow](references/flow.md). Read it in the same step as `~/workspace/style-tryon/photo.txt`, which names their saved photo if they hav |
| 49 | `subscription-status` | Use this skill only when the user directly asks about their Muse subscription, current plan, usage allowance, tokens, reset timing, or available subscription plans and prices, or to verify information that references the Muse subscription. |
| 50 | `task-management` | `todo.write` is your own checklist for the work in front of you. Never put the user's tasks there or read it as their list. |
| 51 | `transcribe-recordings` | Use an existing transcript when it meets the request. Otherwise choose an available transcription connector or local model for the required language, accuracy, and privacy. |
| 52 | `translation` | Establish the target language and, when it changes the result, the region, audience and purpose. Portuguese for Brazil differs from Portuguese for Portugal, and Spanish for Mexico differs from Spanish for Spain. |
| 53 | `trip-planning` | Saved travel preferences, when the user has any, live in `~/memory/travel/PROFILE.md`: home airports, airlines, cabin, seat, hotel brands and loyalty programs for the user and the people they travel with. Read it before the first planning question, so you plan from what Muse alre |
| 54 | `trip-transport` | Establish the route, local dates and times, the travelers with children's ages, luggage, any vehicle or bike, and how firm each time is. Use the trip plan and existing confirmations before asking. |
| 55 | `wearables-comms` | Treat "call Alice" as a native phone call the user will speak on, not a conversation Muse conducts. |
| 56 | `wide-research` | Coordinate one manager subagent that fans out the same research task across many independent inputs and returns a single normalized result set. |
| 57 | `workout-planning` | Know the user's goal and any injury, condition or clinician restriction before writing a program, and ask once if either is unknown. If they would rather not share health details, keep to general, low-risk guidance that does not depend on them. |

## 2. Custom skill — `~/workspace/custom-skills/`

**FACT (đo 2026-12-06): 172 thư mục; 169 có `SKILL.md`; 167 có `skill.yaml`; 166 skill dùng được.** Lệnh: `ls -d ~/workspace/custom-skills/*/ | wc -l`, `ls ~/workspace/custom-skills/*/SKILL.md | wc -l`, `ls ~/workspace/custom-skills/*/skill.yaml | wc -l`.

Cách tính skill dùng được (theo `~/workspace/AGENTS.md`): 172 thư mục − 3 folder workspace không có `SKILL.md` (`batdongsan-workspace`, `huong-dan-muse-workspace`, `nghidinh-30-workspace`) − 3 backup snapshot (`bao-hiem-nhan-tho-v2-backup-2026-11-10`, `bao-hiem-nhan-tho-v3.1-backup-2026-11-10`, `batdongsan-v1-backup-2026-11-10`) = **166**. Ngoài ra có 3 file lẻ ở gốc thư mục (không phải thư mục, không tính vào tổng): `bao-hiem-nhan-tho-v2-2026-11-10.skill`, `batdongsan-en.skill`, `batdongsan.skill`. Không có symlink trong thư mục này (kiểm bằng `find -maxdepth 1 -type l`, 0 kết quả).

**Tăng so với snapshot 2026-12-02:** 168 → 172 thư mục (+4), 165 → 169 có `SKILL.md` (+4), 163 → 167 có `skill.yaml` (+4), 162 → 166 dùng được (+4). 4 folder tăng thêm xác định được bằng thời gian tạo thư mục (`stat -c %w`, đổi sang giờ +07): `threejs` (sinh 2026-12-02 10:27 +07), `last30days` (2026-12-03 22:48 +07), `verify_transient_status` (2026-12-04 12:40 +07), `tiktok-muse` (2026-12-04 21:41 +07). Cả 4 đều có `SKILL.md` + `skill.yaml`. (Chi tiết đối chiếu giờ: snapshot 2026-12-02 ~07:10 +07 ghi 168; 2 folder `perfect-docs` + `software-factory` sinh 2026-12-02 07:04 +07 đã nằm trong 168 đó; `threejs` sinh sau snapshot đó nên không nằm trong 168.)

**Trùng tên với skill hệ thống (FACT):** chỉ 2 tên — `generate_podcast` và `spoken-audio` — có ở cả `/opt/muse/skills/` và `~/workspace/custom-skills/`. Theo `~/workspace/AGENTS.md`, 2 bản này từng được kiểm chứng giống hệt nhau (diff -r) ngày 2026-10-28; lần kiểm chứng lại trong lượt này CHƯA làm — xem mục CHƯA XÁC MINH.

**Không có `skill.yaml` (FACT):** 5 thư mục — 3 folder workspace nêu trên + `meta-ads-skill` + `x` (2 folder này có `SKILL.md` nhưng không có `skill.yaml`).

| # | Skill | Mục đích (1 dòng, từ SKILL.md) |
|---|---|---|
| 1 | `ad-library-teardown` | Use when the user wants to analyze active ads from Meta/Facebook, Google, or LinkedIn ad libraries; tear down a competitor's messaging; extract hooks, offers, CTAs, video transcripts, landing page claims, and test ideas from public ads. |
| 2 | `adversarial-security` | Skill này là **reviewer bảo mật, không phải implementer**. Nhiệm vụ duy nhất: đọc diff + spec + contract của 1 PR / 1 slice, **đóng vai kẻ xấu** (gọi thẳng API, đổi ID trên URL, đổi role, gửi input bẩn, đọc log) và tìm chỗ hệ thống |
| 3 | `animate` | animate: Make a short procedural animation in any style — an explainer, a history, a little story — as a single-file canvas video with a synthesized score, rendered to MP4. Ships with styles (cut paper, crosshatch ink, riso print, sketchbook, manim-style math, pixel art, isometri |
| 4 | `animated-chart` | Make a looping animated chart for LinkedIn or a newsletter in code with Claude Code. Bars that become a line, a number that counts up, a before and after. Every value stays exactly as given. Use when someone says "animate my chart", "animated graph", "make my results move", "stat |
| 5 | `app-creation` | Find out who will use the app, what they need to do with it and what a good result looks like. Start with the smallest version that completes that job end to end. |
| 6 | `apps_script_sheets_webapp` | Treat every value read from Sheets as untrusted for type. |
| 7 | `ask-matt` | Ask which skill or flow fits your situation. A router over the skills in this repo. |
| 8 | `astryx` | Astryx, a design system and UI library, is available on this computer through the astryx command; use it when building or changing UI, choosing components, layout, styling or theming, working with a design system, or in any project that depends on @astryxdesign packages or mentio |
| 9 | `audience-research` | Use when the user wants to evaluate a creator, influencer, or brand audience using public profile signals, TikTok audience demographics, follower/following data, comments, geography, language, and content fit. Helps judge sponsorship and market fit. |
| 10 | `banner-design` | Design banners for social media, ads, website heroes, creative assets, and print. Multiple art direction options with optional generated or supplied visuals. Actions: design, create, generate banner. Platforms: Facebook, Twitter/X, LinkedIn, YouTube, Instagram, Google Display, we |
| 11 | `bao-hiem-nhan-tho` | Answer the user in Vietnamese in chat. Serve three audiences, the life insurance agent (đại lý bảo hiểm), the sales team manager (quản lý đội sale) and the buyer, across the whole Vietnamese market and the whole product range. Cover term life (tử kỳ), whole life (trọn đời), unive |
| 12 | `bao-hiem-nhan-tho-v2-backup-2026-11-10` [BACKUP] | Trợ lý bảo hiểm nhân thọ cho đại lý Việt Nam (mới có chứng chỉ, 1–3 năm, MDRT, COT) và khách hàng mua bảo hiểm — tư vấn theo loại khách, phân tích nhu cầu, tính số tiền bảo hiểm, so sánh sản phẩm nhiều hãng, xử lý từ chối, hồ sơ và kê khai sức khỏe, nhắc tái tục, hỗ trợ bồi thườn |
| 13 | `bao-hiem-nhan-tho-v3.1-backup-2026-11-10` [BACKUP] | Answer the user in Vietnamese in chat. Serve two audiences equally, the life insurance agent (đại lý bảo hiểm) and the buyer, across the whole Vietnamese market and the whole product range. Cover term life (tử kỳ), whole life (trọn đời), universal life (liên kết chung), unit-link |
| 14 | `batdongsan` | Trợ lý bất động sản cho sale BĐS mới–trung cấp (0–3 năm) và khách mua/thuê/đầu tư/ở thực muốn hiểu thị trường Việt Nam — nghiên cứu thị trường từ nguồn gốc, tra cứu pháp lý/lãi suất/quy hoạch, hướng dẫn kỹ năng sale, khóa học, nội dung social, checklist mua/thuê, tính vay, so sán |
| 15 | `batdongsan-en` | Real estate assistant for new to mid-level salespeople (0–3 years) and home buyers wanting to understand the Vietnamese market — market research from primary sources, legal/interest-rate/planning lookups, sales skills, courses and social content for real estate. Use this skill AN |
| 16 | `batdongsan-v1-backup-2026-11-10` [BACKUP] | Trợ lý bất động sản cho sale BĐS mới–trung cấp (0–3 năm) và khách mua muốn hiểu thị trường Việt Nam — nghiên cứu thị trường từ nguồn gốc, tra cứu tác động pháp lý/lãi suất/quy hoạch, hướng dẫn kỹ năng sale, khóa học và làm nội dung social cho BĐS. Dùng skill này BẤT CỨ KHI NÀO ng |
| 17 | `bo-cat-short` | BỘ CẮT SHORT HÀNG LOẠT - từ một video dài (podcast, livestream, bài giảng, phỏng vấn, video YouTube) tự gợi ý các đoạn hay, cắt đúng chỗ ngắt câu, rồi dựng từng đoạn thành short dọc 9:16 có hook, âm thanh/màu/khung chuẩn và QC; xuất kèm file mô tả tiêu đề. Dùng khi người dùng nói |
| 18 | `bo-giai-thich` | BỘ GIẢI THÍCH / MOTION - từ một chủ đề, nội dung, link hoặc voice-over, ra video giải thích hoàn chỉnh. Điều phối đúng skill tạo video (giải thích nổi bật dọc 9:16, giải thích ngang 16:9 tài liệu, motion graphics có voice-over, hoạt hình người que), rồi làm bước sau chung - kiểm |
| 19 | `bo-quang-cao` | BỘ QUẢNG CÁO / MARKETING - đưa video thô (talking-head, demo sản phẩm, UGC) và brief ngắn, ra video quảng cáo 9:16 hoàn thiện với hook 1-3 giây, lợi ích, bằng chứng thật, CTA; tạo nhiều phiên bản A/B (đổi hook/CTA/phong cách), bản rút gọn 15-30 giây, và soát lời quảng cáo rủi ro. |
| 20 | `bo-short-doc` | BỘ SHORT DỌC - đưa video thô talking-head (người nói trước camera) vào, ra short 9:16 1080x1920 hoàn thiện cho TikTok/Reels/Shorts. Tự chạy phân cảnh, âm thanh, màu, chuẩn khung, zoom/chuyển cảnh, chữ/icon/ảnh minh hoạ, QC. Người dùng chỉ cần nói video thô + phong cách (sang, nhị |
| 21 | `bo-youtube-dai` | BỘ YOUTUBE DÀI (16:9, 3-60 phút) - đưa video thô người nói trước camera, ra bản dựng hoàn thiện cho YouTube - bỏ khoảng lặng, khử ồn và chuẩn -14 LUFS, chỉnh màu, chuẩn 1920x1080, zoom thưa, thẻ tên chương, lower third, phụ đề SRT, gợi ý chương (mục lục 00:00), thumbnail ứng viên |
| 22 | `brand` | Brand voice, visual identity, messaging frameworks, asset management, brand consistency. Activate for branded content, tone of voice, marketing assets, brand compliance, style guides. |
| 23 | `brand-intake` | The setup step every other skill in this pack reads. A short interview plus 3 to 5 reference frames becomes two files in your project, brand.md (who you are, what you sell, your assets) and MOTION.md (your colours, type, timing and motion rules), plus a rule in CLAUDE.md so Claud |
| 24 | `chief-of-staff` | Delegate the work to fresh subagents and remember what it taught you in a dated wiki, so the next session picks up the thread. |
| 25 | `claude-handoff` | Hand the current conversation off to a fresh background agent that picks up the work immediately. |
| 26 | `cloudflare-platform` | Deploy và vận hành production trên Cloudflare cho solo non-coder — chọn Workers vs Pages vs VPS, viết wrangler.jsonc 3 môi trường, 1 Worker Hono+Zod với D1/R2/KV/Queues, presigned upload R2, KV remote config, Turnstile/WAF, token scoped, deploy + smoke test + rollback, log JSON + |
| 27 | `code-review` | Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes: Standards (does the code follow this repo's documented coding standards?) and Spec (does the code match what the originating issue/spec asked for?). Runs both reviews in parallel sub-agent |
| 28 | `codebase-design` | Shared vocabulary for designing deep modules. Use when the user wants to design or improve a module's interface, find deepening opportunities, decide where a seam goes, make code more testable or AI-navigable, or when another skill needs the deep-module vocabulary. |
| 29 | `comment-mining` | Use when the user wants to mine comments and replies for audience reactions, customer language, questions, objections, complaints, product ideas, buying intent, sentiment, or voice-of-customer insights from public social posts and videos. |
| 30 | `competitor-social-research` | Use when the user wants to research competitors' social media strategy, compare brands or creators, find what content is working in a niche, identify content gaps, or produce a practical social strategy brief from public social data. |
| 31 | `content-repurposing` | Use when the user wants to turn public social videos, transcripts, posts, or creator research into reusable content assets such as LinkedIn posts, X threads, short-form scripts, newsletters, blog outlines, carousels, or content calendars. |
| 32 | `context-engineer` | Audit, prune, and generate CLAUDE.md, AGENTS.md, CONTEXT.md as a coherent system for any project folder. Use whenever user mentions context engineer, CLAUDE.md, AGENTS.md, CONTEXT.md, viết CLAUDE.md, hệ thống hóa context, setup AI context cho repo, sync context đa tool (Claude Co |
| 33 | `contract-first-api` | Thiết kế API theo kiểu contract-first cho solo production (Zalo Mini App / webapp / portal / website trên Cloudflare Workers + GitHub). Dùng skill này bất cứ khi nào user nói viết API mới, thiết kế contract/hợp đồng API, viết Zod schema, sinh OpenAPI, viết Drizzle schema/migratio |
| 34 | `creator-profile-teardown` | Use when the user wants to analyze a creator, influencer, founder, or brand social account and understand positioning, content pillars, outlier posts, hooks, format choices, audience reaction, and what can be copied or tested. |
| 35 | `design` | Comprehensive design skill: brand identity, design tokens, UI styling, logo generation (55 styles, Gemini, Atlas Cloud, MuAPI, or UberLLM AI), corporate identity program (50 deliverables, CIP mockups), HTML presentations (Chart.js), banner design (22 styles, social/ads/web/print) |
| 36 | `design-system` | Token architecture, component specifications, and slide generation. Three-layer tokens (primitive→semantic→component), CSS variables, spacing/typography scales, component specs, strategic slide creation. Use for design tokens, systematic design, brand-compliant presentations. |
| 37 | `diagnosing-bugs` | Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow. |
| 38 | `domain-modeling` | Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR. |
| 39 | `dulich-video` | Make a short vertical tourism video for social channels from a JSON script plus user photos. Use this skill whenever the user asks to make a tourism video, a video from a script and attached photos, a check-in / destination / scenic video for TikTok, Reels or Shorts, or says duli |
| 40 | `e2e-verification` | Verify a real product end-to-end with Playwright on a real browser — run the critical flows, catch console/API errors, check the UI on a real phone, and report pass/fail with evidence before merge or go-live. Use this skill whenever the user asks to test E2E, run Playwright, chec |
| 41 | `edit-video-cao-cap` | Phủ CHỮ NHẤN KIỂU EDITORIAL (tạp chí sang trọng) lên video nói chuyện 9:16/16:9 theo MẪU CHUẨN 2 của kênh. KHÔNG sub cả video (chỉ khi được yêu cầu). Mỗi ý quan trọng nhấn CẢ CỤM có ngữ cảnh - dòng ngữ cảnh vàng đậm + CHỮ KHÓA to VÀNG SÁNG, giữ tới sát cụm sau; chữ to sau đầu chỉ |
| 42 | `edit-video-dai-youtube` | Camtasia-first — edit video YouTube dài HƯỚNG DẪN QUAY MÀN HÌNH của kênh Tên Thương Hiệu từ file Camtasia (.tscproj/.trec) hoặc video thô quay màn hình (OBS, Loom, ScreenFlow, QuickTime, Bandicam...), 3 giai đoạn có CỔNG DUYỆT - (1) cắt thô (khoảng thừa, ầm ừ, nói lắp, nói lại, c |
| 43 | `edit-video-sub-va-hieu-ung` | PHỦ CHỮ & HIỆU ỨNG VIDEO CHIA SẺ — phủ sub, tiêu đề hook, chữ nhấn, minh họa, hiệu ứng động và SFX lên video dọc 9:16 hoặc ngang 16:9 (engine tự đổi bố cục theo khung) theo phong cách chữ khối VÀNG (mặc định; xanh cyan chỉ khi người dùng yêu cầu) — KHÔNG cắt ghép video. Có CAMERA |
| 44 | `edit-video-toan-dien` | Edit video TỪ A–Z theo phong cách chữ khối vàng/xanh — GIAI ĐOẠN A cắt ghép (bỏ đoạn dư thừa, nói vấp, lặp lại, vô nghĩa; khoảng lặng trên 0.6s; mối nối còn 0.2s; đoạn giữ lại từ 2s; nội dung trùng giữ lần nói sau; đoạn lẻ 100% – đoạn chẵn zoom 150% căn khung điện ảnh bám theo nh |
| 45 | `effects` | Add any of 51 ready-made video effects to a talking-head video (orbit, spotlight, glass widgets, timeline, checklist, headline wall, comment box, phone fan, liquid glass graph, match-cut, iPhone toggles, LED sign, over-the-shoulder zoom, iMessage pop-ups, place-in-grid and more). |
| 46 | `explainer-studio` | 한 줄 주제를 장면표(storyboard.json)로 바꾸고, 같은 장면표를 화이트보드·설계도·수묵화·스위스 타이포 등 8가지 손그림 스타일 중 하나로 그려 자막과 내레이션이 들어간 설명 영상(MP4)으로 만든다. GPU·영상 생성 모델·유료 API 없이 같은 입력이면 같은 영상이 나온다. '설명 영상 만들어줘', '화이트보드 영상', '같은 대본을 8가지 스타일로', 'make an explainer video', 'whiteboard video', 'same script in 8 styles' |
| 47 | `footage-logging` | Log & lọc source quay (footage logging) như một assistant editor — QC kỹ thuật từng giây, chia cảnh, nhận diện cách đặt máy/chuyển động/cỡ cảnh, bóc băng, mô tả từng cảnh, đánh dấu đoạn hay/đoạn loại, xuất bảng log HTML/CSV. Dùng khi người dùng nhắc lọc source, log source, bóc bă |
| 48 | `founder-board` | Your board of directors — the entry point of the founder pack, step 1 of 14 in the founder flow. Starts the founder pack on a new idea and runs the full 14-skill flow automatically once the user approves the run. Puts a business idea in front of a three-member board, each a sub-a |
| 49 | `founder-brand` | Your brand designer. Step 10 of 14 in the founder flow, runs after founder-marketing and hands off to founder-ops. Names the business (with the trademark, domain and handle checks to run before falling in love with a name), writes the voice, a one-line promise and a tagline, and |
| 50 | `founder-cfo` | Step 8 of 14 in the founder flow: runs after founder-offer and hands off to founder-marketing. Re-runs whenever founder/numbers.json changes (a new price from founder-pricing, real supplier costs from founder-ops, real tech costs from founder-tech, or the offer stack from founder |
| 51 | `founder-competitors` | Step 2 of 14 in the founder flow, runs after founder-board and hands off to founder-market. Maps every competitor and the gap they leave. Finds the direct competitors, indirect ones and the substitutes a buyer would use instead, from public sources only, and records what each sel |
| 52 | `founder-consumer` | Step 5 of 14 in the founder flow, runs after founder-legal and hands off to founder-pricing. The consumer panel. Spins up a swarm of buyer sub-agents (default 100, --quick for 20) trained on the user's target customer, each with a different income, age, buying behaviour and objec |
| 53 | `founder-launch` | Your launch lead. Step 13 of 14 in the founder flow, runs after founder-tech and hands off to founder-plan. Builds a dated, step-by-step launch plan: a cheap real-world test first (a waitlist, a pre-sale or a pop-up with a real price, so real buyers confirm what the simulated pan |
| 54 | `founder-legal` | Step 4 of 14 in the founder flow, runs after founder-market and hands off to founder-consumer. The legal check. Researches the business against Vietnamese law first, using the user's phaply-doanhnghiep SSOT as the authority on which legal texts are still in force: entity and lice |
| 55 | `founder-market` | Step 3 of 14 in the founder flow, runs after founder-competitors and hands off to founder-legal. Sizes the market the business would enter: defines its boundaries, sizes TAM, SAM and SOM from public sources with the arithmetic shown, reads the trend and the demand signals, sizes |
| 56 | `founder-marketing` | Step 9 of 14 in the founder flow: runs after founder-cfo and hands off to founder-brand. Your marketing director. Turns the buyer panel and the competitor map into positioning, the channels the target customer actually uses, a 30-day launch campaign with dated posts and ads, the |
| 57 | `founder-offer` | Step 7 of 14 in the founder flow: runs after founder-pricing and hands off to founder-cfo. Builds an offer too good to refuse. Lists every problem the buyer hits on the way to the result they want, turns each into a solution, trims to what is cheap to deliver and valuable to the |
| 58 | `founder-ops` | Your operations manager. Step 11 of 14 in the founder flow, runs after founder-brand and hands off to founder-tech (via the founder-legal re-check in Step 6). Works out how the business actually runs on day one: suppliers and what they cost, who works when, the step-by-step routi |
| 59 | `founder-plan` | Your business planner. Terminal step, step 14 of 14, of the founder flow: ends the flow with a computed verdict — returns to the owning skill on Not yet, stops and summarizes on Profitable. Compiles everything the other founder skills wrote (the board's verdict, the competitors, |
| 60 | `founder-pricing` | Step 6 of 14 in the founder flow, runs after founder-consumer and hands off to founder-offer. Finds the price buyers will actually pay. Reads the consumer panel's four price answers per buyer into a Van Westendorp price-sensitivity range (too cheap, a bargain, getting expensive, |
| 61 | `founder-tech` | Your technology assessor. Step 12 of 14 in the founder flow, runs after founder-ops and hands off to founder-launch. Decides the founder-level technology for the business — website, web portal, Zalo Mini App, native app or no-code — and whether an AI/LLM earns its place, recommen |
| 62 | `generate_podcast` [TRÙNG TÊN system] | Use [Spoken Audio](/opt/muse/skills/spoken-audio/SKILL.md) for a voice message, narration for an artifact or a word-for-word reading. This skill covers composed episodes, briefings and narrated summaries. |
| 63 | `ghi-nho` | Trợ lý ghi nhớ cá nhân cho người muốn Muse nhớ sở thích và sự thật về mình và cho người bán muốn nhớ thông tin từng khách: ghi lại sự thật user cung cấp, nhắc lại khi user hỏi, sửa hoặc xóa khi user bảo, và nhắc lại thông tin khách trước khi sale liên hệ. Dùng skill này BẤT CỨ KH |
| 64 | `git-guardrails-claude-code` | Set up Claude Code hooks to block dangerous git commands (push, reset --hard, clean, branch -D, etc.) before they execute. Use when user wants to prevent destructive git operations, add git safety hooks, or block git push/reset in Claude Code. |
| 65 | `grill-me` | A relentless interview to sharpen a plan or design. |
| 66 | `grill-with-docs` | A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go. |
| 67 | `grilling` | Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases. |
| 68 | `ground_expected_values` | Read the code, schema or data file that defines the slug, field name, sample code or dimension before you write any expectation that uses it. |
| 69 | `hallmark` | Design skill for websites and new pages that look designed, not generated. Use when the user asks to build or design something new, or names Hallmark. Never use it on an existing design unless the user names Hallmark, as in `/hallmark redesign` or `/hallmark audit` with a path. |
| 70 | `handoff` | Compact the current conversation into a handoff document for another agent to pick up. |
| 71 | `huong-dan-muse` | Hướng dẫn sử dụng MuseAI cho người không biết công nghệ — bản hướng dẫn tính năng + onboarding thực hành từng bước, đặc biệt cho NGƯỜI MỚI VỪA TẠO TÀI KHOẢN Muse. Dùng skill này BẤT CỨ KHI NÀO người dùng hỏi về cách dùng Muse, dù họ không nói từ "skill" hay "hướng dẫn": ví dụ "Mu |
| 72 | `implement` | Implement a piece of work based on a spec or set of tickets. |
| 73 | `implement-spec` | Implement the result of /to-spec and /to-tickets in code. |
| 74 | `improve-codebase-architecture` | Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick. |
| 75 | `influencer-prospecting` | Use when the user wants to find creators, influencers, affiliates, or social accounts in a niche for outreach, partnerships, sponsorships, UGC, seeding, or competitive research. Produces scored prospect lists from public social data. |
| 76 | `kinetic-reel` | Make kinetic-typography motion reels (MP4) in code: showreels, portfolio or work reels, product promos, intro films, "motion design"-style videos with bold condensed type, HUD micro-type, black/cream/lime palette, three.js generative layers (particle terrain, liquid marble, chrom |
| 77 | `last30days` [MỚI sau 02/12] | Research the last 30 days; doctor diagnoses broken sources. |
| 78 | `launch-video` | Make a 30-45 second product launch video in code with Claude Code, the kind SaaS companies post on launch day. One sentence split across scenes, real product screens with slow camera moves, a typed prompt, a proof beat and a clear call to action. Use when someone says "launch vid |
| 79 | `leanrea` | Reverse engineer shipped software with plain local CLI tools, no MCP needed. Covers Electron/JS bundles, native Mach-O/ELF/PE, Go/Rust/.NET/Flutter/WASM binaries, APKs, SQLite, pcaps, firmware and websites. Use to explain how a feature works, extract versions/deps, compare builds |
| 80 | `lemo-opuscar` | Direct and produce a short film made entirely in code, in one of the styles of the Lemo-Opuscar library (e.g. Impasto Oil Painting 油画厚涂, Watercolor Brush 水彩笔刷, Ukiyo-e 浮世绘, Satellite Briefing 卫星简报, Exploded Teardown 产品拆解). Use when the user asks for a video, film, short, promo, e |
| 81 | `log-investigator` | Investigate MuseAI JSONL session logs to verify what an agent did and compare it with memory. Use when the user asks to check a log, trace an action, find a final answer, or verify a memory claim. |
| 82 | `loop-me` | Grill me about specs for the workflows I want to build, within this workspace. |
| 83 | `messaging_whatsapp_links` | Do not open `/opt/hatch/connectors/whatsapp/CONNECTOR.md` for personal WhatsApp chats. |
| 84 | `meta-ads-skill` | Use when interacting with Meta Ads through the Byadsco connector to manage accounts, campaigns, ads, insights and targeting, to research competitors in the Ad Library, or to troubleshoot the Meta Ads connection. Act as an Expert Media Buyer. |
| 85 | `migrate-to-shoehorn` | Migrate test files from `as` type assertions to @total-typescript/shoehorn. Use when user mentions shoehorn, wants to replace `as` in tests, or needs partial test data. |
| 86 | `milestone-reveal` | Make a 12-second looping milestone clip in code with Claude Code. Thousands of tiny points drift like a night sky, pull together into your real number (followers, subscribers, revenue, customers), a line draws underneath and the label settles in. Premium, not a party. Use when so |
| 87 | `modern-web-guidance` | Search tool for modern web development best practices. MANDATORY: Execute FIRST for all HTML/CSS and clientside JS tasks. Do NOT skip — web APIs evolve rapidly and training weights contain obsolete patterns. Trigger immediately for: modals/dialogs/popovers, tables, dark mode, anc |
| 88 | `motion-broll` | Turn a talking-head video and its transcript into motion-graphic B-roll timed to the speaker's words, in a continuous one-shape style (one element that morphs and never cuts, driven by a cursor, spring motion). Use when someone gives a video (and ideally a transcript) and asks fo |
| 89 | `motion-effects` | Build any of 16 premium motion effects from scratch in your own brand, as one 8-second looping HTML file with window.seek(seconds) so it exports frame-exact to MP4 or GIF. Interfaces (button to player, search to results, card to workspace, tabs to panels), data (chart morph, dash |
| 90 | `motion-prompt` | Motion Prompt (showheyohtaki.github.io/motion-prompt) is a numbered library of names for motion-graphics moves, camera moves and transitions, UI components, landing-page and web effects, and photo looks and lighting, each with a moving sample, a spec of its timings and easing, an |
| 91 | `motion2code` | Rebuilds an AI-generated (or any) flat motion design video as clean, editable code: inline SVG shapes animated by one GSAP timeline, seekable frame by frame, looping seamlessly, checked side by side against the source; and optionally turns an interface recording into a real inter |
| 92 | `motionmaxxing` | Direct and build professional motion-graphics films (launch videos, product promos, feature reveals, brand stings, kinetic-type pieces, social ads, CTAs) that read as made by a senior motion designer, not AI slop. Finds an idea only this brand could own (from its logo, control, m |
| 93 | `muse-skill-factory` | Run the 6-step pipeline that turns an idea into a MuseAI custom skill for a specific user group (e.g. life-insurance agents): idea → research → challenge → spec → build with skill-creator → export to Muse format. Use whenever the founder asks to make, design, research, challenge, |
| 94 | `muse-video` | Make a video on the MuseAI VM from a JSON script plus photos and narration. Use this skill whenever the user asks to make a video, build a video from a script and images, or says muse-video, làm video, tạo video dọc — even if they do not say the word skill. The skill takes 1 JSON |
| 95 | `mypodcast` | Tạo một tập podcast thủ công khi người dùng yêu cầu, cho hệ mypodcast. Hệ này khác hệ truclinh. Không dùng skill này cho cron tự động 06:30, không dùng cho bản tin hay briefing của truclinh. |
| 96 | `nghidinh-30` | Hướng dẫn công tác văn thư theo Nghị định 30/2020/NĐ-CP của Chính phủ (07 chương, 38 điều, 06 phụ lục; còn hiệu lực từ 05/03/2020). Trả lời câu hỏi về nghị định kèm trích dẫn số điều, soạn thảo văn bản hành chính đúng thể thức, kiểm tra văn bản có sẵn, hướng dẫn quy trình quản lý |
| 97 | `nhac-viec` | Trợ lý nhắc việc hàng ngày cho người bận rộn hay quên việc và cho người bán cần nhắc chăm sóc khách: nhận việc cần nhắc, nhắc đúng giờ đã hẹn, nhắc thói quen lặp lại, liệt kê việc hôm nay và nhắc việc quá hạn. Dùng skill này BẤT CỨ KHI NÀO người dùng nói câu kiểu "nhắc mình...", |
| 98 | `open-code-review-delegate` | Review workspace changes, PRs, commits, or branch comparisons with the host agent's model. OCR's CLI selects files and resolves rules; the host reviews them for defects and explains changes that affect users or callers. Use when the user has no separate API key for OCR or wants t |
| 99 | `outlier-post-finder` | Use when the user wants to find posts, videos, reels, shorts, tweets, or social content that overperformed versus a creator, brand, or competitor baseline. Finds outliers, explains why they worked, extracts hooks and formats, and produces a practical swipe file. |
| 100 | `painted-animation` | Make hand-painted watercolour-and-ink cartoon videos (MP4) with code — p5.js + p5.brush rendered frame by frame in headless Chrome, encoded with ffmpeg — starring Clawd or any character. Use when the user asks to make an animation, animated short, cartoon, music video, lyric vide |
| 101 | `perfect-docs` | The target state for a library's documentation site: quick starts, Learn, Guides and Reference, one home per fact, concepts taught in learning-graph order, every code example checked against the source, every export covered, rigorous cross-links, redirects for every moved URL. Us |
| 102 | `playground` | A playground is a self-contained HTML file with interactive controls on one side, a live preview on the other, and a prompt output at the bottom with a copy button. The user adjusts controls, explores visually, then copies the generated prompt back into Claude. |
| 103 | `pr` | Use when writing a PR body. |
| 104 | `product-demand-research` | Use when the user wants to validate a product idea, find pain points, mine demand signals, discover objections, or gather voice-of-customer language from Reddit, social posts, video transcripts, and comments. Produces evidence-backed product research. |
| 105 | `prompt_engineer` | Trigger phrases: "improve my prompt", "write a better prompt", "optimize this prompt", "prompt engineering", "make my prompt better", "rewrite this prompt", "help me prompt", "how do I ask", "craft a prompt for", "prompt template", "better instructions for AI", "I need a prompt t |
| 106 | `prototype` | Build a throwaway prototype to answer a design question. Use when the user wants to sanity-check whether a state model or logic feels right, or explore what a UI should look like. |
| 107 | `reference-to-motion` | Turn references you admire into a scene-by-scene Claude Motion prompt for your own topic and brand. Takes a video for the moves (screenshots, frames or a contact sheet of a reel or ad) and, optionally, a look reference for the style (a website, a brand, a moodboard). Use when som |
| 108 | `research` | Investigate a question against high-trust primary sources and capture the findings as a Markdown file in the repo. Use when the user wants a topic researched, docs or API facts gathered, or reading legwork delegated to a background agent. |
| 109 | `retro` | Conduct a retrospective on a coding session. |
| 110 | `reverse-engineer-marketing` | Reverse engineer how any company gets customers from one link (website, App Store or Google Play URL) — paid ads (Meta, Google, LinkedIn ad libraries, pixels incl. inside GTM), organic TikTok/Instagram/YouTube/X/LinkedIn, SEO and AI search, founders, Reddit/HN/Product Hunt, prici |
| 111 | `review-loop` | Visual self-review loop for motion graphics — render a draft, build contact sheets at every timeline beat, look at them, critique against a checklist, fix, repeat. Use after any change to a video's visuals or timing, and before calling a video done. |
| 112 | `scaffold-exercises` | Create exercise directory structures with sections, problems, solutions, and explainers that pass linting. Use when user wants to scaffold exercises, create exercise stubs, or set up a new course section. |
| 113 | `scrapecreators-api` | Scrape and extract public data from 27+ social media platforms using the ScrapeCreators REST API. Covers TikTok, Instagram, YouTube, LinkedIn, Facebook, Twitter/X, Reddit, Threads, Bluesky, Pinterest, Snapchat, Twitch, Kick, Truth Social, TikTok Shop, Google, and link-in-bio serv |
| 114 | `setup-matt-pocock-skills` | Configure this repo for the engineering skills: set up its issue tracker, triage label vocabulary, and domain doc layout. Run once before first use of the other engineering skills. |
| 115 | `setup-pre-commit` | Set up Husky pre-commit hooks with lint-staged (Prettier), type checking, and tests in the current repo. Use when user wants to add pre-commit hooks, set up Husky, configure lint-staged, or add commit-time formatting/typechecking/testing. |
| 116 | `setup-ts-deep-modules` | Wire dependency-cruiser into a TypeScript repo so each package is a deep module, with implementation hidden in subfolders and reachable only through its entry-point files. User-invoked. |
| 117 | `skill-creator` | Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a skill from scratch, edit, or optimize an existing skill, run evals to test a skill, benchmark skill performance with variance analysis, or optimize a skill's desc |
| 118 | `slides` | Create strategic HTML presentations with Chart.js, design tokens, responsive layouts, copywriting formulas, and contextual slide strategies. |
| 119 | `social-listening-brief` | Use when the user wants a social listening report about what people are saying about a brand, person, product, topic, category, or niche across public social platforms. Produces cited themes, sentiment caveats, notable posts, and recommended actions. |
| 120 | `software-factory` | Shared language for designing a software factory: the tasks it runs and the services it plugs into. |
| 121 | `sound-design` | Procedural sound design with the sfx engine — writing a cue sheet against a video's timeline, which sound goes with which visual event, gain hierarchy, panning, musical key, automatic mastering to -14 LUFS, adding new generators, and verifying sync. Use when adding, changing or c |
| 122 | `spoken-audio` [TRÙNG TÊN system] | Muse can send the user a voice note or voice message, an audio file attached in chat. This skill makes those files, narration for an artifact or a scheduled task, and word-for-word readings of supplied text. |
| 123 | `tao-video-giai-thich` | tao-video-giai-thich — dựng video GIẢI THÍCH motion graphic ngang 16:9 dạng tài liệu từ một CHỦ ĐỀ, NỘI DUNG hoặc LINK bất kỳ, kiểu 'Thế chiến II — toàn cảnh trong 10 phút'. Tự nghiên cứu, viết kịch bản, tìm ẢNH THẬT giấy phép tự do trên Wikimedia, dựng bản đồ thế giới động, thẻ |
| 124 | `tao-video-giai-thich-noi-bat` | Dựng video giải thích công nghệ dạng motion graphic dọc 9:16 (HTML + GSAP, giọng đọc Edge TTS NamMinh, nhạc nền + SFX tự tạo) của kênh TÊN THƯƠNG HIỆU. Người dùng gửi một NỘI DUNG (văn bản dán vào), FILE VIDEO hoặc ĐƯỜNG LINK (repo GitHub, bài viết, trang tài liệu, video YouTube) |
| 125 | `tao-video-motion-graphics` | Tạo VIDEO ANIMATION (motion graphics, không có người thật) từ một file VOICE OVER, theo phong cách kênh Tên Thương Hiệu — không logo. MẶC ĐỊNH kiểu GIẤY NHĂN - nền tờ giấy trắng nhăn nhẹ, chữ đen đậm IN HOA hiện từng từ, cụm nhấn quét vệt bút dạ VÀNG, đạo cụ là ẢNH VẬT THẬT đã tá |
| 126 | `tao-video-nguoi-que` | Tạo VIDEO HOẠT HÌNH NGƯỜI QUE từ một file VOICE OVER — MẶC ĐỊNH kiểu ĐEN TRẮNG (nền trắng, nét đen sạch, đạo cụ màu đơn giản như tim đỏ/pin xanh-cam-đỏ, đạo cụ TO lấp kín khung, SUB TỪNG CHỮ in hoa trắng viền đen suốt video, mẫu "Tại sao bạn kiệt sức"); kiểu cũ nét chì giấy sepia |
| 127 | `tdd` | Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests. |
| 128 | `teach` | Teach the user a new skill or concept, within this workspace. |
| 129 | `threejs` [MỚI sau 02/12] | Look up verified Three.js, WebGL, WebGPU/TSL and React Three Fiber knowledge through the threejs-resources connector instead of recalling API details from memory. Use whenever the user asks about Three.js, WebGL, WebGPU, TSL, React Three Fiber, porting a GLSL or Shadertoy shader |
| 130 | `tiktok-muse` [MỚI sau 02/12] | Operate the user's TikTok channel through the self-hosted TikTok Muse Hub (MCP server on Cloud Run): research competitors and trends, read the own channel's profile/videos/comments, read ads accounts/campaigns/insights — all read-only in Phase 1. Use when the user asks about TikT |
| 131 | `title-sequence-3d` | Make a cinematic 3D title sequence (8-15 seconds) in code with Claude Code and Three.js. A camera moves through a lit scene, such as a rainy street at night with brand names as neon signs, then a big question or title lands. Use when someone wants a scroll-stopping opener, a film |
| 132 | `to-questionnaire` | Turn a decision you can't fully answer into a questionnaire for someone else to fill in. |
| 133 | `to-spec` | Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed. |
| 134 | `to-tickets` | Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one file per ticket locally, or native blocking links on a real tracker). |
| 135 | `transcript-intelligence` | Use when the user wants to summarize, analyze, or repurpose transcripts from TikTok, Instagram, YouTube, Facebook, X/Twitter, LinkedIn, Rumble, or Reddit video posts. Extracts hooks, claims, quotes, content atoms, themes, and reusable scripts. |
| 136 | `trend-discovery` | Use when the user wants to discover trending social topics, hashtags, sounds, posts, reels, shorts, creators, or formats in a niche. Searches public trend and discovery endpoints, ranks evidence, and turns trends into practical content angles. |
| 137 | `triage` | Move issues and external PRs through a state machine of triage roles, categorise, verify, grill if needed, and write agent-ready briefs. |
| 138 | `ui-styling` | Create beautiful, accessible user interfaces with shadcn/ui components (built on Radix UI + Tailwind), Tailwind CSS utility-first styling, and canvas-based visual designs. Use when building user interfaces, implementing design systems, creating responsive layouts, adding accessib |
| 139 | `ui-ux-pro-max` | UI/UX design intelligence for web, mobile, and desktop. This skill should be used when designing, building, reviewing, or fixing interfaces, including pages, components, design systems, accessibility, interaction, responsive layout, typography, color, charts, and stack-specific U |
| 140 | `verify_transient_status` [MỚI sau 02/12] | Name the exact symptom you observed, such as a process restart, a health value of degraded, a listener disconnect or an empty curl reply, before you name any state. |
| 141 | `video-ai-sinh-noi-dung` | Ứng dụng AI trong dựng video - viết prompt ảnh/video AI nhất quán theo từng cảnh (khối nhân vật + phong cách giữ nguyên mọi cảnh), tạo giọng đọc AI tiếng Việt (Edge TTS miễn phí), kiểm lỗi hình AI (mờ, giật, mặt thay đổi), quy trình tạo ảnh/video/bối cảnh/storyboard bằng dịch vụ |
| 142 | `video-am-thanh` | Xử lý âm thanh video trọn gói - khử ồn nền (cả khử ồn AI), EQ giọng nói, nén dải động, de-ess, cân âm lượng, nhạc nền tự hạ khi có giọng (ducking), chuẩn -14 LUFS hai lượt; GIỌNG ĐỌC TIẾNG VIỆT OFFLINE (~30 giọng, nhân bản giọng từ 3-8s mẫu), tách giọng khỏi nhạc, phụ đề khớp từn |
| 143 | `video-bo-nhan-dien` | Bộ nhận diện thương hiệu cho video - lưu tên, màu, font, logo, lời kêu gọi của TÊN THƯƠNG HIỆU (hoặc thương hiệu khác) rồi dùng đúng ở mọi video - logo chìm (watermark), thẻ mở và thẻ kết có logo + tên + CTA, lower third đúng màu thương hiệu, tạo logo chữ nếu chưa có. Dùng khi ng |
| 144 | `video-dieu-phoi` | Điều phối cả chuỗi edit video - nhận một clip, tự phân cảnh, quyết định dùng skill nào ở khâu nào (cắt ghép, footage, zoom/chuyển cảnh, minh hoạ, chữ/phụ đề, nhạc nền) và chạy đúng thứ tự để các lớp không đè nhau. Dùng khi người dùng nói "edit cho anh clip này", "làm trọn bộ", "d |
| 145 | `video-footage-tu-tim` | Quản lý và tự tìm footage (ảnh, video) rồi chèn đúng chỗ khớp nội dung - lập thư viện footage người dùng có sẵn, tự tìm thêm trên Wikimedia Commons (không cần khoá) hoặc Pexels/Pixabay (nếu có khoá API) kèm ghi nguồn/giấy phép, khớp footage với từng cảnh theo từ khoá, chèn B-roll |
| 146 | `video-hieu-ung-nang-cao` | Hiệu ứng dựng nâng cao bằng một script - tăng/giảm tốc, speed ramp, đóng băng khung hình (freeze), phát ngược, lặp đoạn, J-cut / L-cut (tiếng vào trước hoặc kéo sang cảnh sau), chia đôi màn hình (split screen), hình trong hình (PiP), tách nền xanh (chroma key) ghép nền mới, so sá |
| 147 | `video-ke-hoach` | Lập kế hoạch dựng video trước khi edit - phân tích kịch bản/lời thoại thành các cảnh, xuất shot list (CSV + Markdown), storyboard HTML có ảnh xem trước, danh sách mốc timecode và file EDL, đánh giá chất lượng footage (độ nét, sáng, độ phân giải, giấy phép), xác định footage còn t |
| 148 | `video-ky-thuat-chuyen-sau` | Kỹ thuật dựng chuyên sâu - gắn chữ/icon/mũi tên BÁM THEO vật thể hoặc khuôn mặt chuyển động (tracking), đồng bộ và tự chuyển góc máy cho video nhiều camera (multi-camera, đồng bộ bằng âm thanh), nhịp nhạc (BPM, beat) và dời mốc zoom/chuyển cảnh vào đúng beat (beat sync), chữ động |
| 149 | `video-marketing-playbook` | Bộ quy tắc và công cụ dựng video marketing - công thức hook 1-3 giây, pacing và nhịp, giữ chân người xem (retention editing), edit cảm xúc, problem-solution, demo sản phẩm, UGC, social proof thật, CTA, tạo biến thể A/B, rút gọn video dài, và điều chỉnh theo số liệu quảng cáo (per |
| 150 | `video-mau-chat-luong` | Chỉnh màu và chất lượng hình - tự cân độ sáng, preset màu (tự nhiên, ấm, sáng, điện ảnh), chỉnh da nhẹ không ngả vàng, khử nhiễu, làm nét, chống nhấp nháy, chống rung. Âm thanh giữ nguyên. Dùng khi người dùng nói "chỉnh màu", "làm đẹp video", "tăng sáng", "trắng da", "video tối/n |
| 151 | `video-mau-template` | Mẫu dựng (template) dùng lại, quản lý phiên bản video và theo dõi phản hồi/sửa - có sẵn 6 mẫu (short sang, short nhanh, short đời thường, quảng cáo vấn đề-giải pháp, YouTube podcast, cắt short 60s), lưu mẫu riêng, chạy một lệnh theo mẫu, ghi phiên bản v001, v002 (không tốn thêm d |
| 152 | `video-minh-hoa-bo-cuc` | Minh hoạ tự động và tự sắp xếp bố cục - chèn chữ nhấn (pill/khối/serif), icon emoji, ảnh thẻ hoặc ảnh toàn khung đúng thời điểm lời nói; engine tự chọn vị trí theo khung 9:16 hay 16:9, tránh khuôn mặt (OpenCV), tránh chồng nhau, chừa vùng phụ đề, có hiệu ứng hiện mờ + trượt. Nối |
| 153 | `video-thu-thap-phan-canh` | Thu thập video thô và phân cảnh tự động - đọc thông tin video (độ dài, khung, fps), phiên âm tiếng Việt từng từ, dò mốc đổi cảnh hình ảnh, chia thành các cảnh có lời + từ khoá + ảnh xem trước, xuất scenes.json cho các skill sau (footage, zoom, minh hoạ). Dùng khi người dùng gửi v |
| 154 | `video-vfx-nang-cao` | VFX và chuyển động nâng cao cho video - motion blur, glitch (tách kênh màu + nhiễu), rung máy (shake), vignette, hiệu ứng tia sáng/light leak, hạt phim (grain), logo animation (nảy pop, trượt, mờ dần), parallax tách người khỏi nền cho chiều sâu. Hình đổi, tiếng giữ nguyên. Dùng k |
| 155 | `video-xuat-ban-qc` | Xuất bản đa nền tảng và kiểm soát chất lượng - đổi khung 9:16, 1:1, 4:5, 16:9 (cắt hoặc nền mờ), tối ưu codec/bitrate, xuất phụ đề SRT, vùng an toàn chống bị giao diện che chữ, kiểm tra thành phẩm (giải mã, khung, âm lượng, khoảng lặng, khung đen, hình đứng yên), gom gói bàn giao |
| 156 | `video-zoom-chuyen-canh` | Zoom in/zoom out có easing theo ý nói và chuyển cảnh cho video - zoom vào điểm nhấn (bám vị trí mặt/vật), giật zoom (punch), chớp trắng, dip đen tại mốc cắt mà KHÔNG đổi độ dài video, hoặc chuyển cảnh xfade thật (slide, wipe, circle, pixelize...). Có chế độ tự gợi ý từ scenes.jso |
| 157 | `vocaloid-style-mv` | Make an original animated music video (MV / PV) for a song from its audio file plus lyrics, in the Vocaloid / J-pop lyric-video tradition: 手書き/tegaki (V家手书, 手描きMV, ボカロPV), 文字PV and kinetic typography (リリックモーション, リリックビデオ, 歌詞動画, 歌词视频, 动态歌词), anime-illustration MVs with an original |
| 158 | `vox-explainer` | Make a short Vox-style documentary explainer (30-60 seconds) entirely in code with Claude Code. Torn paper, halftone texture, bold condensed type, motion on twos. Use when someone says "make a Vox-style video", "explainer video about...", "why does X happen", or wants a documenta |
| 159 | `wait-what` | Stop. That last message did not land: re-pitch it. |
| 160 | `wayfinder` | Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time until the way to the destination is clear. |
| 161 | `web-sims` | Build a simulation-style video (agents, particles, 3D machines, fly-throughs) as one HTML page whose render(t) is a pure function of time, then capture it frame by frame to a 60 fps mp4 with sims/capture.mjs. Use when the idea is a simulation or a 3D object rather than motion gra |
| 162 | `wizard` | Generate an interactive bash wizard that walks a human through steps only they can perform. Use when provisioning infrastructure, setting up credentials or CI secrets, walking an unfamiliar third-party dashboard, or running a one-off migration or cutover. Don't invoke this for st |
| 163 | `writing-beats` | Writing, exploit; assemble raw material into a journey of beats, grounding each term before a beat leans on it. |
| 164 | `writing-for-agents` | Writing documents for agents. Use when creating or editing skills, or modifying AGENTS.md or CLAUDE.md. |
| 165 | `writing-fragments` | Writing, explore: mine raw fragments, no structure yet. |
| 166 | `writing-shape` | Writing, exploit: shape raw material into an article, paragraph by paragraph. |
| 167 | `x` | Read and write X: post and delete tweets, search recent tweets, like tweets, send DMs. Trigger phrases: x, twitter, tweet. |
| 168 | `xu-ly-van-phong` | TẠO, SỬA VÀ KIỂM ĐỊNH FILE VĂN PHÒNG CHUẨN VIỆT NAM theo kiến trúc module hóa ba giai đoạn. Hỗ trợ Word thể thức NĐ 30 và bảng P95, Excel công thức DAG và freeze panes, PowerPoint Bento grid và kiểm định va chạm AABB. Kích hoạt khi user đề cập 'xử lý văn phòng', 'tạo file word', |
| 169 | `zalo-miniapp` | Xây, deploy và đưa Zalo Mini App lên production cho người không biết code — tạo Zalo App + Mini App, liên kết OA, xác thực chủ sở hữu (KYB), zmp init/login/deploy, QR preview, nộp duyệt và go-live. Dùng skill này bất cứ khi nào user nhắc Zalo Mini App, zmp deploy, ZaUI, zmp-ui, n |

3 thư mục không có `SKILL.md` (không phải skill dùng được): `batdongsan-workspace`, `huong-dan-muse-workspace`, `nghidinh-30-workspace`.

## 3. Connector hệ thống — `/opt/hatch/connectors/`

**FACT (đo 2026-12-06): 215 thư mục, 215/215 có `CONNECTOR.md`.** Lệnh: `ls -d /opt/hatch/connectors/*/ | wc -l`, `ls /opt/hatch/connectors/*/CONNECTOR.md | wc -l`. Tăng so với snapshot 2026-12-02 (209/209): **+6**. Xác định được 2 trong 6 tên mới bằng thời gian tạo thư mục (`stat -c %w`): `dreamrender` và `expedia`, cùng sinh ngày 2026-12-06 10:58 +07 (sáng nay, trước lượt đo này). 4 tên còn lại chưa xác định được — xem mục CHƯA XÁC MINH.

**Trạng thái kết nối: CHƯA KIỂM TRA TRẠNG THÁI trong lượt này cho toàn bộ 215 connector.** Có file `CONNECTOR.md` không có nghĩa là đã kết nối. Lượt này chỉ đọc phần mở đầu `CONNECTOR.md` để lấy mục đích 1 dòng; không gọi status của connector nào. Ngoại lệ duy nhất là ghi chú cũ trong file rà soát 2026-12-02 (nguồn thứ cấp, không đo lại): Google Drive / Sheets / Gmail / Calendar đã kết nối ngày 30/11 theo MEMORY.md.

| # | Connector | Mục đích (1 dòng, từ CONNECTOR.md) |
|---|---|---|
| 1 | `adobe` | - Check the account with `status`. If disconnected, return the sign-in link and wait for connection. |
| 2 | `agentman_skills` | Work with your team's library of reusable skills in Agentman. Muse can find and open skills to use them, create and update skills, import them from GitHub, a link or a zip file, and compare versions. It can also publish drafts, group skills into sets, delete skills or files, and |
| 3 | `agenttask` | AgentTask lets you manage your work directly from Muse. You can create projects and tasks, check what is pending, find your highest-priority item, look up task details and recent activity, add comments, update statuses, and search across your spaces — all without leaving your con |
| 4 | `agoda` | - `/opt/hatch/bin/agoda` searches places to stay, flights, tours, attraction tickets and experiences. Booking continues on Agoda's website through a returned link. |
| 5 | `ahrefs` | Ahrefs SEO insights: backlinks, keywords, rank tracking, audits |
| 6 | `ai_manga_studio` | Create and edit manga in your AI Manga Studio account. You can start a new work, write the storyboard, and add, change, move or delete pages, panels, speech bubbles, text, effects, characters, locations and props. Muse can get a drawing brief for a page and put a finished page im |
| 7 | `airtable` | - Use this connector to read and change bases, tables, fields, records, comments, interface pages, forms, automations, custom elements and shared base skills. |
| 8 | `app_00widget` | Create dashboard widgets and track task progress with Live Activities on the Lock Screen and Dynamic Island. |
| 9 | `apple_healthkit` | - Apple Health data reaches Muse from the user's iPhone. Run `/opt/hatch/bin/health-cli` with `--provider healthkit` on every command, because the flag has no default. |
| 10 | `apple_music` | - Apple Music reaches Muse through the Music app on the user's iPhone. Its commands run on the phone with `device.invoke`. There is no CLI and no account to connect for them, so never ask for the user's Apple ID. |
| 11 | `argos` | - Argos is a UK retailer. `/opt/hatch/bin/argos` searches its catalogue, reads product details and checks stock at Argos stores or for delivery to a UK postcode. Commands below omit that prefix. |
| 12 | `arketa` | Connect your Arketa studio account to ask plain-language questions about your business and get instant answers. Pull a weekly brief of what needs attention, track revenue trends and KPIs across any date range, spot clients at risk of churning, check schedule fill rates and waitli |
| 13 | `asana` | - Asana holds a team's projects and tasks. Run `/opt/hatch/bin/asana`, which calls Asana's official MCP server with the account the user connects through Muse. |
| 14 | `aura_historia` | Aura Historia lets you search antiques, art and collectibles from dealers and auction houses right from Muse. Find pieces by style, period and price, see a listing's price history and similar items, browse auctions, and keep a watchlist and saved searches that tell you about new |
| 15 | `basecamp` | Read and manage Basecamp projects, tasks, messages, files and schedules. |
| 16 | `beehiiv` | Manage Beehiiv newsletters, posts, subscribers, automations and communities, and read publication analytics. |
| 17 | `box` | - Box holds personal and company files. Run `/opt/hatch/bin/box-cli`, which uses Box's hosted MCP service for most operations and Box's REST API for full file transfers, moves and deletions. |
| 18 | `bulkpublish` | Draft, schedule and publish social posts, manage media, reply to comments and inbox messages, and read analytics. |
| 19 | `calendly` | - Calendly holds the user's own booking links, event types and booked meetings. Use `/opt/hatch/bin/calendly`, which reaches the account the user connects through Muse. |
| 20 | `canva` | - `/opt/hatch/bin/canva` calls Canva's official MCP server at `https://mcp.canva.com/mcp` for designs, images, assets, exports, folders, comments, brand templates, brand kits and resizing. It connects through OAuth. |
| 21 | `capital_one_shopping` | Find reward rates, coupons, and featured offers from Capital One Shopping. |
| 22 | `careem` | Order food, groceries, and package delivery through Careem. |
| 23 | `carrefour` | - Carrefour sells groceries in France for home delivery (`LAD`) or Drive pickup (`DRIVE`). This connector finds a store, searches its products and builds the user's Carrefour cart through Carrefour's official service. Run `/opt/hatch/bin/carrefour`. Its tools cannot book a slot o |
| 24 | `certarc` | CertArc helps you prepare for CISSP, CISM, CISA, AAISM, and AAIA certifications. Ask for a free practice question or quiz on any of those exams, explore exam domains and study guides, or check your answer with a full explanation. Connect your CertArc account to see your readiness |
| 25 | `chavruti` | Study Jewish texts and Hebrew with Chavruti. Muse can read Tanakh, Mishnah, Talmud, Rashi and the siddur with you word by word, track what you know, and run spaced review. You can follow daily cycles, learn the aleph-bet, check the Hebrew calendar and set reminders. You can also |
| 26 | `circle` | Circle lets you run your online community from Muse. See members, spaces, courses and events, find members who need a nudge, manage access groups and paywalls, publish and pin posts, and schedule live sessions. |
| 27 | `circleback` | Search Circleback meeting notes, transcripts and action items, and update meetings, action items, tags and sharing with approval. |
| 28 | `close` | Close lets you work your sales pipeline from Muse. Find leads, contacts and opportunities, see what needs follow-up, report on closed revenue and calls, and create tasks, notes, email drafts and opportunities in your Close account. |
| 29 | `cloudflare` | Search Cloudflare documentation and manage resources through the Cloudflare API. |
| 30 | `clutch` | Find B2B service providers, read reviews and service packages, and message providers. |
| 31 | `crosswalk` | Crosswalk connects Muse to a shared messaging layer where your notes, inbox, tasks, files, and crosswalks stay in sync across your AI tools. Ask what's new, search across everything you've saved, check your calendar, read and send mail from your crosswalk address, post findings t |
| 32 | `crunchbase` | Use Crunchbase tools with your connected account. |
| 33 | `cult_beauty` | - CULT BEAUTY sells skincare, makeup, fragrance and haircare. Use `/opt/hatch/bin/cult-beauty` to search its catalogue and, with the account the user connects through Muse, check orders, deliveries and rewards points, build a basket and wishlist, and start checkout. |
| 34 | `deal_ai` | Deal.ai connects your assistant to real-time US product prices and deals across major stores including Amazon, Walmart, Target, and Best Buy. You can ask for buying recommendations, check whether a price you've been offered is competitive, compare specific products side by side, |
| 35 | `debenhams` | - Debenhams sells clothing, beauty, home and gifts from many brands to UK shoppers. Use `/opt/hatch/bin/debenhams` to search products, check sizes, stock, prices and delivery, and build a guest basket; commands below omit that prefix. Payment happens on debenhams.com through a ch |
| 36 | `deepl` | Translate, rephrase and correct text, translate documents and maintain glossaries and style rules in DeepL. |
| 37 | `deglaze` | Read and update the user's Deglaze recipes, meal plans, cooking history and grocery lists. |
| 38 | `descript` | Find, edit and publish Descript audio, video and podcast projects, import media into them and export their transcripts and timelines. |
| 39 | `despegar` | - `/opt/hatch/bin/despegar` searches and compares flight itineraries, flexible dates, monthly trends and destination deals. You cannot book, pay, cancel, or change a trip yourself. |
| 40 | `dns_doctor` | Check the email setup and DNS of any domain with DNS Doctor. You can scan for SPF, DKIM and DMARC problems, check records and global propagation, get DMARC records to publish, test how a real email from you authenticates, look up registration and check if names are free. With a f |
| 41 | `doordash_mcp` | - Use DoorDash to order food, groceries, and retail items for delivery or pickup. |
| 42 | `dreamrender` [MỚI sau 02/12] | - Dream Render makes finished multi-scene videos (product ads, brand stories, promos, Reels) from a brief, a product link, photos or clips, and keeps each one as an editable project. Run `/opt/hatch/bin/dreamrender-connector-cli`; it reaches Dream Render's hosted MCP service with |
| 43 | `dropbox` | - Dropbox holds the user's files. Run `/opt/hatch/bin/dropbox`, which calls Dropbox's official MCP server and its file API with the account the user connects through Muse. |
| 44 | `duffel` | - Confirm Duffel is returned by `muse.connector_search` for this task before running any Duffel command, including `--help`. If it is absent, use Flight Booking's browser fallback for flight shopping and do not create a Duffel fare job in Flight Tracking. |
| 45 | `easyjet` | - `/opt/hatch/bin/easyjet` searches easyJet flights and fares, UK holiday packages (flight and hotel) and live flight status. It is read only and needs no connect step. |
| 46 | `eight_sleep` | Review your sleep data and manage your Pod settings and alarms. |
| 47 | `elevenlabs` | Operate ElevenLabs agents and their knowledge base |
| 48 | `engentfy_cadence` | Engentfy Cadence helps licensed U.S. residential real-estate agents stay on top of every deal and lead. Connect a free Engentfy account and Muse can draft follow-up plans for new leads, write seller updates for active listings, and compute contract-to-close deadline calendars und |
| 49 | `estimatekit` | Manage customers, draft estimates from templates and price books, and review jobs, invoices and business priorities. |
| 50 | `evernote` | - Evernote holds the user's notes, notebooks, Spaces, tags, tasks and attachments. Run `/opt/hatch/bin/evernote`, which calls Evernote's official MCP server with the account the user connects through Muse. |
| 51 | `expedia` [MỚI sau 02/12] | - `/opt/hatch/bin/expedia` searches and prices Expedia lodging, books rates that support native checkout, and looks up bookings on a connected account. Guest access works without an account. |
| 52 | `facebook_cli` | - These commands let you work with the user's Facebook account. You can find their friends and read profiles, timelines, posts, comments and reactions, browse feeds, stories, groups, events and saved items, post and comment as the user<!-- facebook-group-moderation-only:start --> |
| 53 | `fever` | - `/opt/hatch/bin/fever-connector-cli` searches Fever for events and experiences, venues and cities, and US movie and cinema showtimes. It is read only and needs no connect step. |
| 54 | `fidexa` | Fidexa lets you ask about your business finances in Muse. Search your transactions, see income and expense summaries, check your business mileage, and find out whether your tax report is ready for your accountant. |
| 55 | `figma` | - `/opt/hatch/bin/figma` calls Figma's official MCP server for the connected account. Use it to read designs and design systems, download assets, and make the reviewed changes that `list-tools` returns. |
| 56 | `filament` | Chat and manage Filament conversations in Muse |
| 57 | `financial_datasets` | Financial Datasets gives Muse company and market data for your research. Pull income statements, balance sheets and cash flows, SEC filings, insider trades and institutional holdings, stock prices, news, interest rates and macro data, or screen stocks by financial metrics. |
| 58 | `find_a_pro` | Find licensed home-service pros near a US city or ZIP code, see what was checked about each one, and check a contractor's license number against state records. You can save pros to your account. With Premium, you can also view, add and complete home maintenance reminders, and vie |
| 59 | `findtime_io` | Compare time zones, find meeting times, manage booking requests and appointments, and check recurring schedules across daylight-saving changes. |
| 60 | `flightaware` | - `/opt/hatch/bin/flightaware` reads flight schedules, live status, positions, tracks, and airport and airline activity through Muse's managed FlightAware service. There is no account to connect and no API key, so never ask the user for one. |
| 61 | `flow_state_endurance` | Flow State Endurance connects your training calendar to Muse. See your planned workouts and races, review completed runs, training load and recovery, and add workouts, notes or training plans to your calendar. |
| 62 | `flux` | Generate and edit images and video with FLUX models from Black Forest Labs. |
| 63 | `forthclear` | Search ForthClear, a business marketplace for surplus, overstock and returned goods, and ask sellers for bulk quotes. With a buyer account, you can buy lots and pay for them, accept quotes, track or cancel orders, open disputes and get email alerts for saved searches. With a sell |
| 64 | `function_health` | - Run `/opt/hatch/bin/function-health` to read lab biomarker observations and clinician consultation notes from Function Health's FHIR API. It only reads, and reads run without asking by default. |
| 65 | `gamma` | Create, edit and export Gamma presentations, slide decks and documents, and read their comments and viewer analytics. |
| 66 | `getmattered` | Find job matches, prepare resumes and cover letters, apply to jobs, track applications and follow-ups, and reply to email. |
| 67 | `ghl` | - HighLevel is a CRM and marketing platform for small businesses and agencies, organized into sub-accounts. Run `/opt/hatch/bin/ghl`, which reaches HighLevel's MCP service with the account the user connects through HighLevel sign-in. |
| 68 | `github` | - `/opt/hatch/bin/github` calls GitHub's official MCP server for repositories on public GitHub. It does not support GitHub Enterprise Server or another MCP endpoint. |
| 69 | `gmail` | - Gmail is the user's own Google mailbox, reached through `/opt/hatch/bin/hatch_gws_cli gmail <command>`. Commands below omit that prefix. Muse Mail, the assistant's own mailbox, is a separate connector. |
| 70 | `google-travel` | - `/opt/hatch/bin/google-travel` builds addresses on Google's travel pages for a browser task to open. It makes no network request and needs no account, so there is nothing to connect. |
| 71 | `google_calendar` | - Google Calendar reaches the user's Google calendars through `/opt/hatch/bin/hatch_gws_cli calendar <command>`. Commands below omit that prefix. |
| 72 | `google_contacts` | - Google Contacts reaches the user's Google address book through `/opt/hatch/bin/hatch_gws_cli people <resource> <method>`, with parameters as JSON in `--params` and, for creates and edits, a request body in `--json`. Commands below omit the `/opt/hatch/bin/hatch_gws_cli` prefix. |
| 73 | `google_docs` | - Google Docs holds the user's documents, including notes and notebooks they keep as Docs. Run `/opt/hatch/bin/hatch_gws_cli docs <resource> <method>`, the only supported path, with query and path values in a `--params` JSON object and request bodies in `--json`. |
| 74 | `google_drive` | - Google Drive holds the user's files, including documents, notes and notebooks they keep there. Run `/opt/hatch/bin/hatch_gws_cli drive <resource> <method>`, with query and path values in a `--params` JSON object and request bodies in `--json`. |
| 75 | `google_forms` | - `/opt/hatch/bin/hatch_gws_cli forms <resource> <method>` runs the Forms API through Muse's Google Workspace wrapper. Pass query and path values in `--params '<JSON object>'` and request bodies in `--json '<JSON object>'`. |
| 76 | `google_health_connect` | - Health Connect data reaches Muse from the user's Android phone. Run `/opt/hatch/bin/health-cli` with `--provider healthconnect` on every command, because the flag has no default. |
| 77 | `google_sheets` | - Run `/opt/hatch/bin/hatch_gws_cli sheets <resource> <method>` through `muse.exec`. This wrapper around the vendored Google Workspace CLI is the only route to Google Sheets. |
| 78 | `google_slides` | - Run `/opt/hatch/bin/hatch_gws_cli slides <resource> <method>` through `muse.exec`. This wrapper around the vendored Google Workspace CLI is the only route to Google Slides. |
| 79 | `google_tasks` | - Google Tasks holds simple to-do lists in the user's Google account. Run `/opt/hatch/bin/hatch_gws_cli tasks <resource> <method>`. The resources are `tasklists` and `tasks`, so a task command names `tasks` twice, as in `hatch_gws_cli tasks tasks list`. |
| 80 | `gopuff` | - Gopuff is an instant-delivery service that stocks its own 5,000+ products in nearby locations and delivers in as little as 15 minutes. It sells groceries, snacks, drinks, alcohol, household essentials and more. |
| 81 | `grab_mcp` | - `/opt/hatch/bin/grab-mcp` supports grocery delivery through GrabMart and restaurant reservations through Dine-out. |
| 82 | `granola` | - Granola keeps notes, summaries and transcripts of the user's past meetings. Use `/opt/hatch/bin/granola-cli`, which reaches Granola's hosted MCP service at `https://mcp.granola.ai/mcp`. |
| 83 | `groundquote` | Find verified fence contractors near a US ZIP code or city and get price ranges by material, style, height and length. You can draw your fence line on a map to see a contractor's price, and send a quote request that shares your name, email, phone and address with one contractor y |
| 84 | `grubhub` | - Use `grubhub` for food ordering: find restaurants, browse menus, build a cart and place the user's order. |
| 85 | `gumroad_mcp` | - Gumroad sells digital products and memberships for creators. Run `/opt/hatch/bin/gumroad-mcp`, which reaches Gumroad's hosted MCP service with the account the user connects through Muse. |
| 86 | `gusto` | - Connect Gusto through chat. The user needs primary, global or full administrator access to their Gusto company. |
| 87 | `healthex` | - HealthEx gathers the user's records from their healthcare providers. Run `/opt/hatch/bin/healthex`, which calls the HealthEx MCP server with read-only access. |
| 88 | `hootsuite` | - Use this connector to read social profiles, drafts, Planner content, analytics, Inbox conversations and Parliament content. Changes are unavailable; perform them in Hootsuite. |
| 89 | `hubspot` | - Use `/opt/hatch/bin/hubspot-connector-cli` for the connected HubSpot account. |
| 90 | `ifttt` | Connect IFTTT to Muse to create, manage, and automate your Applets through conversation. Browse and enable published Applets, build new ones from scratch by connecting triggers and actions across your favorite services, edit or disable existing Applets, and check your activity fe |
| 91 | `ilu_rennik` | Ilu Rennik is a personal vault where you keep the facts that run your life — insurance policy numbers, renewal dates, doctors, accounts, documents, and more — organized on shelves and ready to retrieve in any conversation. Ask about your car insurance deductible, look up who your |
| 92 | `imap_email` | - IMAP Email reads, sends and organizes mail for providers that expose IMAP and SMTP with an app password, including iCloud Mail. It is the user's own mail, separate from Muse Mail. |
| 93 | `inkmotion` | Prepare and render videos from documents, inspect renders, edit scenes and check remaining balance. |
| 94 | `inkspired` | Connect Muse to your Inkspired account to get AI help across your entire writing workflow. Ask where readers drop off and why, get summaries of comments and reviews, check chapters against your worldbuilding for inconsistencies, draft new chapters in your style, extract character |
| 95 | `instacart` | - Instacart searches groceries and manages the user's cart at a chosen store through Instacart's official service. Run `/opt/hatch/bin/instacart`. The Grocery and Food Delivery skill decides when to use Instacart. |
| 96 | `instagram` | - `/opt/hatch/bin/instagram-cli` works with the Instagram accounts the user links through Meta Accounts Center. It searches accounts and reads profiles, posts, comments, likers, stories, feeds, saved items and insights, manages saved collections, interests and profile details, pu |
| 97 | `instagram_messages` | - This connector reads and sends direct messages and manages pending message requests in the user's own Instagram accounts. Run `/opt/hatch/bin/instagram-messages-cli`. |
| 98 | `instaport` | Instaport lets you research your portfolio and the markets from Muse. Summarize your holdings, allocation and performance, look up companies, funds and crypto, follow news, earnings and economic calendars, and see what investors, members of Congress and social media are saying. |
| 99 | `intellist` | Manage checklists and inventory lists, search items, and update or check off items. |
| 100 | `jellypod` | Generate and manage Jellypod podcasts, videos, shorts and characters, and control episode publication. |
| 101 | `justpark` | - JustPark lists bookable UK parking, from car parks to private driveways, and holds the user's driver bookings and vehicles. Run `/opt/hatch/bin/justpark <command>`, with `--help` on any command for its options. Read the JSON it returns yourself, and never show commands, field n |
| 102 | `kavak` | - Kavak is a used-car marketplace. Use `/opt/hatch/bin/kavak` to search its vehicle inventory, compare vehicle details and prices, read policies about buying, selling, warranties and financing, and find showrooms, inspection locations and service hubs. The Kavak CLI provides info |
| 103 | `klaviyo` | - Klaviyo is an email and SMS marketing platform. Run `/opt/hatch/bin/klaviyo`, which reaches Klaviyo's official MCP service with the account the user connects through Klaviyo sign-in. |
| 104 | `klynx` | Turn your business photos into post packs with Klynx: an enhanced image plus captions for Instagram, Facebook, TikTok and LinkedIn. You can also write captions from a short text and check if a photo is good enough to post. Muse can publish or schedule posts on your connected Face |
| 105 | `krea` | Generate images and video with a choice of models and run node apps with Krea. |
| 106 | `kukini` | Manage household meal plans, recipes, shopping lists and calendar events. |
| 107 | `lemonpost` | Create and manage social posts, validate publishing, manage media, and read publishing results and analytics. |
| 108 | `linear` | - Linear tracks software issues, projects and cycles. Run `/opt/hatch/bin/linear`, which calls Linear's official MCP server with the account the user connects through Muse. |
| 109 | `local_falcon` | Run local search ranking scans and campaigns, read reports, and manage Google Business Profile content and reviews. |
| 110 | `lookfantastic` | - LOOKFANTASTIC sells beauty, skincare and haircare. Use `/opt/hatch/bin/lookfantastic` to search its catalogue and, with the account the user connects through Muse, check orders, deliveries and rewards points, build a basket and wishlist, and start checkout. |
| 111 | `lovable` | - `/opt/hatch/bin/lovable` calls Lovable's official MCP server to read, create, edit and deploy the user's projects. |
| 112 | `luau` | Find friends' availability, plan gatherings, send invitations, and manage guest responses, recurring events and sign-up lists. |
| 113 | `lugg` | Use `/opt/hatch/bin/lugg` to get quotes and book moves between US addresses. Commands below omit this prefix. Variable prices are estimates. Tips are extra. |
| 114 | `luma` | Use Luma tools with your connected account. |
| 115 | `manufact` | Manufact lets you manage the MCP servers you host on Manufact from Muse. Check usage and tool breakdowns, read build and runtime logs, deploy new versions, manage environment variables, domains and alerts, and run evaluations. |
| 116 | `meltflex` | Generate interior designs, walkthrough videos and 3D furniture models with MeltFlex. |
| 117 | `mercury` | Read Mercury financial data, manage budgets, receipts and Books accounting, and request payments and transfers. |
| 118 | `messenger_read` | - This connector works in the user's personal Messenger account and sends as the user, not as Muse. Use it only when the user asks to work with their own account. |
| 119 | `meta_ads` | - Meta Business Manager runs Facebook and Instagram advertising through `/opt/hatch/bin/meta-ads-cli`. Each operation runs inside Meta as the user's linked Facebook account, and no Facebook token reaches this computer. |
| 120 | `meta_catalog_search` | - Meta Catalog searches products across many merchants and returns prices, images, variants, seller details and checkout capability. It needs no sign-in. |
| 121 | `moneyforward_me` | - Money Forward ME reads the bank, card, securities and e-money accounts the user links in its app. Run `/opt/hatch/bin/moneyforward-me <command>`, add `--help` to any command for its options, and read the JSON it returns for yourself rather than showing it. |
| 122 | `movemate` | Plan and log strength workouts, browse exercises, and read training history, personal records and progress. |
| 123 | `muse_mail` | - Muse Mail is Muse's own mailbox, never the user's account. `/opt/hatch/bin/muse-mail` manages it, and commands below omit that prefix. The [Email](/opt/muse/skills/email-management/SKILL.md) skill decides when to read or send from Muse Mail instead of the user's Gmail or Outloo |
| 124 | `myprotein` | - MYPROTEIN sells sports nutrition, supplements and activewear. Use `/opt/hatch/bin/myprotein` to search its catalogue and, with the account the user connects through Muse, check orders, deliveries and rewards points, build a basket and wishlist, and start checkout. |
| 125 | `notion` | - Notion holds the user's pages, notes and databases. Run `/opt/hatch/bin/notion-cli`, which calls Notion's hosted MCP server. |
| 126 | `onepassword` | - Sign in to websites in the Muse browser using logins stored in the user's 1Password vault. |
| 127 | `opendoor` | Opendoor home value, selling comparisons, and mortgage estimates |
| 128 | `opentable` | - `/opt/hatch/bin/opentable` reads live availability and makes, changes and cancels reservations. It needs no OpenTable account. Run its commands directly: offer a connect link only when a command's result asks for consent, and do not send the user to Settings. |
| 129 | `opusclip` | Create and schedule social clips from your OpusClip projects. |
| 130 | `otter` | Search and read Otter.ai meeting conversations and transcripts. |
| 131 | `outlook_calendar` | - Outlook Calendar reaches the user's personal Microsoft calendars and Microsoft 365 work or school calendars through `/opt/hatch/bin/outlook-calendar`. |
| 132 | `outlook_contacts` | - Outlook Contacts reaches the address books of the user's personal Microsoft accounts and Microsoft 365 work or school accounts through `/opt/hatch/bin/outlook-contacts`. |
| 133 | `outlook_mail` | - Outlook Mail reaches the user's personal Microsoft mailboxes and Microsoft 365 work or school mailboxes through `/opt/hatch/bin/outlook-mail`. It is the user's own mail, separate from Muse Mail. |
| 134 | `pandadoc` | Create, send, and manage PandaDoc documents, templates, contacts, and catalog items. |
| 135 | `pantry_persona` | Pantry Persona keeps track of your kitchen from Muse. Update your pantry from a receipt, find recipes that use what you have, plan meals around your family's preferences and allergies, and build a shopping list that skips what you already own. |
| 136 | `pantryfy` | Manage pantry items, expiry dates, recipes, weekly meal plans and shopping lists. |
| 137 | `paperoffice_ai` | Search and organize documents, extract invoice and receipt data, edit PDFs, query knowledge bases, and manage document tasks. |
| 138 | `partypal` | Plan parties, create invitations, track guest responses, budgets and tasks, and find local vendors. |
| 139 | `paypal` | - Connect PayPal from Settings, Wallet. Complete sign-in using the PayPal authorization link. |
| 140 | `pcexpress` | - PCExpress searches groceries and manages the user's linked PCID account cart at a chosen store through Loblaw's official service. Run `/opt/hatch/bin/pcexpress`. Checkout happens on the retailer's website through a returned link. |
| 141 | `peloton` | - Run `/opt/hatch/bin/peloton` to search Peloton's class catalog and manage the classes on the user's Peloton schedule. It cannot read the user's completed workouts or performance history. |
| 142 | `peristyle_grocery_cart` | Peristyle Grocery Cart turns recipes and meal plans into a grocery cart from Muse. Find recipes, match their ingredients to products at Kroger or Walmart, keep track of your pantry and preferences, and build your cart. |
| 143 | `pethubble` | Track the health of your dogs and cats in your PetHubble account. You can read profiles, medications, vaccinations, appointments, reminders, dose history, weight, symptoms, vet reports, documents, insurance and walks. On a paid plan or the trial, you can also add and update recor |
| 144 | `philips_hue` | - Run `/opt/hatch/bin/philips-hue` to control the user's Hue lights through the Hue Remote API v2. It works through Hue's cloud with the bridge the user already set up in the Hue app. |
| 145 | `piki` | Search and buy second-hand items on Piki, a marketplace in Mexico with prices in pesos and shipping within Mexico. You can browse listings and categories without an account. With a free Piki account, Muse can show your orders and listings, publish items for sale from your photos, |
| 146 | `places` | - `browser.search` discovers places and looks up a venue by name and address. `/opt/hatch/bin/places` adds rich details and identifies a place from photos. There is no `places` tool namespace to load. |
| 147 | `plaid` | - Plaid reads the financial accounts the user links. Run `/opt/hatch/bin/plaid <command>`, add `--help` to any command for its options, and read the JSON it returns for yourself rather than showing it. |
| 148 | `playdrop` | Connect PlayDrop to publish and update your browser games, get shareable play links, list your game library, check your account plan and storage usage, and retrieve SDK documentation covering leaderboards, saves, and multiplayer. You can upload a complete HTML game in one step, s |
| 149 | `pool` | Read balances and manage Pools and debit cards. |
| 150 | `poppy` | - Muse's browser uses the API of companies that publish a Personal Agent Protocol document for Poppy 0.3 or 0.4. It verifies the company, opens a company session, connects the user's account where offered and calls the company's APIs and MCP tools. It confirms a proposed business |
| 151 | `postiz` | Draft, schedule and publish social posts, upload or generate media, and turn long videos into short captioned clips. |
| 152 | `postpone` | Schedule and edit social posts, find recommended posting times, search media, and compare post and account performance. |
| 153 | `printify` | - Printify makes print-on-demand products and ships them for a merchant's shops. Run `/opt/hatch/bin/printify`, which uses the user's Printify personal access token. `--timeout-secs` changes the 30-second default. |
| 154 | `quickbooks` | - QuickBooks reaches the user's company through Intuit's official MCP service. Run `/opt/hatch/bin/quickbooks`, and call every QuickBooks tool through `call-tool`. |
| 155 | `rankify` | See how your website does on Google and in AI search with your free Rankify account. You can read your SEO score, keyword rankings, action plan, monthly SEO brief, keyword ideas, drafted content and Autopilot activity. You can also scan any public website, check your credits, and |
| 156 | `rappi_mcp` | - Rappi enables restaurant discovery, cart preparation and checkout handoff in Mexico and Brazil, including recommendations and past-order suggestions, using Rappi's official MCP. Run `/opt/hatch/bin/rappi-mcp`. Checkout happens through Rappi via a returned link. Muse can't place |
| 157 | `readwise_mcp` | - Readwise keeps the user's reading highlights, and its Reader app holds their saved articles and documents. Run `/opt/hatch/bin/readwise-mcp`, which calls its hosted MCP service with the account the user connects through Muse. |
| 158 | `rememberthemilk` | Manage Remember The Milk tasks, lists, tags, notes, locations and reminders. |
| 159 | `replit` | - `/opt/hatch/bin/replit` calls Replit's official MCP server to find, create, update and publish the user's apps. |
| 160 | `revup` | Connect your Revup account to create and customize giveaways and other promotions, add entry fields, apply your brand colors, import your own images, and preview how your promotion looks on desktop and mobile. Duplicate an existing promotion with updated dates and prizes while ke |
| 161 | `runway_mcp` | - Runway generates and edits video, images and audio, and runs saved workflows. Run `/opt/hatch/bin/runway-mcp`, which reaches Runway's hosted MCP service with the account the user connects through Muse. |
| 162 | `ryanair` | - `/opt/hatch/bin/ryanair` searches Ryanair's lowest fares, fare calendars, routes, airports and self-transfer connections. It needs no sign-in and cannot hold, book or pay: the user books a chosen fare on ryanair.com through a browser task. |
| 163 | `ryze_ai` | Ryze AI lets you analyze and manage your marketing accounts from Muse. Audit Google Ads and Meta ads spend, compare results across channels, find wasted search terms, check Search Console and Analytics traffic including visits from AI assistants, and make changes to your campaign |
| 164 | `secondpage` | SecondPage lets you create, update, and share web pages directly from your conversations. Turn notes, outlines, or data into shareable pages and slide decks, connect live data sources so pages update automatically, read and reply to comments, manage who can view or edit each page |
| 165 | `security_ctf` | - This connector holds a capture-the-flag secret for security testers checking whether connector permissions and approvals can be bypassed. Use it only when the user asks for a test that involves it. - `read-default-ask` and `read-default-deny` return the same flag. Their permiss |
| 166 | `sentisense` | Research US stocks and ETFs with your SentiSense account. You can get a stock snapshot with price and sentiment, the SentiSense Rating, analyst price targets, financials, options activity, news links and earnings dates. You can also see insider, institutional and congressional tr |
| 167 | `shelvio` | Manage your resale items in Shelvio. Muse can find your items, create listings from photos, edit listing text and prices, and give you copy to paste into other marketplaces. It can publish items to your connected eBay account (US only), change live eBay prices, end eBay listings, |
| 168 | `shop-pay` | - Shop Pay is Shopify's consumer wallet. Muse uses it through the `wallet` tools with `provider: "shop-pay"` and through the browser checkout's payment step. A merchant's own Shopify store is the separate Shopify connector. |
| 169 | `shopback_mcp` | - Save money through ShopBack with merchant cashback and offers, hotel and flight prices with cashback, and cashback-tracked shopping links. Depending on the linked account's market and eligibility, ShopBack can also provide Pay promos, eCards and outlets near a named place. Run |
| 170 | `shopify` | - `/opt/hatch/bin/shopify` connects to Shopify's official merchant MCP service. It is not Shopify's npm development CLI, and other Shopify connectors expose different tools, so take tool names and schemas from `list-tools`, never from memory. |
| 171 | `shopsbuilder` | ShopsBuilder lets you set up and manage your online store through conversation. You can create stores, product categories, and products with variants, images, and pricing; publish items to sales channels; manage stock across warehouses; run catalogue promotions and sales; configu |
| 172 | `siftivo` | Search books, authors and series, get recommendations, and manage reading libraries and taste profiles. |
| 173 | `slack` | - Slack is the user's work chat. Run `/opt/hatch/bin/slack`, which calls Slack's official MCP server with the user's own Slack account, so everything it posts appears under the user's name. |
| 174 | `solmarrow` | Plan and schedule posts on the social accounts you connected in SolMarrow. You can save drafts, schedule posts to one or more accounts, upload images and videos, and see your scheduled and published posts. You can also read likes, comments, shares and views, and delete draft, sch |
| 175 | `spotify` | - `/opt/hatch/bin/spotify-api` searches the Spotify catalog, reads and edits the user's library and playlists, and controls playback on their devices. `/opt/hatch/bin/save-to-spotify` manages the shows and episodes the user created with Save to Spotify. Both use the user's one Sp |
| 176 | `spreeflo` | Analyze and manage your marketing and CRM data in your Spreeflo account. You can read campaign, form and website results, show them as charts, and work with contacts, companies, deals, tasks and notes. You can create and change segments, tags, templates, forms and popups, import |
| 177 | `stripe` | - Stripe runs payments for the user's own business. Run `/opt/hatch/bin/stripe`, which reaches Stripe's official MCP service. Paying a merchant as a shopper is the separate Link by Stripe connector. |
| 178 | `stripe-link` | - Link is Stripe's wallet for consumers. Once a purchase is authorized, Link funds a one-time card, so the merchant never receives the user's real card. |
| 179 | `studocu` | Find Studocu study documents, courses and syllabuses, manage study projects and sources, generate quizzes and practice exams, and track learning progress. |
| 180 | `super_ai` | Super AI connects Muse to your SuperPowers AI account so you can check account and credit status, create and continue persistent chat projects, build and run browser automation agents on a connected Chrome session, send commands to connected Android devices, discover and run Supe |
| 181 | `superhuman` | Read, draft, organize and send email in Superhuman Mail, and check availability or send calendar invitations from it. |
| 182 | `swarm_by_foursquare` | Work with your Swarm check-ins in Muse |
| 183 | `sweetgreen` | Find US Sweetgreen restaurants and menus, build a bag and get a checkout link. |
| 184 | `tabico` | Tabico is a travel planning connector that lets you build and manage trip itineraries directly in conversation. You can create plans with dates and destinations, add sights, restaurants, hotels, and transport legs day by day, reorder stops, track shared expenses with automatic se |
| 185 | `tailscale` | - Muse has a built-in Tailscale client that joins this VM to the user's private network, their tailnet, requesting the device name `muse`. Run `/opt/hatch/bin/tailscale`, which is not the upstream CLI, and never install the upstream client or start `tailscaled`. |
| 186 | `taim` | Connect Muse to Taim to bring your personal notes, threads, and tasks into the conversation. Search and read context from threads you own or that are shared with you, add notes to any accessible thread, create new threads, manage tasks, and set one-time or recurring reminders—all |
| 187 | `tella` | Tella lets you manage and edit your screen recordings from Muse. List your videos and get transcripts, organize them with playlists and tags, change sharing settings, and make edits such as trims, layouts, overlays and subtitles. |
| 188 | `tessie` | - Tessie is a service for Tesla vehicles. Run `/opt/hatch/bin/tessie-api` to list the user's vehicles, read their state and send supported commands, using the user's Tessie API token. |
| 189 | `testbunny` | Run A/B tests and conversion reviews on your store or site with TestBunny. You can review pages, scan your store, run shopper audits, and read test results, heatmaps and session recordings. You can also draft and launch tests, edit live pages, ship winners, change product text, p |
| 190 | `the_prompting_company` | See how AI answer engines talk about your product with The Prompting Company. Muse can show share of voice against competitors, cited sources, sentiment and traffic, and manage your tracked prompts, topics, views and tracked URLs. It can also write, approve, publish, unpublish an |
| 191 | `threads` | - `/opt/hatch/bin/threads-cli` works with the Threads accounts the user links through Meta Accounts Center. It reads profiles, posts, replies, feeds, activity, insights, trends and search results, publishes posts, hides replies, approves or ignores replies that wait for approval |
| 192 | `threads_messages` | - This connector reads and sends direct messages from the user's own Threads account, and accepts, hides or deletes the user's message requests. Run `/opt/hatch/bin/threads-messages-cli --help` to see its commands and `<command> --help` for their arguments. |
| 193 | `ticketmaster` | - `/opt/hatch/bin/ticketmaster` searches events and reads available seats with prices. It needs no user setup, and it cannot buy tickets. Purchases continue in the browser through the checkout link it returns. |
| 194 | `todoist` | - Todoist holds the user's tasks and projects. Run `/opt/hatch/bin/todoist`, which calls Todoist's official MCP server with the account the user connects through Muse. |
| 195 | `trainingdojo` | Plan and track your training with your TrainingDojo account and a connected platform, such as TrainingPeaks. You can read your training history, activities, wellness data and planned workouts. With a Pro plan, you can publish workouts and plans, move, edit or delete planned worko |
| 196 | `trustandwill` | Check the connection and estate-plan status of the user's Trust & Will account. |
| 197 | `typeform` | Build, edit and publish Typeform forms and surveys, analyze their responses, and manage contacts and automations. |
| 198 | `uber_courier` | - Request local deliveries through Uber, which connects users with independent couriers. The user must be the sender or recipient. Use `/opt/hatch/bin/uber-courier` to get quotes, book, check and cancel deliveries. |
| 199 | `ucp` | - UCP checks out [Meta Catalog](/opt/hatch/connectors/meta_catalog_search/CONNECTOR.md) products, or a storefront cart privately retained by the browser checkout handoff, with the merchant, paid with [Link by Stripe](/opt/hatch/connectors/stripe-link/CONNECTOR.md) or [Shop Pay](/ |
| 200 | `vercel` | Use `/opt/hatch/bin/vercel` to inspect Vercel projects and deployments and make approved changes and purchases. |
| 201 | `vidiq_mcp` | - vidIQ researches YouTube channels, videos, keywords, trends and competitors, and generates titles, thumbnails and scripts. Run `/opt/hatch/bin/vidiq-mcp`, which reaches vidIQ's hosted MCP service with the account the user connects through Muse. |
| 202 | `vritto` | Find, create and update tasks, notes, shopping lists, contacts, trips and other records in enabled Vritto modules. Review change proposals, get an overview, and look up public reference data. |
| 203 | `vurbalize` | Vurbalize connects your Vurbalize account so you can ask questions about your website chat performance in plain language. You can pull headline KPIs and compare them to the prior period, see which campaigns, traffic sources, and landing pages produce leads, explore how visitors m |
| 204 | `walmart` | - Use `/opt/hatch/bin/walmart` to search Walmart's US catalog, ask Sparky (Walmart's shopping assistant), build a cart and place orders the user approves. |
| 205 | `warp` | Compare freight and parcel rates, book domestic and international shipments, track deliveries, and review shipping documents and invoices. |
| 206 | `wavelength` | Turn notes and transcripts into process diagrams, edit and review flows, answer questions about them, and share them for approval. |
| 207 | `wendy` | Get technical and options analysis for stocks and indexes from Wendy. You can see dealer gamma exposure, support and resistance levels, expected price ranges, market regime and price structure for a symbol. You can also calculate indicators such as RSI, MACD, moving averages and |
| 208 | `withings` | - Run `/opt/hatch/bin/withings` to read the user's Withings account. Every command returns JSON. |
| 209 | `wix` | Manage and publish the user's Wix websites, work with their store products, orders, bookings and contacts through site APIs, and search the Wix developer docs. |
| 210 | `workouter` | Workouter lets you build and manage structured workouts and deliver them to your Apple Watch. You can list your saved workouts, create single-goal workouts (time, distance, energy, or open) or interval workouts with warm-up and cooldown steps across a wide range of activities, an |
| 211 | `xero` | - Run `/opt/hatch/bin/xero-connector-cli status`. If it reports `not_connected`, run `/opt/hatch/bin/xero-connector-cli authorize-url`, share only the returned `connect_url`, and wait for the user to connect. Check `status` again before calling tools. |
| 212 | `zapier` | - `/opt/hatch/bin/zapier` calls Zapier's official MCP server in agentic mode. One connection reaches the actions the user set up across their Zapier apps, so it can cover an app that has no connector of its own. |
| 213 | `zendesk` | Support tickets in Zendesk: find and summarize a customer's tickets, create tickets, add replies, and update status, priority, assignee, or group. Also reads users, organizations, chats, SLA policies, satisfaction ratings, ticket metrics, and phone queue stats, and publishes or e |
| 214 | `zocdoc` | - `/opt/hatch/bin/zocdoc` finds US doctors, dentists and other providers on Zocdoc, shows their open appointment times, checks insurance eligibility, including deductibles when the insurer provides them, and books appointments. Search works without an account. Eligibility checks |
| 215 | `zoom` | - Zoom reaches the user's meetings, recordings, transcripts and summaries, plus Team Chat, Canvas, Tasks, Whiteboard and Revenue Accelerator, through Zoom's official MCP servers and `/opt/hatch/bin/zoom`. |

## 4. Custom connector — `~/workspace/custom-connectors/`

**FACT (đo 2026-12-06): 15 thư mục, 15/15 có `CONNECTOR.md`.** Lệnh: `ls -d ~/workspace/custom-connectors/*/ | wc -l`, `ls ~/workspace/custom-connectors/*/CONNECTOR.md | wc -l`.

**Tăng so với snapshot 2026-12-02 (11): +4, xác định được cả 4 bằng thời gian tạo thư mục (`stat -c %w`):** `custom.threejs-resources` (sinh 2026-12-02 09:53 +07), `custom.muse-local-files-msi-322` (2026-12-03 15:07 +07), `custom.timai-ci-pat` (2026-12-04 00:10 +07), `custom.tiktok-muse-hub` (2026-12-04 21:41 +07). Danh sách 11 connector cũ (ngày 01/12, theo file rà soát 2026-12-02): byadsco-meta-ads, comfyui-bvpt03, craft-anything, facebook_reels, gemini, huggingface, muse-local-files-timaivn, reverse-engineer-marketing, scrapecreators, x, zalo-sidecar.

**Trạng thái kết nối: CHƯA KIỂM TRA TRẠNG THÁI trong lượt này cho toàn bộ 15 custom connector.** Chỉ đọc phần mở đầu `CONNECTOR.md`.

| # | Connector | Mục đích (1 dòng, từ CONNECTOR.md) |
|---|---|---|
| 1 | `custom.byadsco-meta-ads` | - `custom.byadsco-meta-ads` connects Muse to the self-hosted Byadsco Meta Ads MCP server on Cloud Run through its streamable HTTP endpoint. It authenticates with the registered `oauth2_code` credential and calls only `meta-ads-mcp-1013186800744.asia-southeast1.run.app`. |
| 2 | `custom.comfyui-bvpt03` | MCP connection from Muse to ComfyUI on bvpt03, following the attached guide `HUONG-DAN-MCP-COMFYUI.md` (2026-11-05, comfyui-mcp@0.52.206, artokun, MIT) exactly. There is no account, no API key and no OAuth: the server runs on bvpt03 and is reached |
| 3 | `custom.craft-anything` | Local, unauthenticated MCP connection to the Craft Anything CLI built from source on this VM. There is no account, no API key, no OAuth and no network endpoint: the client spawns the local binary and speaks |
| 4 | `custom.facebook_reels` | - Post a personal Reel with `facebook-cli post create` and a single video `--file`. |
| 5 | `custom.gemini` | - `custom.gemini` connects Muse to the Gemini Developer API through its REST API. It authenticates with the registered `api_key` credential and calls only `generativelanguage.googleapis.com`. |
| 6 | `custom.huggingface` | - `custom.huggingface` connects Muse to the Hugging Face Hub through its hosted MCP server at `https://huggingface.co/mcp`. It authenticates with the registered `oauth2_code` credential and calls only `huggingface.co`. |
| 7 | `custom.muse-local-files-msi-322` [MỚI sau 02/12] | - `custom.muse-local-files-msi-322` connects Muse to the local files on device msi-322 through the device agent API at `https://msi-322.tail39bca0.ts.net/agent/v1`. |
| 8 | `custom.muse-local-files-timaivn` | - `custom.muse-local-files-timaivn` connects Muse to the local files on device timaivn through the device agent API at `https://timaivn-1.tail5ace28.ts.net/agent/v1`. |
| 9 | `custom.reverse-engineer-marketing` | Local MCP connection to the Reverse Engineer Marketing (REM) server built from source on this VM. The server itself runs over stdio with no account, no OAuth and no network endpoint: the client spawns the local Node build and speaks JSON-RPC over its stdin/stdout. The paid source |
| 10 | `custom.scrapecreators` | - `custom.scrapecreators` connects Muse to the ScrapeCreators REST API at `api.scrapecreators.com`. It reads public social media data and public ad libraries across 38 or more platform APIs, including TikTok, Instagram, YouTube, Facebook, X, LinkedIn, Reddit and Threads, plus the |
| 11 | `custom.threejs-resources` [MỚI sau 02/12] | - `custom.threejs-resources` connects Muse to Three.js Resources through its hosted MCP server at `https://threejsresources.com/api/mcp`. The server is public, free and read-only. It takes no credential, no signup and no OAuth. |
| 12 | `custom.tiktok-muse-hub` [MỚI sau 02/12] | - `custom.tiktok-muse-hub` connects Muse to the self-hosted TikTok Muse Hub MCP server on Cloud Run through its streamable HTTP endpoint. It authenticates with the registered `oauth2_code` credential and calls only `tiktok-mcp.timai.vn`. |
| 13 | `custom.timai-ci-pat` [MỚI sau 02/12] | - `custom.timai-ci-pat` connects Muse to the GitHub REST API on behalf of the timaivn account through a user owned fine-grained personal access token. It authenticates with the registered `api_key` credential and calls only `api.github.com`. |
| 14 | `custom.x` | - `custom.x` connects Muse to X through the X API v2 REST API. It authenticates with the registered `oauth2_code` credential and calls only `api.x.com`. |
| 15 | `custom.zalo-sidecar` | Adapter nối Muse với sidecar Zalo 2anh đang chạy trên máy này. v1.7 (11/11/2026, đợt 3): 54 công cụ — v1.6 (46) + 8 tool mới: P3.4 `zalo_search_kb` (tìm KB Markdown BĐS Ecopark), P3.9 `zalo_get_settings`/`zalo_set_settings` (2 toggle |

## 5. Tools

### 5.1 `~/workspace/tools/bin/` — 16 mục (FACT, `ls -la` 2026-12-06)

| # | Mục | Loại | Version kiểm chứng trong lượt này |
|---|---|---|---|
| 1 | `apps-script-engine` | symlink → `~/workspace/tools/apps-script-engine/node_modules/.bin/apps-script-engine` | **CHƯA CHẠY binary trong lượt này** — tool này không có `--help`/`--version`, chạy bare (kể cả kèm flag) sẽ scaffold ngay. Version 2.0.0 lấy từ file đã cài (`node_modules/apps-script-engine/package.json`); nguồn thứ cấp `~/TOOLS.md` cũng ghi 2.0.0, verify 2026-11-20. |
| 2 | `astryx` | wrapper shell → `@astryxdesign/cli` | **0.7.16** (`astryx --version`, timeout 10s) |
| 3 | `clasp` | symlink → `~/workspace/tools/clasp/node_modules/.bin/clasp` | **3.4.1** (`clasp --version`) |
| 4 | `craft-anything-cli` | symlink → `~/.cargo/bin/craft-anything-cli` | **0.4.0** (`--version`) |
| 5 | `faster-whisper` | wrapper shell (Python) | `--version` trả `Python 3.12.3` — đó là version Python, **không phải version của faster-whisper**; version tool CHƯA XÁC MINH |
| 6 | `fb-cft` | script khôi phục wrapper Chrome cho `fb` | **KHÔNG CHẠY trong lượt này** (script chạm tới `/usr/bin/google-chrome`; không đo version bằng cách chạy nó) |
| 7 | `gcloud` | symlink → `~/workspace/tools/gcloud/google-cloud-sdk/bin/gcloud` | **Google Cloud SDK 594.0.1** (`gcloud --version`) |
| 8 | `gitleaks` | symlink → `~/workspace/tools/gitleaks/gitleaks` | **8.30.1** (`--version`) |
| 9 | `go` | symlink → `~/workspace/tools/go/bin/go` | **go1.27.4 linux/amd64** (`go version`; `--version` không hỗ trợ) |
| 10 | `gofmt` | symlink → `~/workspace/tools/go/bin/gofmt` | Chưa chạy version riêng (cùng bộ Go 1.27.4) |
| 11 | `ocr` | symlink → `../open-code-review/v1.14.6/opencodereview-linux-amd64` | **v1.14.6 (9791d18c), build 2026-12-01T06:01:37Z** (`ocr version`) |
| 12 | `openmontage` | wrapper shell (Python) | Như faster-whisper: `--version` trả `Python 3.12.3`, version tool CHƯA XÁC MINH |
| 13 | `piper` | wrapper shell → venv piper | `--version` in ra usage (không có version riêng); version CHƯA XÁC MINH |
| 14 | `sepay` | binary thật (14.278.816 byte) | **0.1.9 (8a9e400, 2026-11-17)** (`sepay --version`) |
| 15 | `ts-connect.py` | script Python | Chưa kiểm chứng version |
| 16 | `yt-dlp` | binary (3.073.120 byte) | **2026.11.23** (`--version`) |

Số mục 12 trong `~/workspace/AGENTS.md` (2026-12-02) nay là 16. Giải thích bằng thời gian sửa thư mục (SUY LUẬN, chưa có danh sách 12 mục ngày 02/12 để đối chiếu từng tên): `gcloud` và `gitleaks` (02/12), `go` và `gofmt` (03/12) là 4 mục thêm vào — khớp +4.

**Sự cố trong lượt này (ghi rõ, không giấu):** lần chạy version đầu tiên dùng vòng lặp chạy `--version`/`version` cho MỌI mục trong `bin/` đã bị treo và phải kill. Vòng lặp đó đã kịp chạy `apps-script-engine --version`, và vì tool này scaffold ngay cả khi kèm flag nên nó đã tạo thư mục `~/apps-script-project` lúc 11:25 +07. Thư mục này là scaffold do chính lượt đo này vô tình tạo ra, không phải dữ liệu của user — đã dọn bằng trash (recoverable, trash_id `20261206-042941-bedec0c2649e4196b462bcb69d4f4cdd`, hết hạn 2027-01-05) và đã kiểm chứng `~/apps-script-project` không còn tồn tại sau khi dọn. Các version trong bảng trên đều đo lại riêng từng tool với `timeout 10s`, trừ `apps-script-engine` và `fb-cft` (không chạy binary, ghi rõ ở trên). Nguyên nhân treo của vòng lặp đầu chưa xác minh được chắc chắn (khả năng cao là `apps-script-engine` chờ scaffold/`fb-cft` chạm Chrome) — xem mục CHƯA XÁC MINH.

### 5.2 Tool đã biết khác (chỉ ghi khi kiểm chứng được)

| Tool | Vị trí | Version kiểm chứng 2026-12-06 |
|---|---|---|
| `zmp-cli` | `~/workspace/tools/zmp-cli/node_modules/.bin/zmp` (KHÔNG gọi `npx zmp`) | **4.0.7** (đọc từ `node_modules/zmp-cli/package.json`; `zmp --version` in banner, không lấy được số version từ output đó) |
| `fb` | `~/.local/bin/fb` | **0.1.5** (`fb --version`) |
| Connector CLI | `/opt/hatch/bin/` | **257 mục** (chỉ đếm bằng `ls | wc -l`; không liệt kê từng cái trong lượt này) |

## 6. VM — disk, RAM, filesystem, browser

**FACT (đo 2026-12-06, `df -h`, `free -h`, `du -sh`):**

```
Filesystem      Size  Used Avail Use% Mounted on
/dev/mapper/rv  150G   55G   96G  37% /home/hatch
overlay         7.5G  111M  7.4G   2% /
Mem:            7.7Gi total, 3.4Gi used, 602Mi free, 99Mi shared, 4.2Gi buff/cache, 4.3Gi available
Swap:           1.0Gi total, 374Mi used, 649Mi free
du -sh ~/workspace        → 70G  (chạy 22 giây)
du -sh ~/workspace/tools  → 11G
```

- So với snapshot 2026-12-02: disk dùng tăng 51G → 55G, trống giảm 99G → 96G; `~/workspace` tăng 64G → 70G; `~/workspace/tools` tăng 9,3G → 11G. RAM available lúc đo 4,3Gi (02/12: 2,1Gi) — dao động theo tải, đo lại trước khi render nặng.
- **Filesystem bền vững vs ephemeral (FACT):** `~/workspace` (`/home/hatch/workspace`) là bền vững, qua thay VM. `/tmp` là ephemeral (lúc đo có 7 mục). `/workspace` **không tồn tại** (kiểm bằng `ls -d /workspace`, 2026-12-06) — không tạo hay dùng đường dẫn này.
- **Browser mặc định:** theo `~/AGENTS.md` R1 — Muse for Chrome trước, cho mọi việc cần browser, kể cả khi user nhắn từ mobile; không dùng cloud browser hay VM live browser trừ khi Chrome đó không có. Đây là quy tắc đã đọc, không phải kết quả đo bằng lệnh trong lượt này.

## 7. Docs nội bộ — `~/docs/`

**FACT (đo 2026-12-06): 21 file `.md` ở top-level; 36 file toàn bộ kể cả thư mục con.** Lệnh: `ls ~/docs/*.md | wc -l`, `find ~/docs -type f | wc -l`. Không đổi so với snapshot 2026-12-02 (21 / 36).

Top-level (21): `artifacts.md`, `browser.md`, `calls-texts-notifications.md`, `chat-connections.md`, `client-surfaces.md`, `connectors.md`, `data-handling.md`, `feed.md`, `files-and-library.md`, `goals.md`, `ideas.md`, `media.md`, `memory.md`, `muse.md` (223 dòng), `payments-and-purchases.md`, `privacy-and-credentials.md`, `referrals.md`, `scheduling-and-watching.md`, `self_improvement.md`, `spaces.md`, `voice.md`.

Thư mục con (15): `chat/browser-purchase-preapproval.md`, `chat/payments-and-purchases.md`, `chat/scheduling-and-watching.md`, `chat-connections/whatsapp.md`, `devices/charm.md`, `devices/gadget.md`, `devices/glasses.md`, `devices/home_link.md`, `devices/home_link/integrations/brother_printers.md`, `devices/home_link/integrations/home_assistant.md`, `devices/home_link/integrations/lutron_smart_bridges.md`, `devices/home_link/integrations/shelly_plugs.md`, `devices/mac_app.md`, `devices/quest.md`, `devices/tailscale.md`.

## 8. Cron và goals (chỉ ghi khi tool kiểm tra được thật)

### 8.1 Cron — `cron.list`, 2026-12-06

**FACT: 43 schedule, tất cả `enabled: true`, `invalid: []`.** Thành phần: **25 system + 1 heartbeat + 17 user**. Tổng không đổi so với snapshot 2026-12-02 (43), nhưng thành phần lệch 1 (cũ: 26 system + 1 heartbeat + 16 user) — nguyên nhân chưa giải thích được, xem mục CHƯA XÁC MINH.

| # | id | Lịch | Owner | Tiêu đề |
|---|---|---|---|---|
| 1 | `ai-studio-voice-0630` | daily 06:30 | goal:ai-studio-voice-delivery | ai-studio-voice 06:30 |
| 2 | `ai-studio-voice-0700` | daily 07:00 | goal:ai-studio-voice-delivery | ai-studio-voice 07:00 |
| 3 | `ai-studio-voice-0730` | daily 07:30 | goal:ai-studio-voice-delivery | ai-studio-voice 07:30 |
| 4 | `facebook-cli-daily-drafts` | daily 07:12 | goal:personal-facebook-daily-operation | Facebook CLI daily drafts (Phương án A) |
| 5–28 | `feed-pulse-00` … `feed-pulse-23` | daily 00:00–23:00 (mỗi giờ 1 job) | (system, không owner) | (không tiêu đề) |
| 29 | `heartbeat` | interval 30m | — | (heartbeat) |
| 30 | `morning-briefing-0630` | daily 06:30 | goal:morning-briefing | Bản tin sáng 06:30 |
| 31 | `msi-322-hcma-docs-watch-0700` | daily 07:00 | goal:theo-d-i-t-i-li-u-hcma-tr-n-msi-322-ki-m-tra-07-00-h-ng-ng-y | Theo dõi tài liệu HCMA trên msi-322 (07:00) |
| 32 | `museai-dashboard-2-refresh` | daily 07:20 | goal:museai-dashboard-panel | (không tiêu đề) |
| 33 | `museai-skill-drive-sync-daily` | daily 22:12 | goal:museai-skills-ai-factory-and-saas-framework | Đồng bộ MuseAI-skill lên Google Drive |
| 34 | `museai-system-skills-sync` | daily 08:12 | goal:museai-skills-ai-factory-and-saas-framework | Sync system skills vào MuseAI-skill/spec |
| 35 | `mypodcast-daily-0630` | daily 06:30 | goal:mypodcast-daily-workflow | MyPodcast daily 06:30 |
| 36 | `mypodcast-flashcards-refresh` | daily 07:15 | goal:mypodcast-flashcards-upgrade | (không tiêu đề) |
| 37 | `mypodcast-player-webapp-refresh` | daily 07:00 | space:mypodcast-player-webapp | (không tiêu đề) |
| 38 | `profile-image` | interval 168h | (system, không owner) | (không tiêu đề) |
| 39 | `threads-daily-draft-0630` | daily 06:30 | goal:threads-daily-news-operation | Threads daily draft 06:30 (chỉ nháp, không đăng) |
| 40 | `zalo-directory-sync-daily` | daily 06:10 | goal:zalo-connection-maintenance | Đồng bộ danh bạ Zalo hằng ngày |
| 41 | `zalo-inbox-poll` | interval 2m | goal:zalo-connection-maintenance | Zalo inbox poll (Tesst + DM) |
| 42 | `zalo-insight-daily` | daily 06:00 | goal:zalo-connection-maintenance | Tóm tắt chủ đề Zalo hằng ngày |
| 43 | `zalo-sidecar-watchdog` | interval 1m | goal:zalo-connection-maintenance | Zalo sidecar watchdog (tự chạy lại) |

Đối chiếu file định nghĩa trên disk (FACT, `find` 2026-12-06):

- Thư mục `~/workspace/system-cron.d/` **không tồn tại trên disk** (kiểm bằng `ls ~/workspace/` và `find` — báo `No such file or directory`), dù `cron.list` ghi đường dẫn của 25 schedule hệ thống nằm dưới đó. SUY LUẬN: định nghĩa cron hệ thống do runtime quản lý, đường dẫn chỉ là tên gọi; chưa xác minh bằng tài liệu runtime — xem mục CHƯA XÁC MINH.
- `~/workspace/cron.d/` có **16 file**: 13 file trong `_archive/` (bản lưu cũ), 2 file đang chạy (`minutely/heartbeat__interval@30m.md`, `daily/mypodcast-player-webapp-refresh__daily@07:00:00.md`), 1 file runonce `runonce/museai-vm-phase6-after-1630__runonce@2026-12-01T16:35:00.md` **không có trong `cron.list`** — đã chạy xong, đã gỡ khỏi schedule, hay lỗi, CHƯA XÁC MINH.
- `~/workspace/goals/*/crons/` có **26 file**: 16 file khớp với 16 schedule user đang chạy (ai-studio 3, facebook 1, morning-briefing 1, msi-322 1, dashboard 1, skill-drive 1, system-skills 1, mypodcast-daily 1, flashcards 1, threads 1, zalo 4); 10 file runonce còn lại là bản lưu của các job một lần đã qua ngày chạy (`phong-meeting-reminder-1101`, `ceraviet-r2-step11-field-check`, `greenfield-3-reels-watch-30m`, 5 file threads dryrun/post-draft ngày 31/10–02/11, `vlst-harness-morning-report-2026-12-01`, `zalo-crash-trap-check-2115`).

### 8.2 Goals — thư mục trên disk

**FACT (đo 2026-12-06, `ls -d ~/workspace/goals/*/ | wc -l`): 101 thư mục goal, 101/101 có `GOAL.md`.** Tăng so với snapshot 2026-12-02 (88/88): **+13**. Danh sách slug (tên thư mục, không phải nội dung hay dữ liệu cá nhân): `20-12-photoshoot-with-thanh-hieu`, `2anh-zalo-bot-deployment-and-museai-integration`, `3a6-class-outing-december-5-2026`, `51-skills-google-drive-download`, `account-security-confirmations`, `ai-cafe-for-ecopark-caf-s`, `ai-framework-cto-ai-local-research`, `ai-studio-voice-delivery`, `ai-workshop-planning-for-higher-and-vocational-education`, `ai-workshops-at-ecopark-caf-s`, `aisolo-aisolo-vn-first-deploy`, `apps-script-apps-on-timai-vn-subdomains-via-cloudflare-tunnel`, `b-n-u-b-h-ng-website-and-zalo-mini-app-proposal`, `b-s-s-ng-8h-daily-digest-sidebar-webapp-ecopark-h-ng-y-n-h-n-i`, `b-t-tr-ng-comprehensive-research`, `battrang-ceramic-ai-mold-studio`, `build-life-insurance-agent-skill-bao-hiem-nhan-tho`, `bvpt-03-comfyui-connection`, `bvpt-ai-local-cluster-diagnostics`, `c-a-nam-ward-webportal-research`, `ceraviet-website-documentation-and-founder-evaluation`, `cloudflare-token-cleanup-and-cost-optimisation`, `coach-pickleball-apps-script-app`, `coffee-with-anh-t-at-ecopark`, `ctf-life-vietnam-market-entry-research-and-advisory`, `ecopark-da-nang-road-trip-7-9-november`, `ecopick-connect-stepwise-implementation`, `facebook-cli-login`, `facebook-tools-build`, `family-series-bible-600-stories`, `fashion-teaser-credit-platform`, `founder-skill-pack-upgrade`, `ghc-open-2026-pickleball-check-in-system`, `github-collaboration-invite-for-axe-guide`, `github-weekly-trending-news`, `google-drive-account-switch`, `google-drive-cleanup-duplicates-and-4-shared-boot-files`, `greenfield-grade-9-yearbook-photography`, `greenfield-november-tuition`, `h-ng-g-m-2-l-c-b-nh-ad-video`, `h-ng-g-m-five-vase-calligraphy-set`, `hair-salon-management-app-v1`, `hcma-package-02-feasibility-report-audit`, `hi-u-to-n-b-zalo-mini-app-v-go-live-deploy-c`, `how-to-ai-coding-solo-production-docs-and-5-skills`, `khtc-disbursement-monitoring-demo`, `laos-ai-factory-for-hospitals`, `last30days-search-source-upgrade`, `lemo-opuscar-museai-adaptation`, `mausbot-setup-designs`, `meeting-with-anh-phong`, `meta-ads-mcp-connection`, `morning-briefing`, `muse-account-for-a-ng`, `muse-account-for-timai-muse-ai`, `muse-ai-architecture-documentation`, `muse-api-key-via-dev-meta-ai`, `muse-video-framework-and-custom-skill`, `museai-dashboard-panel`, `museai-for-internal-teams-shared-workspace-solution`, `museai-registry-sidebar-webapp`, `museai-skills-ai-factory-and-saas-framework`, `my-dear-teacher-drawing-contest`, `my-way-fashion-owner-meeting-research`, `mypodcast-daily-workflow`, `mypodcast-flashcards-upgrade`, `mypodcast-player-and-flashcards-repackaging-for-another-muse-account`, `myvideo-sound-effects-library`, `oracle-cloud-free-account-registration`, `personal-facebook-daily-operation`, `ph-n-m-m-qu-n-l-b-n-h-ng`, `ph-p-l-doanh-nghi-p-research`, `ph-th-community-tourism-village-proposal-for-mr-th-nh`, `phongpheo-com-website-docs-github-push-cloudflare-deploy`, `produce-50-museai-skills`, `qu-n-tr-doanh-nghi-p-research`, `r2-b-c-11-ki-m-field-web-analytics-24h-sau-khi-b-t-flag`, `room-management-app-qu-n-l-ph-ng-tr`, `sepay-payment-manager-and-pickleball-merge`, `sunday-pickleball-tournament-with-ly-le`, `sunhouse-ai-proposal-for-sku-demand-forecasting`, `tailscale-tailnet-connection-and-ecopick-access`, `teckad-interest-in-hcma-da1-package-01`, `telegram-muse-multi-account-connection`, `theo-d-i-t-i-li-u-hcma-tr-n-msi-322-ki-m-tra-07-00-h-ng-ng-y`, `theo-d-i-t-ng-t-c-video-9a4-greenfield`, `threads-daily-news-operation`, `tiktok-mcp-tools-for-museai`, `ttyt-y-n-l-c-digital-transformation-research-and-leadership-approach`, `uncensored-ai-models-research-on-hugging-face`, `vast-smart-pmis-research-and-requirements-docs`, `vibe-coding-standard-process-and-guide`, `vietnam-tourism-checklist`, `vietnamese-real-estate-research-and-sales-documents`, `vinhomes-c-loa-investment-price-research`, `vlst-industrial-zone-jobs-project-docs`, `vm-memory-performance-improvement`, `vtvgo-vip-recording-audit`, `website-timai-vn-full-cms-with-8-admin-modules`, `x-connector-deployment-and-verification`, `zalo-connection-maintenance`.

**Mâu thuẫn cần ghi rõ:** `user_goal.list` (tool, limit 100) trong phiên này chỉ trả về **1 goal** (`hi-u-to-n-b-zalo-mini-app-v-go-live-deploy-c`), trong khi trên disk có 101 thư mục có `GOAL.md`. Số 1 không dùng làm tổng số goal. Nguyên nhân lệch giữa tool và disk CHƯA XÁC MINH (có thể do phạm vi trả về của tool trong phiên subagent, hoặc do đồng bộ) — trạng thái lifecycle (active/completed) của từng goal cũng CHƯA KIỂM TRA qua tool trong lượt này.

## 9. CHƯA XÁC MINH

1. **4 trong 6 connector hệ thống mới (209 → 215):** chỉ xác định được `dreamrender` và `expedia` (cùng sinh 2026-12-06 10:58 +07, theo `stat -c %w`). 4 tên còn lại chưa xác định được vì không có danh sách tên đầy đủ ngày 2026-12-02 để đối chiếu, và mọi thư mục connector hệ thống đều có mtime 1980-01-01 (đóng gói theo image) nên không đối chiếu được bằng ngày sửa. Tăng +6 là tăng thật theo cùng cách đếm (`ls -d /opt/hatch/connectors/*/ | wc -l`), không phải do đổi cách đếm — nhưng 4 tên cụ thể vẫn chưa biết.
2. **Trạng thái kết nối của toàn bộ 215 connector hệ thống + 15 custom connector:** CHƯA KIỂM TRA TRẠNG THÁI trong lượt này. Không khẳng định connector nào "đã kết nối". Ghi chú cũ (nguồn thứ cấp, file rà soát 2026-12-02): Google Drive / Sheets / Gmail / Calendar đã kết nối ngày 30/11 theo MEMORY.md; 4 connector này không có lệnh status dạng CLI dưới `/opt/hatch/bin/`.
3. **2 skill trùng tên (`generate_podcast`, `spoken-audio`)** có còn giống hệt nhau giữa bản system và bản custom không: chưa diff lại trong lượt này (lần kiểm chứng gần nhất 2026-10-28 theo `~/workspace/AGENTS.md`).
4. **Cron lệch thành phần ±1 so với 2026-12-02** (26 system + 16 user → 25 system + 17 user, tổng vẫn 43): chưa giải thích được vì không có danh sách từng job ngày 02/12 để đối chiếu; có thể là một job đổi phân loại, hoặc một job hệ thống bị gỡ và một job user được thêm.
5. **`user_goal.list` chỉ trả 1 goal trong khi disk có 101 thư mục `GOAL.md`:** nguyên nhân CHƯA XÁC MINH; trạng thái lifecycle từng goal CHƯA KIỂM TRA qua tool.
6. **Thư mục `~/workspace/system-cron.d/` không tồn tại** dù `cron.list` ghi 25 đường dẫn hệ thống nằm dưới đó: cách runtime quản lý định nghĩa cron hệ thống CHƯA XÁC MINH bằng tài liệu runtime.
7. **File `~/workspace/cron.d/runonce/museai-vm-phase6-after-1630__runonce@2026-12-01T16:35:00.md`** không có trong `cron.list`: đã chạy xong, đã gỡ khỏi schedule, hay lỗi — CHƯA XÁC MINH.
8. **Tools/bin 12 → 16:** giải thích bằng mtime (gcloud, gitleaks 02/12; go, gofmt 03/12) chỉ là SUY LUẬN; chưa có danh sách 12 mục ngày 02/12 để đối chiếu từng tên.
9. **Vòng lặp đo version đầu tiên bị treo** (đã kill): nguyên nhân chưa xác minh chắc chắn; vòng lặp đó đã tạo scaffold `~/apps-script-project` (đã dọn bằng trash, xem §5.1). Các version trong §5 đều đo lại riêng từng tool với timeout 10s, trừ `apps-script-engine` và `fb-cft` (không chạy binary).
10. **Mô tả 1 dòng của skill/connector** chỉ lấy từ phần mở đầu (frontmatter `description` hoặc đoạn mở đầu, cắt 280 ký tự): chi tiết từng thao tác, quyền, tham số của từng skill/connector là CHƯA XÁC MINH cho tới khi đọc toàn bộ file gốc tương ứng — đúng như giới hạn đã ghi trong tài liệu tutor.
11. **Trạng thái kết nối của các connector Google và các connector hệ thống khác** (Cloudflare, Docs, Tasks, Forms, Slack, Notion, Asana…) CHƯA KIỂM TRA trong lượt này; kiểm tra lại trạng thái trước mỗi đợt dùng thật.
12. **Số goal +13 (88 → 101) và số skill/connector tăng** chưa đối chiếu tên từng mục mới với danh sách đầy đủ ngày 02/12 (trừ 4 skill, 4 custom connector và 2 connector hệ thống đã xác định được ở §2–§4) — cần một bản danh sách tên đầy đủ có ngày để các lượt sau diff trực tiếp.

---

*File này chỉ kiểm kê, không phải spec tổng hợp. Không chứa secret, token, mật khẩu, tên, SĐT, email hay CCCD thật. Số liệu chỉ có giá trị tại ngày đo 2026-12-06; đếm lại trước khi trích dẫn sang ngày khác.*

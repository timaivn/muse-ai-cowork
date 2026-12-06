# 05 — Connectors / kết nối ngoài (spec đầy đủ, bước E — spec MuseAI v1)

- **Chủ đề:** Connectors — connector người dùng dùng (5A) + quy trình nộp connector lên directory qua Muse Connector Platform (5B).
- **Ngày tra cứu:** 2026-12-06.
- **Nguồn chính đã đọc:**
  - A — `~/workspace/musAI/nghien-cuu/2026-12-06-A-kiem-ke-vm.md` (kiểm kê VM bằng lệnh thật, đo 2026-12-06 11:23–11:31 +07) — §3 (connector hệ thống), §4 (custom connector), §9 (CHƯA XÁC MINH).
  - B — `~/workspace/musAI/nghien-cuu/2026-12-06-B-platform-muse-ai-docs.md` (platform.muse.ai/docs: lượt 1 browser BLOCKED 11:24–12:09 +07, lượt 2 web search 12:10 +07) — §1, §5, §9, §10, §17, §18.
  - C — `~/workspace/musAI/nghien-cuu/2026-12-06-C-docs-noi-bo-va-tutor-diff.md` (đọc `~/docs/` + đối chiếu tài liệu tutor 2026-11-07, ngày 2026-12-06) — §4 (nhóm tính năng), §5.10/§5.11 (custom connector, bảng trạng thái), §6 #5 (những gì tutor thiếu).
  - Outline đã duyệt — `~/workspace/musAI/nghien-cuu/2026-12-06-spec-outline.md` §5.
  - Thuật ngữ theo `~/workspace/musAI/GLOSSARY.md` (SSOT thuật ngữ).
- **Quyết định đã chốt:**
  - **D-Q5:** chương Connector Platform đầy đủ vào nhóm 05 (5B, §5.6–§5.10) — không hỏi lại.
  - **D-Q4:** KHÔNG chạy status check trong lượt này — toàn bộ 230 connector ghi rõ **"CHƯA KIỂM TRA TRẠNG THÁI"** (xem §5.4).
- **Quy ước nhãn:** FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH / NGUỒN-THỨ-CẤP (theo `~/workspace/musAI/AGENTS.md` + GLOSSARY). Mọi số kèm ngày đo; số từ nguồn thứ cấp ghi rõ là nguồn thứ cấp. Ví dụ trong file này dùng dữ liệu giả và ghi rõ là ví dụ; không dữ liệu cá nhân thật, không secret/token.
- **Phạm vi:** spec này gồm hai nửa khác nhau về đối tượng đọc và nguồn — (5A) connector người dùng dùng trên VM này (nguồn chính A + C) và (5B) cổng developer nộp connector (nguồn chính B). Không gán nội dung nửa này cho nửa kia (outline §0.2, FACT — đính chính 2026-12-06 12:10 +07).

---

## 5A. Connector người dùng dùng (nguồn chính A + C)

### 5.1 Định nghĩa + core rules

- **Định nghĩa (FACT, GLOSSARY + C §4):** Connector là cầu nối ra một platform ngoài (Gmail, Google Calendar, GitHub, Facebook…). Định nghĩa sống trong file `CONNECTOR.md` của connector đó — đọc file gốc trước khi dùng, không dùng tóm tắt từ trí nhớ.
- **Có file `CONNECTOR.md` không có nghĩa là đã kết nối (FACT, GLOSSARY + A §3/§4 + C §4).** Trạng thái kết nối phải kiểm tra trong phiên hiện tại; xem §5.4 — toàn bộ 230 connector trên VM này đang ở trạng thái CHƯA KIỂM TRA TRẠNG THÁI (quyết định D-Q4).
- **Core rule — đăng bài / bình luận (FACT, `~/docs/connectors.md` qua C §4):** đăng bài + bình luận văn bản, mỗi lần phê duyệt mới; không react; không sửa/xóa bài/bình luận trên profile cá nhân hoặc trong nhóm. Tài liệu tutor §4.4 ghi các core rule này — C §4 đối chiếu và xác nhận CÒN ĐÚNG ở mức core rule.
- **Câu tutor "không cho đăng vào nhóm" vẫn NGHI NGỜ (C §4).** `~/docs/connectors.md` chỉ nói "tài liệu của connector liệt kê nơi được đăng", không khẳng định hay phủ định nhóm; cần đọc toàn văn `facebook_cli/CONNECTOR.md` hiện tại mới kết luận được — chưa đọc trong lượt này (xem mục CHƯA XÁC MINH cuối file). Không dùng câu tutor này như khẳng định trong spec.
- **Tài liệu của connector liệt kê nơi được đăng (FACT, `~/docs/connectors.md` qua C §4):** khi muốn biết một connector đăng được ở đâu, đọc chính `CONNECTOR.md` của connector đó, không suy từ core rule chung.

### 5.2 Connector hệ thống: 215 (đo 2026-12-06)

- **Số đếm (FACT, A §3, đo 2026-12-06):** 215 thư mục trong `/opt/hatch/connectors/`, 215/215 có `CONNECTOR.md`. Lệnh đo: `ls -d /opt/hatch/connectors/*/ | wc -l` và `ls /opt/hatch/connectors/*/CONNECTOR.md | wc -l`. Tăng +6 so với snapshot 2026-12-02 (209/209). Số này đếm lại bằng lệnh thật ngày 2026-12-06 trong lúc viết spec này vẫn là 215.
- **2 tên mới xác định được (FACT, A §3):** `dreamrender` và `expedia`, cùng sinh 2026-12-06 10:58 +07 (theo `stat -c %w`, trước lượt đo này). 4 tên còn lại trong +6 **CHƯA XÁC MINH** — vì không có danh sách tên đầy đủ ngày 2026-12-02 để đối chiếu, và mọi thư mục connector hệ thống đều có mtime 1980-01-01 (đóng gói theo image) nên không đối chiếu được bằng ngày sửa (A §9 #1).
- **So với tutor 2026-11-07 (FACT, C §4, đối chiếu tên bằng script):** thêm 137 tên, bớt 1 (`shopify-ucp`, tutor §4.7 liệt kê ở nhóm 5). 137 tên mới gồm nhóm mua sắm (walmart, paypal, capital_one_shopping, carrefour, debenhams…), du lịch (google-travel, easyjet, ryanair, luma…), dev/nền tảng (cloudflare, warp, xero, hubspot, zendesk…) và cả tên nghe như test/bảo mật (`testbunny`, `security_ctf`).
- **SUY LUẬN — `shopify-ucp` → `ucp` có thể là đổi tên — CHƯA XÁC MINH** (C §5 #4; cần đọc `ucp/CONNECTOR.md`). A §3 ghi mục đích 1 dòng của `ucp`: "UCP checks out Meta Catalog products, or a storefront cart privately retained by the browser checkout handoff, with the merchant, paid with Link by Stripe or Shop Pay…" — nội dung này khớp với vai trò checkout của `shopify-ucp` cũ ở mức tên gọi, nhưng chưa đủ để khẳng định là đổi tên.
- **137 tên mới CHƯA XẾP NHÓM (FACT, C §4):** bảng 8 nhóm của tutor (§4.3–§4.10) chỉ bao phủ 79/215 connector. Phân nhóm lại toàn bộ là việc riêng (cần đọc toàn văn `CONNECTOR.md` từng connector mới) — chưa làm trong lượt này; spec v1 không bịa phân nhóm mới.
- **Số directory công khai ~37–40 KHÁC 215 trong VM (NGUỒN-THỨ-CẤP, B §5, cuối 09/2026):** tracker đếm khoảng 37–40 connector live trên directory công khai (27 xác nhận + 13 từ một nguồn không chính thức). VM chứa cả connector docs nội bộ / custom / chưa public — **không đồng nhất hai con số** (B §5). Con số 37–40 cũng đã cũ (cuối 09/2026) và CHƯA XÁC MINH lại.
- **Danh sách 215 tên (FACT, A §3 — mục đích 1 dòng của từng tên trỏ về A §3, không copy toàn bộ bảng 215 dòng vào spec):**

  `adobe`, `agentman_skills`, `agenttask`, `agoda`, `ahrefs`, `ai_manga_studio`, `airtable`, `app_00widget`, `apple_healthkit`, `apple_music`, `argos`, `arketa`, `asana`, `aura_historia`, `basecamp`, `beehiiv`, `box`, `bulkpublish`, `calendly`, `canva`, `capital_one_shopping`, `careem`, `carrefour`, `certarc`, `chavruti`, `circle`, `circleback`, `close`, `cloudflare`, `clutch`, `crosswalk`, `crunchbase`, `cult_beauty`, `deal_ai`, `debenhams`, `deepl`, `deglaze`, `descript`, `despegar`, `dns_doctor`, `doordash_mcp`, `dreamrender` [mới sau 02/12], `dropbox`, `duffel`, `easyjet`, `eight_sleep`, `elevenlabs`, `engentfy_cadence`, `estimatekit`, `evernote`, `expedia` [mới sau 02/12], `facebook_cli`, `fever`, `fidexa`, `figma`, `filament`, `financial_datasets`, `find_a_pro`, `findtime_io`, `flightaware`, `flow_state_endurance`, `flux`, `forthclear`, `function_health`, `gamma`, `getmattered`, `ghl`, `github`, `gmail`, `google-travel`, `google_calendar`, `google_contacts`, `google_docs`, `google_drive`, `google_forms`, `google_health_connect`, `google_sheets`, `google_slides`, `google_tasks`, `gopuff`, `grab_mcp`, `granola`, `groundquote`, `grubhub`, `gumroad_mcp`, `gusto`, `healthex`, `hootsuite`, `hubspot`, `ifttt`, `ilu_rennik`, `imap_email`, `inkmotion`, `inkspired`, `instacart`, `instagram`, `instagram_messages`, `instaport`, `intellist`, `jellypod`, `justpark`, `kavak`, `klaviyo`, `klynx`, `krea`, `kukini`, `lemonpost`, `linear`, `local_falcon`, `lookfantastic`, `lovable`, `luau`, `lugg`, `luma`, `manufact`, `meltflex`, `mercury`, `messenger_read`, `meta_ads`, `meta_catalog_search`, `moneyforward_me`, `movemate`, `muse_mail`, `myprotein`, `notion`, `onepassword`, `opendoor`, `opentable`, `opusclip`, `otter`, `outlook_calendar`, `outlook_contacts`, `outlook_mail`, `pandadoc`, `pantry_persona`, `pantryfy`, `paperoffice_ai`, `partypal`, `paypal`, `pcexpress`, `peloton`, `peristyle_grocery_cart`, `pethubble`, `philips_hue`, `piki`, `places`, `plaid`, `playdrop`, `pool`, `poppy`, `postiz`, `postpone`, `printify`, `quickbooks`, `rankify`, `rappi_mcp`, `readwise_mcp`, `rememberthemilk`, `replit`, `revup`, `runway_mcp`, `ryanair`, `ryze_ai`, `secondpage`, `security_ctf`, `sentisense`, `shelvio`, `shop-pay`, `shopback_mcp`, `shopify`, `shopsbuilder`, `siftivo`, `slack`, `solmarrow`, `spotify`, `spreeflo`, `stripe`, `stripe-link`, `studocu`, `super_ai`, `superhuman`, `swarm_by_foursquare`, `sweetgreen`, `tabico`, `tailscale`, `taim`, `tella`, `tessie`, `testbunny`, `the_prompting_company`, `threads`, `threads_messages`, `ticketmaster`, `todoist`, `trainingdojo`, `trustandwill`, `typeform`, `uber_courier`, `ucp`, `vercel`, `vidiq_mcp`, `vritto`, `vurbalize`, `walmart`, `warp`, `wavelength`, `wendy`, `withings`, `wix`, `workouter`, `xero`, `zapier`, `zendesk`, `zocdoc`, `zoom`.

  Lưu ý đọc danh sách: mục đích 1 dòng của mỗi tên lấy từ phần mở đầu `CONNECTOR.md` tương ứng — xem A §3. Chi tiết từng thao tác / quyền / tham số của từng connector là CHƯA XÁC MINH cho tới khi đọc toàn bộ file gốc (A §9 #10). Một số connector không cần kết nối tài khoản (ví dụ — theo A §3: `easyjet` read-only, không cần connect; `flightaware` không có account để connect, không API key; `google-travel` không gọi mạng, không có gì để connect; `meta_catalog_search` không cần sign-in) — nhưng "không cần connect" vẫn không đồng nghĩa "đã kiểm tra trạng thái" (xem §5.4).

### 5.3 Custom connector trên VM này: 15 (đo 2026-12-06)

- **Số đếm (FACT, A §4, đo 2026-12-06):** 15 thư mục trong `~/workspace/custom-connectors/`, 15/15 có `CONNECTOR.md`. Lệnh đo: `ls -d ~/workspace/custom-connectors/*/ | wc -l` và `ls ~/workspace/custom-connectors/*/CONNECTOR.md | wc -l`. Tăng +4 so với snapshot 2026-12-02 (11). Tutor 2026-11-07 ghi 3 → nay 15 (C §5.10, LỖI THỜI).
- **4 tên mới xác định được cả 4 (FACT, A §4, theo `stat -c %w`):**
  - `custom.threejs-resources` — sinh 2026-12-02 09:53 +07.
  - `custom.muse-local-files-msi-322` — sinh 2026-12-03 15:07 +07.
  - `custom.timai-ci-pat` — sinh 2026-12-04 00:10 +07.
  - `custom.tiktok-muse-hub` — sinh 2026-12-04 21:41 +07.
- **Danh sách 15 tên + mục đích 1 dòng (FACT, A §4 — mục đích lấy từ phần mở đầu `CONNECTOR.md`):**

  | # | Connector | Mục đích (1 dòng, từ CONNECTOR.md) |
  |---|---|---|
  | 1 | `custom.byadsco-meta-ads` | Nối Muse với Byadsco Meta Ads MCP server tự host trên Cloud Run qua streamable HTTP endpoint; xác thực bằng credential `oauth2_code` đã đăng ký. |
  | 2 | `custom.comfyui-bvpt03` | Nối Muse với ComfyUI trên bvpt03 qua MCP; không account, không API key, không OAuth. |
  | 3 | `custom.craft-anything` | MCP local tới Craft Anything CLI build từ source trên VM này; stdio, không account, không OAuth, không endpoint mạng. |
  | 4 | `custom.facebook_reels` | Đăng Reel cá nhân bằng `facebook-cli post create` với 1 file video. |
  | 5 | `custom.gemini` | Nối Muse với Gemini Developer API qua REST API; xác thực bằng `api_key` đã đăng ký; chỉ gọi `generativelanguage.googleapis.com`. |
  | 6 | `custom.huggingface` | Nối Muse với Hugging Face Hub qua hosted MCP server tại `https://huggingface.co/mcp`; xác thực bằng `oauth2_code` đã đăng ký. |
  | 7 | `custom.muse-local-files-msi-322` [mới sau 02/12] | Nối Muse với file local trên thiết bị msi-322 qua device agent API. |
  | 8 | `custom.muse-local-files-timaivn` | Nối Muse với file local trên thiết bị timaivn qua device agent API. |
  | 9 | `custom.reverse-engineer-marketing` | MCP local tới Reverse Engineer Marketing (REM) server build từ source trên VM này; stdio, không account, không OAuth. |
  | 10 | `custom.scrapecreators` | Nối Muse với ScrapeCreators REST API (`api.scrapecreators.com`); đọc dữ liệu social công khai và ad library công khai trên 38+ platform API. |
  | 11 | `custom.threejs-resources` [mới sau 02/12] | Nối Muse với Three.js Resources qua hosted MCP server; public, miễn phí, read-only; không credential, không signup, không OAuth. |
  | 12 | `custom.tiktok-muse-hub` [mới sau 02/12] | Nối Muse với TikTok Muse Hub MCP server tự host trên Cloud Run qua streamable HTTP endpoint; xác thực bằng `oauth2_code` đã đăng ký. |
  | 13 | `custom.timai-ci-pat` [mới sau 02/12] | Nối Muse với GitHub REST API thay mặt tài khoản timaivn qua fine-grained personal access token do user sở hữu; xác thực bằng `api_key` đã đăng ký; chỉ gọi `api.github.com`. |
  | 14 | `custom.x` | Nối Muse với X qua X API v2 REST API; xác thực bằng `oauth2_code` đã đăng ký; chỉ gọi `api.x.com`. |
  | 15 | `custom.zalo-sidecar` | Adapter nối Muse với sidecar Zalo 2anh đang chạy trên máy này; v1.7 (11/11/2026, đợt 3): 54 công cụ. |

- **Trạng thái kết nối của 15 custom connector: CHƯA KIỂM TRA TRẠNG THÁI trong lượt này (A §4; xem §5.4).** A chỉ đọc phần mở đầu `CONNECTOR.md`, không gọi status connector nào.
- **Ghi chú về thuật ngữ "custom connector (private)" (FACT, GLOSSARY + B §9):** custom connector là connector riêng user nhờ Muse tự viết cho một dịch vụ chưa có trong directory, từ API / MCP server / CLI; Meta không review ("Meta doesn't review custom connectors or how they use your information"). Phân biệt với directory connector ở §5.9.
- **Ghi chú về "custom skill" khi nhắc tới custom connector (FACT, GLOSSARY + B §4/§8):** cộng đồng mô phỏng skill bằng cách dùng Goals / memory / Custom Connector — nhưng "custom skill" ở đây là cơ chế nội bộ của VM này (file SKILL.md + skill.yaml trong `~/workspace/custom-skills/`, do user/Muse viết thêm), không phải tính năng cài đặt chính thức của Meta; theo Meta thì "Skills are developed by Meta and are already part of Muse" và không có nút upload / cài skill chính thức trong app Muse (tính đến 10/2026, nguồn thứ cấp — B §4/§8). Mọi chỗ trong spec này dùng từ "custom skill" đều theo nghĩa nội bộ VM này, không phải tính năng chính thức của Meta.

### 5.4 Trạng thái kết nối: CHƯA KIỂM TRA cho toàn bộ 230 connector

- **Khẳng định chính của spec v1 (FACT về phương pháp, quyết định D-Q4):** trạng thái kết nối của toàn bộ 230 connector (215 hệ thống + 15 custom) là **CHƯA KIỂM TRA TRẠNG THÁI**. A chỉ đếm thư mục + đọc phần mở đầu `CONNECTOR.md`, không gọi status connector nào trong lượt đo 2026-12-06 (A §9 #2). Spec v1 **không khẳng định connector nào "đã kết nối"** — kể cả các connector mà trí nhớ của user ghi là đã kết nối trước đây.
- **Bảng trạng thái kết nối của tutor (§5.11) đã quá hạn kiểm tra (FACT, C §5.11):** bảng ghi ngày kiểm tra 2026-10-29 → 2026-11-07 — mọi dòng đều đã quá hạn kiểm tra. Bảng không sai như ảnh chụp ngày kiểm tra, nhưng không được đọc như trạng thái hiện tại (LỖI THỜI về thời điểm).
- **Token Hugging Face hết hạn 2026-11-07 14:46 +07 (FACT theo tutor §5.11, qua C §5.10) — trạng thái hiện tại CHƯA XÁC MINH.** Token đã quá hạn gần 1 tháng tính tới 2026-12-06; không suy ra từ đó rằng connector `custom.huggingface` hiện disconnected hay connected — phải kiểm tra lại trong phiên.
- **`vidiq_mcp` ghi `not_connected` ngày 2026-11-05 (FACT theo tutor §5.11, qua C §5.11) — CHƯA ĐO lại.** Không dùng dòng cũ này làm trạng thái hiện tại.
- **Ghi chú cũ (NGUỒN-THỨ-CẤP, file rà soát 2026-12-02, qua A §3):** Google Drive / Sheets / Gmail / Calendar đã kết nối ngày 30/11 theo MEMORY.md — không đo lại trong lượt này (A §9 #2). Ghi chú này chỉ là thông tin tham khảo có nguồn, không phải trạng thái đã kiểm chứng ngày 2026-12-06. Ngoài ra A §9 #11 ghi rõ: trạng thái kết nối của các connector Google và các connector hệ thống khác (Cloudflare, Docs, Tasks, Forms, Slack, Notion, Asana…) CHƯA KIỂM TRA trong lượt này; kiểm tra lại trạng thái trước mỗi đợt dùng thật.
- **Cách kiểm tra đúng (FACT, `~/docs/connectors.md` qua C §1):** trạng thái kết nối phải kiểm tra trong phiên hiện tại, theo đúng lệnh trong tài liệu của connector đó — ví dụ (theo A §3): `xero` có lệnh `status` riêng và khi `not_connected` thì dùng `authorize-url` để lấy link kết nối. Không có một lệnh status chung cho mọi connector; mỗi connector tự mô tả cách kiểm tra trong `CONNECTOR.md` của nó.
- **Hệ quả cho người đọc spec:** mọi câu trong các nhóm khác của spec v1 nói về việc "dùng connector X" đều phải hiểu là "dùng khi connector X đã được kiểm tra là connected trong phiên đó", không phải "connector X chắc chắn đang connected".

### 5.5 Cơ chế phê duyệt / quyền / vùng — tutor THIẾU

Mục này ghi những gì tài liệu tutor 2026-11-07 không nhắc tới nhưng `~/docs/` đã có (C §4, mục THIẾU + C §6 #5). Trạng thái: FACT theo `~/docs/` — C đã đọc mở đầu / đoạn liên quan của các file `~/docs/`; chi tiết đầy đủ CHƯA XÁC MINH vì C chưa đọc toàn văn `connectors.md` (181 dòng).

- **Action permissions / Background sync (FACT, `~/docs/connectors.md` §Action permissions, qua C §4):** user chặn từng hành động đọc/ghi, tách khỏi OAuth scope; manifest.yaml cho default. Nghĩa là quyền đọc/ghi của một connector không chỉ do OAuth scope quyết định — user có thể chặn từng action riêng lẻ trong Muse. Chi tiết cơ chế (mặc định Ask/Deny theo manifest, cách đổi default) CHƯA XÁC MINH đầy đủ vì C chưa đọc toàn văn `connectors.md`.
- **Connector bị giới hạn theo vùng (FACT, `~/docs/connectors.md` §Region availability, qua C §4):** connector không được cung cấp ở vùng đó sẽ từ chối mọi lệnh — đó là trạng thái thiết kế, không phải lỗi. Khi một connector từ chối mọi lệnh, kiểm tra region availability trước khi kết luận là lỗi kết nối hay lỗi tài khoản.
- **Additional OAuth access (FACT, `~/docs/connectors.md`, qua C §4):** `connectors.md` có mục additional OAuth access — tutor không nhắc tới. Nội dung chi tiết CHƯA XÁC MINH (C chỉ đọc mở đầu / đoạn liên quan).
- **Khả năng dùng app Mac local mà không cần kết nối tài khoản (FACT, `~/docs/connectors.md` + `~/docs/devices/mac_app.md`, sửa 2026-11-11, qua C §4 + C §6 #5):** dùng được app Mac local (Mail / Messages / Notes / Calendar / Reminders / Contacts), tìm lịch sử WhatsApp desktop — mà không cần kết nối tài khoản. Đây là khả năng của Mac app (máy Mac của user), khác với connector: không cần OAuth, không cần `CONNECTOR.md`. Chi tiết phạm vi từng app CHƯA XÁC MINH (C chỉ đọc mở đầu `mac_app.md` 112 dòng + đoạn liên quan).
- **Liên hệ với HITL (FACT, B §5 guidelines §3.3 — xem §5.7):** reads/writes mặc định Ask on first use; sensitive write hỏi mọi lần. Cơ chế phê duyệt của connector (action permissions) và cơ chế HITL của platform guidelines là hai lớp khác nhau: một lớp là quyền user chặn từng action trong app, một lớp là prompt phê duyệt trước mỗi lần chạy tool nhạy cảm. Spec v1 ghi cả hai, không gộp chúng thành một.

---

## 5B. Quy trình nộp connector lên directory — Muse Connector Platform (nguồn chính B)

### 5.6 Platform là gì + đính chính phạm vi

- **Đính chính quan trọng (FACT, B — đính chính 2026-12-06 12:10 +07):** platform.muse.ai/docs KHÔNG phải tài liệu hướng dẫn dùng Muse. Giả định ban đầu "platform docs là tài liệu tổng quan về Muse AI" là SAI — đã đính chính, không giấu (outline §0.2).
- **Platform là gì (FACT, B):** platform.muse.ai là Muse Connector Platform — cổng developer để bên thứ ba nộp connector (API hoặc MCP server) cho Muse (personal agent tại muse.ai). Tagline của platform (Stacktree, nộp form 19/09/2026): "Meet your users where they are with Muse Connector Platform."
- **Trang /docs là gì (FACT, B §1 — SNIPPET-TRANG-GỐC):** trang /docs là "Muse — Connector Guidelines — Meta", tài liệu dành cho nhà phát triển nộp connector, không phải sổ tay người dùng Muse. Nguồn thứ cấp độc lập khớp nhau (9io.ai, đọc 24/10/2026): "Meta's public material on Muse for developers is a landing page, a guidelines page and the terms, and the submission form needs a Meta login."
- **Sitemap: chỉ xác nhận được 1 trang (FACT, B §1):** trang duy nhất được search index trả về là https://platform.muse.ai/docs. Truy vấn `site:platform.muse.ai` trả 0 kết quả — công cụ search không lập chỉ mục domain này theo toán tử site:. Sitemap đầy đủ KHÔNG lấy được. Có thể docs site chỉ có trang guidelines này + trang terms/policies + form nộp (cần đăng nhập) — **CHƯA XÁC MINH**.
- **Toàn văn /docs chưa đọc được (FACT, B lượt 1 + lượt 2):** chỉ có snippet search các mục 1–4 (crawl ~04/12/2026); `browser.open` bị chặn `control_plane_destination_blocked` lúc 12:10, không thử lại theo hướng dẫn hệ thống. Trước đó, lượt 1 bằng Muse for Chrome (11:24–12:09 +07) cũng BLOCKED: 3 tab đều hiện lỗi ERR_BLOCKED_BY_CLIENT ("This page has been blocked by an extension"); test Ẩn danh lúc 12:00 PASS (trang mở được, hiện đầy đủ "Muse — Connector Guidelines", mục "2. Example: Cedar Stays" với bảng Do/Don't, sidebar Getting started 01/02/03) — đúng là một extension ở chế độ thường chặn trang này; nghiên cứu E kết luận extension Muse KHÔNG phải thủ phạm trực tiếp, extension cụ thể vẫn CHƯA XÁC MINH (B lượt 1 + B CHƯA XÁC MINH #18). Đường browser đóng 12:09 theo quyết định user, chuyển sang web search.
- **Sidebar Getting started 01/02/03 (CHƯA XÁC MINH, B §1):** gợi ý từ ảnh chụp Ẩn danh của user lúc 12:00 — trang có sidebar "Getting started" với các mục đánh số 01/02/03; tiêu đề đầy đủ không đọc được trong ảnh. Không ghi tiêu đề nào cho 3 mục này trong spec.
- **Hệ quả phạm vi (FACT, B):** các chủ đề của app người dùng (skills, tools, VM, Feed/Ideas/goals/memory/voice, pricing, security phía consumer) KHÔNG nằm trong docs site này — chúng thuộc Help Center và `~/docs/` nội bộ (luồng C), không ép vào B. Phần 5B này chỉ phủ connector-platform.

### 5.7 Guidelines §1–§6 (theo snippet trang gốc)

Nguồn: B §5 (SNIPPET-TRANG-GỐC — đoạn text của chính trang platform.muse.ai/docs do search index trả về, crawl ~04/12/2026) + B §18. Nội dung dưới đây là theo snippet; chỗ nào snippet không có thì ghi rõ CHƯA XÁC MINH, không bịa thêm.

- **§1.1 Complete the task (FACT theo snippet):** "Muse should be able to finish all tasks your Connector starts, within Muse's approved tool scope." Nếu dịch vụ hỗ trợ booking / purchasing / scheduling thì Connector phải hoàn thành trọn vẹn: search, availability, pricing and terms, authorization, checkout (khi cần), confirmation — kèm status checks, changes, cancellations, returns, refunds (nơi sản phẩm có hỗ trợ). Đưa user ra ngoài để hoàn tất checkout thì "does not meet the completion requirement" (nguồn thứ cấp mcptower diễn giải đúng ý này).
- **§1.2 Add value beyond the browser (FACT theo snippet):** Muse đã tự duyệt web được; Connector phải tốt hơn trải nghiệm browser nhờ thông tin tốt hơn, quyền truy cập tài khoản, thao tác đáng tin hơn, hoặc ít bước hơn. Chỉ bọc lại trang web công khai hoặc liệt kê link thì không đủ.
- **§2 Example: Cedar Stays (FACT theo snippet):** dịch vụ giả tưởng — tìm / đặt / hủy phòng. Request mẫu: "Book a room for two in Portland, December 4–6, under $500 total, with free cancellation." (ví dụ — dữ liệu giả trong guidelines gốc, ghi rõ là ví dụ.) Bảng Do / Don't theo từng bước:
  - Search: trả phòng khớp ngày/khách/hủy miễn phí; không trả link generic.
  - Price: hiện tổng tiền, tiền tệ, thuế, phí, thời điểm thanh toán, điều khoản hủy; không quảng cáo giá đêm rồi cộng phí ở checkout.
  - Booking: đặt phòng đã duyệt, trả reservation ID đã xác nhận; tóm tắt trước rồi mới xin phép đặt; không gọi checkout link/cart hay coi request chờ xử lý là đã đặt.
  - Failures: kiểm tra trạng thái booking gốc trước khi thử lại; chống đặt trùng / tính tiền trùng; báo lỗi + hướng xử lý rõ ràng; không thử lại mù hay nhận thành công khi chưa xác nhận.
  - Follow-up: hỗ trợ xác nhận, kiểm tra trạng thái, đổi, hủy, hoàn tiền; hiện chi phí và xin phê duyệt; không đẩy user về website với các task đã hỗ trợ.
- **§3 Tool permissions (FACT theo snippet, trừ §3.4):**
  - **§3.1 Offer read-only account access:** khi dùng OAuth, nên cho user tùy chọn giới hạn quyền ở mức Read Only nếu có thể.
  - **§3.2 Phân loại tool (review sẽ phân loại từng tool):** Read — chỉ lấy thông tin, không đổi dữ liệu / trạng thái tài khoản / quyền (ví dụ: tìm availability, kiểm tra booking). Write — tạo / sửa / xóa dữ liệu, đổi quyền, hoặc hành động thay user (ví dụ: lưu favorite, tạo reservation). Sensitive write — hành động không đảo ngược được hoặc hệ trọng (mua hàng, gửi email…). Tool nào vừa đọc vừa ghi thì xếp loại Write.
  - **§3.3 Permission choices — HITL (human-in-the-loop):** reads và writes từ platform Connector mặc định Ask on first use; user có thể chọn Always allow cho tool không nhạy cảm. Read: hỏi lần đầu, rồi hỏi mỗi lần trừ khi đã chọn Always allow (lựa chọn: Allow once · Always allow · Deny). Write, not sensitive: giống Read. Write, sensitive: hỏi mọi lần (chỉ Allow once · Deny, không có Always allow). Các prompt phê duyệt này được gọi là human-in-the-loop (HITL) checks.
  - **§3.4 Respect the scope of approval — nội dung CHƯA XÁC MINH** (không nằm trong snippet).
- **§4 Trust and integrity (FACT theo snippet cho §4.1–§4.2; phần sau CHƯA XÁC MINH):**
  - §4.1: tuân thủ Connector Platform Terms và Connector Platform Policies.
  - §4.2: chỉ xin dữ liệu tối thiểu cần cho từng tool và chỉ dùng để cung cấp Connector.
  - Nội dung tiếp theo của §4 (từ §4.3 trở đi) không nằm trong snippet — **CHƯA XÁC MINH**.
  - Bổ sung từ nguồn thứ cấp (mcptower, khớp với guidelines — NGUỒN-THỨ-CẤP): không bán dữ liệu user, không dùng để train model, giá và kết quả phải chính xác, credentials không nằm trong prompt/log/URL, báo cáo sự cố bảo mật cho Meta trong 48 giờ; connector tài chính hiện chỉ được quyền đọc.
- **§5 Submit through the Muse Connector Platform (FACT theo snippet — tên mục; chi tiết xem §5.8):** nộp qua form gồm Connector overview (5.1), Business verification (5.2), Data processing questionnaire (5.3), integration credentials/docs, test account + demo. Chi tiết từng mục của §5 ngoài tên gọi là CHƯA XÁC MINH ở mức snippet trang gốc — phần chi tiết trong §5.8 là NGUỒN-THỨ-CẤP.
- **§6 Review process (FACT theo snippet — tên 3 giai đoạn; chi tiết CHƯA XÁC MINH):** 3 giai đoạn — risk assessment, tool review, end-to-end QA. Nội dung chi tiết §6 không nằm trong snippet — CHƯA XÁC MINH ngoài tên 3 giai đoạn (tên 3 giai đoạn được nhiều nguồn thứ cấp độc lập xác nhận khớp — xem §5.8).

### 5.8 Quy trình nộp directory connector (chi tiết, nguồn thứ cấp)

Nguồn: B §9 (NGUỒN-THỨ-CẤP: apitracker, jwatte, allcleardigital, mcptower). Toàn bộ mục này là nguồn thứ cấp — chưa có nguồn chính thức ngoài snippet §5–§6 ở §5.7. Không dùng mục này để khẳng định yêu cầu chính thức của Meta; dùng làm hướng dẫn thực hành có ghi rõ nguồn.

- **Form 3 bước tại muse.ai/platform:**
  1. **Overview:** tên connector, công ty/developer, website sản phẩm, example prompts, icon 512×512 PNG/SVG, payments — Meta hợp tác Stripe, thanh toán qua Link.
  2. **Technical specs:** chọn connection type — Raw API (API base URL + optional OpenAPI spec URL + docs) hoặc Existing MCP (hosted MCP endpoint URL + docs); auth: API keys, OAuth với PKCE, Other.
  3. **Review:** đọc lại toàn bộ, 3 xác nhận — có quyền nộp, nộp không đảm bảo duyệt, đồng ý Connector Terms.
- **Ba việc phải xong trước khi review bắt đầu (portal, quan sát 11/2026 — NGUỒN-THỨ-CẤP):**
  - (a) **Business verification qua Persona (KYB):** xác minh doanh nghiệp vận hành API; portal 11/2026 không thấy đường cho cá nhân — tức người nộp là cá nhân chưa rõ nộp bằng đường nào (CHƯA XÁC MINH).
  - (b) **Data processing questionnaire 7 trang:** dữ liệu truy cập và lý do, bảo vệ, chia sẻ, lưu trữ, xóa; kết thúc bằng security attestations.
  - (c) **Technical details + chứng minh quyền kiểm soát server:** file text tại `https://<MCP host>/.well-known/muse-challenge/<64-hex token>` (đây là mẫu đường dẫn, không phải token thật), HTTPS 200, không đăng nhập, không redirect, trong 7 ngày.
- **Review 3 giai đoạn (NGUỒN-THỨ-CẤP):** risk assessment → tool review → end-to-end QA (kiểm thử thủ công, test trên dịch vụ thật, không phải package upload).
- **Thời gian review (NGUỒN-THỨ-CẤP):** không công bố thời gian review; người nộp sớm được báo là tính bằng tuần, không phải ngày. Đến 23/09/2026 Meta nhận hơn 1.500 đơn trong chưa đầy 1 tuần (nguồn thứ cấp allcleardigital/mcptower).
- **Phí nộp / phí niêm yết connector: CHƯA XÁC MINH** (B §17 + B CHƯA XÁC MINH #12): platform không công bố giá hay chia doanh thu ("no pricing, no revenue share" — Stacktree 19/09/2026; 9io.ai 24/10/2026); không nguồn nào nêu có phí hay miễn phí.

### 5.9 Directory vs private custom connector + luồng deep link cộng đồng

- **Phân biệt hai loại (FACT, B §9 — nguồn thứ cấp, nhiều nguồn khớp nhau):**
  - **Directory connector (public):** doanh nghiệp nộp tại muse.ai/platform (hoặc platform.muse.ai), Meta review 3 giai đoạn rồi mới niêm yết (xem §5.8).
  - **Custom connector (private):** user nhờ Muse tự viết cho một dịch vụ chưa có trong danh sách, từ API / MCP server / CLI; Meta không review ("Meta doesn't review custom connectors or how they use your information, so grant access with caution"). Cách làm theo các hướng dẫn (nguồn thứ cấp, khớp nhau): hỏi Muse trong chat → đưa 4 thông tin (tên, transport, URL, cách đăng nhập) → OAuth (hoàn tất đăng nhập Muse mở ra) hoặc API key (dán vào secure credential prompt, không dán vào chat) → liệt kê tools → thử 1 lệnh read-only → đặt approval policy (read-only / hỏi từng action / cho phép).
- **Luồng deep link cộng đồng (CHƯA XÁC MINH — gist cộng đồng, chưa kiểm chứng độc lập, ghi để tham khảo, không phải docs):** flow custom connector bị chặn sau flag nội bộ `voyager_is_employee`, nhưng route tĩnh `https://muse.ai/connect/api-key?service=<SERVICE_NAME>&spec=<BASE64URL_JSON>` (mẫu đường dẫn, không phải link thật) vẫn mở được khi đã đăng nhập muse.ai; `spec` là credential descriptor (version 1, `credential.name` phải bắt đầu `custom.`, domains, đúng 1 credential; cấm các tên field `client_secret`, `access_token`, `password`…); có luồng anh em `/connect/oauth` cho OAuth. **Không phải MCP, không biến endpoint thành tool** (spec không phải OpenAPI). Nguồn: gist cộng đồng (Hormold) — ghi lại đúng nội dung gist, chưa kiểm chứng độc lập (B §9). Không dùng luồng này làm hướng dẫn chính thức; không dán secret/token vào bất kỳ link hay spec nào.
- **Liên hệ với VM này:** 15 custom connector ở §5.3 là ví dụ thực tế của loại private — được viết cho VM này, không qua review của Meta, không niêm yết trên directory.

### 5.10 API và authentication phía connector

- **Phía connector — nộp directory (NGUỒN-THỨ-CẤP, B §10):** connection type Raw API hoặc Existing MCP (hosted endpoint, HTTPS, publicly reachable, không IP allowlist); auth: API key, OAuth với PKCE, hoặc Other; phải có docs công khai ở URL ổn định; JSON lỗi phải trả đúng mã JSON-RPC (ví dụ: bad JSON → `-32700`, không trả trang HTML); `/.well-known/oauth-authorization-server` không phục vụ thì phải trả 404 thật. Nguồn: allcleardigital, mcptower.
- **Meta không công bố (FACT theo nguồn thứ cấp 9io.ai 24/10/2026, B §10):** MCP revision, transport, token lifetime, fee, review time — "Meta's public pages name no MCP revision, transport, token lifetime, fee or review time."
- **Phía personal agent: KHÔNG có REST API công khai chính thức của Meta cho app Muse (CHƯA XÁC MINH ở mức phủ định có nguồn — B §10):** FAQ của bên thứ ba (suncodevn) tự nói rõ: "Muse AI gốc từ Meta hiện chỉ cung cấp giao diện người dùng web và ứng dụng tiêu dùng cá nhân, chưa hỗ trợ RESTful API cho nhà phát triển bên thứ ba." Gateway của họ (museai.suncodevn.com, endpoint `/api/v1/chat`, `/api/v1/generate-image`, `/api/v1/video/generate`, auth `Authorization: Bearer`) là sản phẩm bên thứ ba, reverse-engineer Noise protocol — **KHÔNG dùng làm nguồn cho spec Meta**. Các sản phẩm cùng tên khác (musehub.ai, ai696.cc) cũng không phải của Meta, không dùng làm nguồn (B, mục "Những gì KHÔNG được nhầm").
- **Muse Code có auth riêng — không áp dụng cho app Muse (FACT, B §10):** Muse Code (coding agent CLI của Meta, sản phẩm khác app Muse cá nhân) có auth riêng: browser sign-in hoặc API key (`META_API_KEY`, `muse auth set`, `/login`, `muse logout`); billing theo token. Không áp dụng cơ chế này cho app Muse cá nhân. (Ghi chú thuật ngữ: "custom skill" của Muse Code — skill dạng thư mục SKILL.md với YAML frontmatter, 4 nguồn built-in/user/project/plugin, kiểm tra `muse skills validate`, gọi `/<skill-id>` — cũng không áp dụng cho app Muse; đây là cơ chế nội bộ của Muse Code, không phải tính năng cài đặt chính thức của app Muse — B §4.)

---

## CHƯA XÁC MINH (nhóm 05 — cập nhật 2026-12-06, spec v1)

1. Trạng thái kết nối của toàn bộ 230 connector (215 hệ thống + 15 custom) — CHƯA KIỂM TRA TRẠNG THÁI trong lượt này theo quyết định D-Q4 (A §9 #2; §5.4). Cần một lượt status check riêng (chưa duyệt) trước khi khẳng định connector nào "đã kết nối".
2. 4 trong 6 tên connector hệ thống mới (209 → 215) chưa xác định được (A §9 #1; §5.2).
3. `shopify-ucp` → `ucp` có phải đổi tên không — SUY LUẬN, CHƯA XÁC MINH; cần đọc `ucp/CONNECTOR.md` (C §5 #4; §5.2).
4. Câu tutor "không cho đăng vào nhóm" — NGHI NGỜ; cần đọc toàn văn `facebook_cli/CONNECTOR.md` (C §4; §5.1).
5. Phân nhóm lại cho 137 connector hệ thống mới (bảng 8 nhóm tutor chỉ bao phủ 79/215) — CHƯA XẾP NHÓM (C §4; §5.2).
6. Chi tiết đầy đủ của `~/docs/connectors.md` (181 dòng) — C chỉ đọc mở đầu / đoạn liên quan; action permissions, region availability, additional OAuth access, Mac local-app: chi tiết CHƯA XÁC MINH (C §4; §5.5).
7. Token Hugging Face hết hạn 2026-11-07 14:46 +07 — trạng thái hiện tại của `custom.huggingface` CHƯA XÁC MINH (C §5.10; §5.4).
8. `vidiq_mcp` ghi `not_connected` ngày 2026-11-05 — CHƯA ĐO lại (C §5.11; §5.4).
9. Ghi chú cũ "Google Drive/Sheets/Gmail/Calendar đã kết nối ngày 30/11" (nguồn thứ cấp, file rà soát 2026-12-02) — không đo lại trong lượt này (A §9 #2; §5.4).
10. Sitemap đầy đủ của platform.muse.ai — chỉ xác nhận 1 trang /docs; sidebar Getting started 01/02/03 chưa đọc được tiêu đề (B §1 + B CHƯA XÁC MINH #1; §5.6).
11. Toàn văn trang /docs — chỉ có snippet search các mục 1–4 (crawl ~04/12/2026); nội dung §3.4, §4 phần sau, §5 chi tiết, §6 chi tiết CHƯA XÁC MINH (B CHƯA XÁC MINH #2; §5.7).
12. Extension cụ thể nào chặn platform.muse.ai ở tab thường — nghiên cứu E kết luận extension Muse không phải thủ phạm trực tiếp; thủ phạm vẫn chưa xác định (B CHƯA XÁC MINH #18; §5.6).
13. Có hay không các trang platform.muse.ai khác ngoài /docs (terms, policies, form nộp cần đăng nhập) — form nộp cần Meta login nên không đọc bằng search (B CHƯA XÁC MINH #19; §5.6).
14. Quy trình nộp directory connector (§5.8) — toàn bộ là NGUỒN-THỨ-CẤP, chưa đối chiếu nguồn chính thức ngoài snippet §5–§6; riêng đường nộp cho cá nhân (portal 11/2026 không thấy đường cho cá nhân) CHƯA XÁC MINH.
15. Phí nộp / phí niêm yết connector trên platform — platform không công bố; không nguồn nào nêu có phí hay miễn phí (B §17 + B CHƯA XÁC MINH #12; §5.8).
16. Luồng deep link cộng đồng (`/connect/api-key`, flag `voyager_is_employee`) — gist cộng đồng, CHƯA KIỂM CHỨNG độc lập (B §9 + B CHƯA XÁC MINH #17; §5.9).
17. Phía personal agent không có REST API công khai chính thức của Meta — là phủ định có nguồn từ FAQ bên thứ ba tự nói rõ, chưa có xác nhận chính thức từ Meta (B §10; §5.10).
18. Chi tiết từng thao tác / quyền / tham số của từng connector — A chỉ đọc phần mở đầu `CONNECTOR.md` (cắt 280 ký tự); cần đọc toàn văn file gốc từng connector (A §9 #10; §5.2/§5.3).
19. Số directory công khai ~37–40 (cuối 09/2026, nguồn thứ cấp) — đã cũ, CHƯA XÁC MINH lại (B §5; §5.2).

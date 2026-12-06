# 2026-12-06 — B: platform.muse.ai/docs — Lượt 1 (browser, BLOCKED) + Lượt 2 (web search)

- **Ngày:** 2026-12-06
- **URL đích:** https://platform.muse.ai/docs
- **Trạng thái chung:** đường browser đã đóng 12:09 theo quyết định của user; lượt 2 bằng web search + đọc text qua search index đã chạy 12:10 +07. **Không trang platform.muse.ai nào được đọc trọn vẹn bằng `browser.open`.**

---

## Lượt 1 — Muse for Chrome (11:24–12:09 +07): BLOCKED, rồi bế tắc ở cửa Ẩn danh

- **Ngày:** 2026-12-06, 11:24 +07 (chạy < 1 phút, đo bởi runtime)
- **URL đích:** https://platform.muse.ai/docs
- **Browser:** Muse for Chrome (Chrome extension on Linux B — theo đúng yêu cầu của user và R1 trong `~/AGENTS.md`)
- **Kết quả:** BLOCKED — không đọc được bất kỳ nội dung nào của trang docs.

### Đã xảy ra gì (kiểm chứng trong browser, 3 lần thử)

- Tab t1, t2, t3 đều chỉ hiện trang lỗi của Chrome, không hiện trang docs.
- Tiêu đề trang: "platform.muse.ai is blocked"
- Nội dung trang: "This page has been blocked by an extension" / "Try disabling your extensions."
- Mã lỗi: ERR_BLOCKED_BY_CLIENT
- URL hiện trong browser: chrome-error://chromewebdata/
- Load lại (t1) và điều hướng lại (t2) đều cho kết quả chặn giống hệt. Không sidebar, không navigation, không nội dung docs nào từng hiện lên.

Đây là chặn bởi extension / chính sách của browser này, KHÔNG phải tường đăng nhập, paywall hay CAPTCHA. Browser task đã không đăng nhập, không trả tiền, không đổi setting, không dùng proxy / reader / cache / mirror — đúng luật của task. Không bịa nội dung docs.

### Cập nhật 11:46 +07 — ảnh chụp từ user (2 ảnh)

- `chrome://policy`: **"No policies set"** ở cả 3 mục (Chrome Policies, Policy Precedence, Extension Install Policies) → loại trừ giả thuyết chặn bởi policy tổ chức.
- `chrome://extensions/?id=jnakhhjmpmoohbjgfccbcfoifnmbdjd` (extension Muse, version 2.1.30, 8.0 MB): mục Site access "Automatically allow access on the following sites" bật, danh sách gồm `https://agent.meta.ai/*`, `https://hatch.club/*`, `https://hatch.ecto1.ai/*`, `https://hatch.meta.ai/*`, `https://muse.ai/*`, `https://production.museai.com/*` — **KHÔNG có `platform.muse.ai`** — và các toggle từng site trong ảnh đều đang tắt. Nghi phạm số 1 lúc đó: extension Muse không có quyền truy cập tự động trên `platform.muse.ai`. Chưa xác minh được chắc chắn đây có phải extension đã chặn request không (trang lỗi không nêu tên extension), và danh sách extension đầy đủ của user chưa được kiểm tra (có thể còn extension chặn quảng cáo / bảo mật khác).
- Hướng sửa đã đề xuất cho user: thêm `https://platform.muse.ai/*` vào danh sách site của extension Muse (ô "Add a new site" trên trang detail, hoặc bấm icon extension trên tab docs rồi chọn luôn cho phép trên trang này), rồi load lại; kiểm tra nhanh bằng cửa sổ Ẩn danh (extension này đang tắt ở ẩn danh theo ảnh) — mở được ở ẩn danh thì đúng là extension chặn.

### Cập nhật 12:00 +07 — test Ẩn danh PASS (ảnh chụp từ user)

- User mở `platform.muse.ai/docs` trong cửa sổ **Ẩn danh: trang MỞ ĐƯỢC**, hiển thị đầy đủ nội dung "Muse — Connector Guidelines" (mục "2. Example: Cedar Stays" với bảng Do/Don't, sidebar Getting started 01/02/03). **Kết luận: đúng là một extension ở chế độ thường chặn trang này; không phải lỗi mạng/DNS, không phải policy.**
- Banner trên cửa sổ Ẩn danh vẫn hiện `"Muse from Meta" started debugging this browser` — extension Muse vẫn gắn debugger vào phiên này mà trang vẫn mở được → củng cố kết luận nghiên cứu E: **extension Muse KHÔNG phải thủ phạm chặn trực tiếp**; thủ phạm là một extension khác chỉ bật ở chế độ thường (chưa xác định được cụ thể).
- Hành động tiếp theo 12:00: chạy lại cùng browser task cũ (`browser-task:ad6a7f53-…`) trên Muse for Chrome, kèm lưu ý: trang mở được ở Ẩn danh; nếu tab thường vẫn bị chặn thì thử load docs trong cửa sổ Ẩn danh.
- 12:01: task báo lại — tab thường vẫn bị chặn (t4, t5), không tự mở được cửa sổ Ẩn danh từ bên trong (Ctrl+Shift+N không hiện cửa sổ mới), không vào được trang chrome://. Task hỏi user tự mở cửa sổ Ẩn danh rồi bàn giao lại. 12:01 user xác nhận làm tiếp ("OK, làm tiếp task cho project MuseAI workspace") — đã trả lời task (question_3bff064ae1184c19): cửa sổ Ẩn danh đã mở sẵn trang docs, tiếp tục nghiên cứu read-only trong đó.
- 12:02: task báo tiếp — cửa sổ của nó chỉ thấy tab t4, t5, t6 (đều bị chặn), Ctrl+Shift+N / Alt+Tab không chuyển được sang cửa sổ Ẩn danh của user; hỏi user chọn cách 1 (kéo tab docs vào cửa sổ "TimAI Working...") hoặc cách 2 (tắt extension chặn trong cửa sổ đó). 12:09 user đổi hướng: **"tự dùng websearch tìm hiểu museAI docs"** — dừng đường browser task, chuyển sang nghiên cứu bằng web search + đọc text trang. Task browser đã đóng 12:09 (câu hỏi question_9a37d1bfa20c739b không còn cần trả lời).

---

## Lượt 2 — web search (12:10 +07): phương pháp và giới hạn

- **Phương pháp:** chỉ dùng `browser.search` (11 truy vấn) và 1 lần `browser.open` thử URL gốc. **Không dùng `browser.browse` / live browser, không đăng nhập, không trả phí, không đổi setting.**
- **`browser.open` https://platform.muse.ai/docs lúc 12:10: THẤT BẠI** — lỗi `control_plane_destination_blocked`, không thử lại theo hướng dẫn của hệ thống (không lặp lại request bị chặn, kể cả đổi argument hay qua tool khác). Vì vậy **không trang platform.muse.ai nào được đọc trọn vẹn bằng `browser.open` trong lượt này.**
- **Nguồn dùng được:** search index. Truy vấn `"Cedar Stays" Muse connector guidelines platform.muse.ai` và `"platform.muse.ai/docs" Muse Connector Guidelines` đều trả về **chính trang gốc platform.muse.ai/docs** (crawl cách đây 2 ngày, tức ~04/12/2026) với phần lớn nội dung các mục 1–4. Truy vấn `site:platform.muse.ai` trả **0 kết quả** — công cụ search không lập chỉ mục domain này theo toán tử site:.
- **Nhãn nguồn dùng trong file này (không trộn lẫn):**
  - `SNIPPET-TRANG-GỐC` — đoạn text của chính trang platform.muse.ai/docs do search index trả về (trang thật, nhưng chỉ là phần index, không phải toàn văn đã đọc).
  - `NGUỒN-THỨ-CẤP` — bài viết / hướng dẫn của bên thứ ba, có ghi ngày đọc / ngày đăng; có thể cũ, không dùng để khẳng định giá, tính năng mới hay trạng thái hiện tại.
  - `CHƯA XÁC MINH` — không có nguồn nào.

## Đính chính quan trọng: platform.muse.ai/docs KHÔNG phải tài liệu hướng dẫn dùng Muse

Bằng chứng (snippet trang gốc + nhiều nguồn thứ cấp độc lập, khớp nhau): **platform.muse.ai là Muse Connector Platform — cổng developer để bên thứ ba nộp connector (API hoặc MCP server) cho Muse (personal agent tại muse.ai). Trang /docs chính là "Muse — Connector Guidelines — Meta", tài liệu dành cho nhà phát triển nộp connector, không phải sổ tay người dùng Muse.**

- Tagline của platform (Stacktree, nộp form 19/09/2026): "Meet your users where they are with Muse Connector Platform." — https://stacktr.ee/blog/muse-connector-platform
- "Meta's public material on Muse for developers is a landing page, a guidelines page and the terms, and the submission form needs a Meta login." (9io.ai, đọc 24/10/2026) — https://9io.ai/blog/meta-muse-connectors
- Vì vậy các mục 2, 3, 6, 7, 8, 11–16 trong danh sách 18 mục ban đầu **không nằm trong docs site này** — chúng là chủ đề của app người dùng (Help Center, `~/docs/` nội bộ), không phải của platform.muse.ai/docs. Việc này thay đổi phạm vi của luồng B: B chỉ phủ được phần connector-platform; phần app người dùng phải lấy từ luồng C (docs nội bộ) và Help Center, không ép vào B.

---

## Kết quả theo 18 mục (ngày tra cứu: 2026-12-06)

### 1. Sitemap / danh sách section và trang của docs — `SNIPPET-TRANG-GỐC` (một phần)

- **Trang duy nhất được search index trả về: https://platform.muse.ai/docs — "Muse — Connector Guidelines — Meta".** Không tìm thấy trang con nào khác của platform.muse.ai qua search (toán tử `site:platform.muse.ai` = 0 kết quả; các truy vấn tên chủ đề khác không trả về URL platform.muse.ai nào ngoài /docs).
- Nội dung trang /docs gồm 6 mục (theo snippet): 1. Core requirements (1.1 Complete the task, 1.2 Add value beyond the browser) · 2. Example: Cedar Stays · 3. Tool permissions (3.1 Offer read-only account access, 3.2 How tools are classified, 3.3 Permission choices, 3.4 Respect the scope of approval) · 4. Trust and integrity (4.1 Comply with our terms, 4.2 Ask for only required data…) · 5. Submit through the Muse Connector Platform · 6. Review process.
- Gợi ý từ ảnh chụp Ẩn danh của user lúc 12:00: trang có sidebar "Getting started" với các mục đánh số 01 / 02 / 03 (tiêu đề đầy đủ không đọc được trong ảnh) — **CHƯA XÁC MINH** tiêu đề chính xác của 3 mục này.
- Kết luận: **không lập được sitemap đầy đủ** — chỉ xác nhận được 1 trang. Có thể docs site chỉ có trang guidelines này + trang terms/policies + form nộp (cần đăng nhập) — **CHƯA XÁC MINH**.

### 2. Tổng quan sản phẩm / MuseAI là gì — `CHƯA XÁC MINH` (chỉ có tagline)

- Không có trang tổng quan nào của platform.muse.ai trong search index. Tagline duy nhất: "Meet your users where they are with Muse Connector Platform" (Stacktree).
- Thông tin nền từ nguồn thứ cấp (không phải platform docs): Muse là personal AI agent của Meta, ra mắt 08/09/2026, tại muse.ai, chạy trên Muse Spark, mỗi user có một Muse Secure VM riêng (nhiều nguồn khớp nhau: techsifted, myclaw.ai, aiagentslist.io — xem mục 7 và 17). **Đây là mô tả app người dùng, không phải nội dung platform docs.**

### 3. Kiến trúc / cách hoạt động — `CHƯA XÁC MINH`

- Không có nội dung kiến trúc nào trong trang guidelines (trang này chỉ quy định connector phải làm gì, không mô tả kiến trúc Muse). Không tìm thấy trang kiến trúc nào trên platform.muse.ai qua search.

### 4. Skills (hệ thống và custom) — `NGUỒN-THỨ-CẤP` (phủ định chính thức, không phải platform docs)

- Platform docs không có mục skills. Về app người dùng, Meta nói (được 2 nguồn thứ cấp độc lập trích dẫn, khớp nhau): **"Skills are developed by Meta and are already part of Muse"** — tức skills là khả năng tích hợp sẵn do Meta viết; **không có nút upload / cài skill chính thức trong app Muse cho người dùng** (tính đến 10/2026). Nguồn: https://openaimaster.com/how-to-create-custom-muse-skills/ ; https://metaflow.life/blog/how-to-create-meta-muse-skills
- Cách làm việc cộng đồng ghi nhận (không chính thức): dán file SKILL.md vào chat để Muse dùng, hoặc nhờ Muse viết skill từ một task đã xong; và dùng Goals / memory / Custom Connector để mô phỏng hành vi skill. **Không phải cơ chế cài đặt chính thức.**
- ⚠️ **Không nhầm với Muse Code** (coding agent CLI, sản phẩm khác): Muse Code có skills dạng thư mục `SKILL.md` với YAML frontmatter, 4 nguồn (built-in / user / project / plugin), kiểm tra bằng `muse skills validate`, gọi bằng `/<skill-id>` — nguồn: https://meta-models.github.io/muse-code-sdk/next/guides/extend/skills/ và https://dev.meta.ai/docs/cookbook/bundled-skills (các skill built-in `/plan`, `/grilling`, `/grill-with-docs`, `/taste`). Cơ chế này **không áp dụng cho app Muse cá nhân**.

### 5. Connectors (hệ thống và custom) — `SNIPPET-TRANG-GỐC` (nội dung chính của trang /docs)

**Đây là chủ đề duy nhất mà trang /docs phủ đầy đủ.** Nội dung theo snippet trang gốc (crawl ~04/12/2026), khớp với ảnh chụp Ẩn danh của user lúc 12:00:

- **§1.1 Complete the task:** "Muse should be able to finish all tasks your Connector starts, within Muse's approved tool scope." Nếu dịch vụ hỗ trợ booking / purchasing / scheduling thì Connector phải hoàn thành trọn vẹn: search, availability, pricing and terms, authorization, checkout (khi cần), confirmation; kèm status checks, changes, cancellations, returns, refunds (nơi sản phẩm có hỗ trợ). Đưa user ra ngoài để hoàn tất checkout thì "does not meet the completion requirement" (nguồn thứ cấp mcptower diễn giải đúng ý này).
- **§1.2 Add value beyond the browser:** Muse đã tự duyệt web được; Connector phải tốt hơn trải nghiệm browser nhờ thông tin tốt hơn, quyền truy cập tài khoản, thao tác đáng tin hơn, hoặc ít bước hơn. Chỉ bọc lại trang web công khai hoặc liệt kê link thì không đủ.
- **§2 Example: Cedar Stays** (dịch vụ giả tưởng — tìm / đặt / hủy phòng): request mẫu "Book a room for two in Portland, December 4–6, under $500 total, with free cancellation." Bảng Do / Don't theo từng bước: Search (trả phòng khớp ngày/khách/hủy miễn phí, không trả link generic), Price (hiện tổng tiền, tiền tệ, thuế, phí, thời điểm thanh toán, điều khoản hủy — không quảng cáo giá đêm rồi cộng phí ở checkout), Booking (đặt phòng đã duyệt, trả reservation ID đã xác nhận; tóm tắt trước rồi mới xin phép đặt — không gọi checkout link/cart hay coi request chờ xử lý là đã đặt), Failures (kiểm tra trạng thái booking gốc trước khi thử lại; chống đặt trùng / tính tiền trùng; báo lỗi + hướng xử lý rõ ràng — không thử lại mù hay nhận thành công khi chưa xác nhận), Follow-up (hỗ trợ xác nhận, kiểm tra trạng thái, đổi, hủy, hoàn tiền; hiện chi phí và xin phê duyệt — không đẩy user về website với các task đã hỗ trợ).
- **§3.2 Phân loại tool (review sẽ phân loại từng tool):** Read — chỉ lấy thông tin, không đổi dữ liệu / trạng thái tài khoản / quyền (vd: tìm availability, kiểm tra booking). Write — tạo / sửa / xóa dữ liệu, đổi quyền, hoặc hành động thay user (vd: lưu favorite, tạo reservation). Sensitive write — hành động không đảo ngược được hoặc hệ trọng (mua hàng, gửi email…). Tool nào vừa đọc vừa ghi thì xếp loại Write.
- **§3.3 Permission choices:** reads và writes từ platform Connector mặc định **Ask on first use**; user có thể chọn **Always allow** cho tool không nhạy cảm. Read: hỏi lần đầu, rồi hỏi mỗi lần trừ khi đã chọn Always allow (lựa chọn: Allow once · Always allow · Deny). Write, not sensitive: giống Read. Write, sensitive: hỏi **mọi lần** (chỉ Allow once · Deny, không có Always allow). Các prompt phê duyệt này được gọi là **human-in-the-loop (HITL)** checks.
- **§3.1:** khi dùng OAuth, nên cho user tùy chọn giới hạn quyền ở mức **Read Only** nếu có thể.
- **§3.4:** Respect the scope of approval (nội dung chi tiết không nằm trong snippet — **CHƯA XÁC MINH** nội dung mục này).
- **§4 Trust and integrity:** 4.1 tuân thủ Connector Platform Terms và Connector Platform Policies; 4.2 chỉ xin dữ liệu tối thiểu cần cho từng tool và chỉ dùng để cung cấp Connector. Nội dung tiếp theo của §4 (4.3 trở đi) không nằm trong snippet — **CHƯA XÁC MINH**. Nguồn thứ cấp bổ sung (mcptower, khớp với guidelines): không bán dữ liệu user, không dùng để train model, giá và kết quả phải chính xác, credentials không nằm trong prompt/log/URL, báo cáo sự cố bảo mật cho Meta trong 48 giờ; connector tài chính hiện chỉ được quyền đọc.
- **§5 Submit through the Muse Connector Platform:** nộp qua form gồm Connector overview (5.1), Business verification (5.2), Data processing questionnaire (5.3), integration credentials/docs, test account + demo (chi tiết xem mục 9–10).
- **§6 Review process:** 3 giai đoạn — risk assessment, tool review, end-to-end QA (xem mục 9–10). Nội dung chi tiết §6 không nằm trong snippet — **CHƯA XÁC MINH** ngoài tên 3 giai đoạn (tên 3 giai đoạn được nhiều nguồn thứ cấp độc lập xác nhận khớp).

**Danh sách connector hệ thống (directory) — `NGUỒN-THỨ-CẤP`, tính đến cuối 09/2026, có thể đã cũ:** tracker đếm khoảng 37–40 connector live (27 xác nhận + 13 từ một nguồn không chính thức), gồm: Meta apps (Facebook, Instagram, Threads, Messenger, Meta Catalog, Browser); email/lịch (Gmail, Google Calendar, Outlook, Google Contacts/Tasks, Calendly); docs (Google Docs/Drive/Sheets/Slides/Forms, Notion, Granola); tiền/shopping/du lịch (Plaid, Link by Stripe, Shopify, OpenTable, Ticketmaster, Duffel, Spotify, Printify); sức khỏe/nhà/thiết bị (Function Health, Withings, Peloton, Apple Health, Philips Hue, Tessie, Telegram, Android SMS); developer (Tailscale, Railway, Replit). Đã công bố nhưng chưa live khắp nơi (09/2026): 1Password, Shop Pay, PayPal, Expedia, Instacart, Walmart, Best Buy, GitHub, Box… Nguồn: https://shipwithmuse.live/blog/muse-connectors-guide ; https://www.superagnt.com/muse/connectors
- ⚠️ Con số này đo **directory công khai**, khác với 215 connector docs đếm được trong VM này (luồng A, 06/12/2026) — VM chứa cả connector docs nội bộ / custom / chưa public, không được đồng nhất hai con số.

### 6. Tools — `CHƯA XÁC MINH`

- Platform docs không có mục tools (theo nghĩa công cụ của VM/agent). Khái niệm gần nhất là "tool" của connector (§3.2, xem mục 5). Không có danh sách tools của Muse trên platform.muse.ai qua search.

### 7. VM (máy ảo / máy tính) — `CHƯA XÁC MINH` (chỉ có mô tả thứ cấp về app, không phải platform docs)

- Platform docs không đề cập VM. Mô tả thứ cấp về app (nhiều nguồn khớp nhau, không phải platform docs): mỗi user có một **Muse Secure VM** — máy tính Linux riêng trên cloud, có browser, file system, terminal và storage riêng, agent và credentials của connector sống trong đó, tách biệt với agent của user khác; **Sentinel** là agent riêng chạy cùng máy nhưng tách biệt ở tầng hệ thống, phải duyệt mọi traffic ra internet của Muse; credentials nằm ngoài runtime của agent (surrogate token). Nguồn: https://techsifted.com/reviews/meta-muse-review-2026/ ; https://myclaw.ai/blog/muse-ai ; https://www.aiagentslist.io/agents/meta-muse
- Confidential VM (mã hóa, Meta không đọc được dữ liệu VM) được mô tả là chỉ đang thử nghiệm với nhóm nhỏ tester đáng tin cậy — **NGUỒN-THỨ-CẤP, CHƯA XÁC MINH** độc lập.

### 8. Cài đặt custom skill — `NGUỒN-THỨ-CẤP` (phủ định chính thức; không có trong platform docs)

- Như mục 4: **không có cơ chế cài custom skill chính thức trong app Muse** (Meta: skills do Meta phát triển và đã có sẵn trong Muse). Platform docs không hướng dẫn cài custom skill — vì platform chỉ làm về connector.
- Cách cộng đồng dùng để mô phỏng skill (Goals, memory, Custom Connector, khối hướng dẫn có cấu trúc) xem mục 4. Không có "custom skill setup" nào trong platform docs để ghi vào spec.

### 9. Cài đặt custom connector — `SNIPPET-TRANG-GỐC` (một phần) + `NGUỒN-THỨ-CẤP`

**Phân biệt hai loại (nguồn thứ cấp, nhiều nguồn khớp nhau):**
- **Directory connector (public):** doanh nghiệp nộp tại muse.ai/platform (hoặc platform.muse.ai), Meta review 3 giai đoạn rồi mới niêm yết. Xem quy trình nộp ở dưới.
- **Custom connector (private):** user nhờ Muse tự viết cho một dịch vụ chưa có trong danh sách, từ API / MCP server / CLI; **Meta không review** ("Meta doesn't review custom connectors or how they use your information, so grant access with caution"). Cách làm theo các hướng dẫn (nguồn thứ cấp, khớp nhau): hỏi Muse trong chat → đưa 4 thông tin (tên, transport, URL, cách đăng nhập) → OAuth (hoàn tất đăng nhập Muse mở ra) hoặc API key (dán vào secure credential prompt, không dán vào chat) → liệt kê tools → thử 1 lệnh read-only → đặt approval policy (read-only / hỏi từng action / cho phép). Nguồn: https://www.superagnt.com/muse/custom-connector ; https://shipwithmuse.live/blog/muse-connectors-guide ; https://www.joekarlsson.com/blog/connect-business-apps-meta-muse/
- **Quy trình nộp directory connector (SNIPPET §5–§6 + NGUỒN-THỨ-CẤP chi tiết):** form 3 bước tại muse.ai/platform — 1. Overview (tên connector, công ty/developer, website sản phẩm, example prompts, icon 512×512 PNG/SVG, payments — Meta hợp tác Stripe, thanh toán qua Link) · 2. Technical specs (chọn connection type: Raw API — API base URL + optional OpenAPI spec URL + docs — hoặc Existing MCP — hosted MCP endpoint URL + docs; auth: API keys, OAuth with PKCE, Other) · 3. Review (đọc lại toàn bộ, 3 xác nhận: có quyền nộp, nộp không đảm bảo duyệt, đồng ý Connector Terms).
- **Ba việc phải xong trước khi review bắt đầu (portal, quan sát 11/2026 — NGUỒN-THỨ-CẤP):** (a) Business verification qua Persona (KYB công ty vận hành API; portal 11/2026 không thấy đường cho cá nhân); (b) Data processing questionnaire 7 trang (dữ liệu truy cập và lý do, bảo vệ, chia sẻ, lưu trữ, xóa; kết thúc bằng security attestations); (c) Technical details + chứng minh quyền kiểm soát server: file text tại `https://<MCP host>/.well-known/muse-challenge/<64-hex token>`, HTTPS 200, không đăng nhập, không redirect, trong 7 ngày. Nguồn: https://www.apitracker.io/guides/meta-muse-connector-submission ; https://jwatte.com/blog/meta-muse-website-compatibility/
- **Review 3 giai đoạn:** risk assessment → tool review → end-to-end QA (kiểm thử thủ công, test trên dịch vụ thật, không phải package upload). **Không công bố thời gian review**; người nộp sớm được báo là tính bằng tuần, không phải ngày; đến 23/09/2026 Meta nhận hơn 1.500 đơn trong chưa đầy 1 tuần. Nguồn: https://allcleardigital.com/blog/meta-muse-connector-submission-guide ; https://mcptower.com/blog/submit-connector-to-muse
- **Luồng deep link cộng đồng (NGUỒN-THỨ-CẤP, không chính thức — ghi để tham khảo, không phải docs):** flow custom connector bị chặn sau flag nội bộ `voyager_is_employee`, nhưng route tĩnh `https://muse.ai/connect/api-key?service=<SERVICE_NAME>&spec=<BASE64URL_JSON>` vẫn mở được khi đã đăng nhập muse.ai; `spec` là credential descriptor (version 1, `credential.name` phải bắt đầu `custom.`, domains, đúng 1 credential; cấm các tên field `client_secret`, `access_token`, `password`…); có luồng anh em `/connect/oauth` cho OAuth. **Không phải MCP, không biến endpoint thành tool** (spec không phải OpenAPI). Nguồn: https://gist.github.com/Hormold/2b3343a1338eb31d3a8e7abc46f57d72 — ghi lại đúng nội dung gist, chưa kiểm chứng độc lập.

### 10. API và authentication — `NGUỒN-THỨ-CẤP` (phía connector) + `CHƯA XÁC MINH` (phía personal agent)

- **Phía connector (nộp directory):** connection type Raw API hoặc Existing MCP (hosted endpoint, HTTPS, publicly reachable, không IP allowlist); auth: API key, OAuth với PKCE, hoặc Other; phải có docs công khai ở URL ổn định; JSON lỗi phải trả đúng mã JSON-RPC (vd: bad JSON → `-32700`, không trả trang HTML); `/.well-known/oauth-authorization-server` không phục vụ thì phải trả 404 thật. Nguồn: https://allcleardigital.com/blog/meta-muse-connector-submission-guide ; https://mcptower.com/blog/submit-connector-to-muse
- **MCP revision / transport / token lifetime / fee / thời gian review: Meta không công bố** (9io.ai, 24/10/2026): "Meta's public pages name no MCP revision, transport, token lifetime, fee or review time." — https://9io.ai/blog/meta-muse-connectors
- **Phía personal agent: không có REST API công khai chính thức của Meta cho app Muse** — FAQ của bên thứ ba (suncodevn) tự nói rõ: "Muse AI gốc từ Meta hiện chỉ cung cấp giao diện người dùng web và ứng dụng tiêu dùng cá nhân, chưa hỗ trợ RESTful API cho nhà phát triển bên thứ ba." Gateway của họ (museai.suncodevn.com, endpoint `/api/v1/chat`, `/api/v1/generate-image`, `/api/v1/video/generate`, auth `Authorization: Bearer`) là sản phẩm **bên thứ ba, reverse-engineer Noise protocol, KHÔNG phải của Meta** — không dùng làm nguồn cho spec Meta. Nguồn: https://museai.suncodevn.com/docs ; https://github.com/suncodevn/muse-ai-api/blob/HEAD/README.md
- **Muse Code (sản phẩm khác) có auth riêng:** browser sign-in hoặc API key (`META_API_KEY`, `muse auth set`, `/login`, `muse logout`); billing theo token — nguồn mirror: https://www.musemuse.dev/docs/muse-code/auth (mirror của dev.meta.ai, sync 30/10/2026). Không áp dụng cho app Muse cá nhân.

### 11. Browser và mobile app — `NGUỒN-THỨ-CẤP` (mirror docs nội bộ, không phải platform docs)

- Platform docs không có mục này (chỉ nhắc "For background on Muse's browser, see the Muse Help Center" trong §1.2).
- Mirror cộng đồng của docs nội bộ (github win4r/MuseAI-Skills, file client-surfaces.md — bản sao docs `~/docs/`, không phải nguồn chính thức): user dùng Muse trên iOS, Android, web, Mac app; các tab Chat, Feed, Ideas, Goals, Library có trên mọi bề mặt; web trả lời trực tiếp URL /artifacts; Mac app hiển thị web app trong cửa sổ Mac + ghép Mac làm thiết bị; Muse ra mắt 08/09/2026, có ở Mỹ và Canada; Settings > Redeem token nhận invite code trong 48h đầu (VM thường; confidential VM không có mục này). Nguồn: https://github.com/win4r/MuseAI-Skills/blob/main/home/hatch/docs/client-surfaces.md
- **CHƯA XÁC MINH từ platform docs:** mọi chi tiết bề mặt client đều không nằm trong platform docs.

### 12. Feed / Ideas / artifacts / Spaces — `NGUỒN-THỨ-CẤP` (mô tả app, không phải platform docs)

- Platform docs không có mục này.
- Mô tả thứ cấp đã kiểm thử trên tài khoản thật (metamuseai.site, test 05/10/2026): **Goals** — việc Muse tiếp tục làm nền (daily checks, price watches); tạo bằng chat hoặc chọn category; tab Goals có danh sách Tracking + "Create a goal" 7 categories; goal dùng weekly allowance. **Feed** — briefing cá nhân từ "Your feed prompt" (sửa bằng Edit → Generate); mỗi item có tiêu đề, tóm tắt ngắn, thời gian, heart, nút Discuss; nội dung trộn tin tức + dữ liệu từ tài khoản đã nối (vd: email follow-up). **Ideas** — gợi ý Muse nghĩ có thể giúp; mỗi ý có "Let's do it", "More like this", "Not interested". Cả ba cá nhân hóa từ chat và app đã nối. Nguồn: https://metamuseai.site/muse/goals-feed-ideas/
- Hướng dẫn người dùng (Brenda, 09/2026, file PDF): Feed = báo cá nhân Muse viết theo brief; Ideas = gợi ý nó có thể build (tracker, plan, routine); Goals = outcome dài hơi. Nguồn: https://cdn.beacons.ai/user_content/drABCBAQxsQuT8n5ZLEqT8GBXGm2/store_files/2077d5bc-ab5b-424a-8cec-65354aa460ec__a29a5f57-bf9c-47d8-93bf-4e817b023c90.pdf?t=1790791951268
- **Artifacts / Spaces: CHƯA XÁC MINH từ nguồn nào trong lượt này** — không có nguồn nào trong 11 truy vấn mô tả cơ chế artifacts/Spaces trên platform docs; chỉ có ghi chú nội bộ luồng C (`~/docs/spaces.md`, 04/12/2026) nói Space = web artifact. Không lấy từ platform docs.

### 13. Scheduling (cron / hooks) — `NGUỒN-THỨ-CẤP` (mô tả app, không phải platform docs)

- Platform docs không có mục scheduling. Mô tả thứ cấp (moderncreator.app, 20/10/2026): scheduling biến một prompt một lần thành tự động hóa — vd: báo cáo buổi sáng 7:30 chạy mỗi ngày không cần hỏi lại; có thể đặt kiểm tra định kỳ (vd: mỗi 3 ngày kiểm tra deal) và chỉ báo khi có kết quả. Nguồn: https://moderncreator.app/2026-10-20-paul-j-lipsky-meta-muse-7-use-cases-that-automate-your-life
- **Cron / hooks / cơ chế kỹ thuật bên trong: CHƯA XÁC MINH** — không nguồn nào trong lượt này mô tả cron/hooks của Muse; phần này thuộc luồng A (kiểm kê VM: 43 schedules) và luồng C.

### 14. Goals và tracking — `NGUỒN-THỨ-CẤP` (mô tả app, không phải platform docs)

- Xem mục 12: Goals tab có Tracking list, mỗi goal có checkbox, tiêu đề, dòng trạng thái live (vd: "Watch scheduled — checking … every 2 hours"); tạo goal bằng chat hoặc 7 categories; xóa từ menu ba chấm; dùng tốt nhất cho việc theo dõi / lặp lại (price drops, ticket sales, deadline, weekly report); goal dùng weekly allowance; tab Goals từng load chậm (~25 giây) trong test 05/10/2026. Nguồn: https://metamuseai.site/muse/goals-feed-ideas/
- **Cơ chế goal / tracking phía server: CHƯA XÁC MINH** — không nguồn nào mô tả.

### 15. Memory — `CHƯA XÁC MINH`

- Platform docs không có mục memory. Nguồn thứ cấp chỉ có một câu ở mức tuyên bố launch: Muse "remembers what matters to a person, so it can make suggestions unprompted" (Meta launch messaging, trích trong metamuseai.site) — không có mô tả cơ chế memory, phạm vi nhớ, hay cách xóa. **Không đủ để ghi thành nội dung spec.** Phần memory phải lấy từ luồng C (`~/docs/` nội bộ).

### 16. Voice — `CHƯA XÁC MINH`

- Không tìm thấy nội dung voice nào trong platform docs hay trong 11 truy vấn search của lượt này (chỉ có một câu thứ cấp: briefing có thể xuất thành file voice để nghe — moderncreator.app — nhưng đó là tính năng app, không có chi tiết). **Không có gì để ghi.**

### 17. Payments / pricing / subscription — `NGUỒN-THỨ-CẤP` (không phải platform docs; platform không công bố phí)

- **Phía platform (developer): "no pricing, no revenue share"** — không có giá hay chia doanh thu nào được công bố trên trang public của platform (Stacktree 19/09/2026; 9io.ai 24/10/2026: "no developer docs, no pricing, no revenue share, no stated review time"). **Phí nộp / phí niêm yết connector: CHƯA XÁC MINH** (không nguồn nào nêu có phí hay miễn phí).
- **Phía consumer (app Muse, nguồn thứ cấp, kiểm chứng chéo 3 nguồn khớp nhau, nhưng giá có thể đổi — lấy từ muse.ai, không phải platform docs):** Free $0 (có giới hạn dùng); **Power $20/tháng — 500M tokens/tuần**; **Maximum $100/tháng — 3B tokens/tuần**; chỉ trả theo tháng, không có gói năm; free allowance chính xác không công bố công khai, dựa vào meter trong app. Nguồn: https://techsifted.com/reviews/meta-muse-review-2026/ ; https://toolradar.com/tools/meta-muse (giá kiểm tra 30/09/2026 từ muse.ai) ; https://www.aiagentslist.io/agents/meta-muse ; https://myclaw.ai/blog/muse-ai
- Lưu ý riêng cho tài khoản của user (đo trong luồng Muse Mail 06/12/2026, không phải từ platform docs): user hiện **không có subscription** (free), đã dùng 100% free weekly limit, reset 08/12 11:59 +07. Con số này lấy từ `subscription-status` trong phiên, không lấy từ search.
- **Wonder / Wonder Full: NGUỒN-THỨ-CẤP, CHƯA XÁC MINH ngày rollout consumer** — hai model frontier công bố 12/10/2026; Wonder Full hiện có cho subscriber Muse Code (Power $50/tháng / Maximum $200/tháng, theo techsifted); consumer rollout chưa có ngày công bố (tính đến 11/2026).

### 18. Security và privacy / data handling — `SNIPPET-TRANG-GỐC` (một phần) + `NGUỒN-THỨ-CẤP`

- **Từ trang guidelines (§4, snippet trang gốc):** tuân thủ Connector Platform Terms + Policies; chỉ xin dữ liệu tối thiểu cho từng tool; chỉ dùng dữ liệu để cung cấp Connector. Phần còn lại của §4 không nằm trong snippet — **CHƯA XÁC MINH** toàn văn.
- **Bổ sung từ nguồn thứ cấp (khớp với guidelines):** không bán dữ liệu user, không dùng để train model, giá/kết quả chính xác, credentials không nằm trong prompt/log/URL, báo cáo sự cố bảo mật cho Meta trong 48 giờ; connector tài chính chỉ được quyền đọc (mcptower). Xem mục 5.
- **Phía consumer (nguồn thứ cấp, không phải platform docs):** Muse Secure VM riêng từng user; Sentinel duyệt mọi traffic ra internet; one-time-use cards che số thẻ thật khi checkout; Meta nói Muse không thấy password / payment details (credentials vào secure storage, agent chỉ nhận surrogate token); phê duyệt trước mọi hành động nhạy cảm (gửi mail, mua hàng); có audit trail; training opt-out thủ công (mặc định bật training — theo techsifted, cần kiểm chứng lại từ Help Center); bounty tới $300K cho VM escape (techsifted — **CHƯA XÁC MINH** độc lập). Nguồn: https://techsifted.com/reviews/meta-muse-review-2026/ ; https://myclaw.ai/blog/muse-ai ; https://www.aiagentslist.io/agents/meta-muse
- **Amazon chặn Muse mua hàng trên Amazon.com từ 09/2026** (techsifted — nguồn thứ cấp). **CHƯA XÁC MINH** độc lập.

---

## Những gì KHÔNG được nhầm (các "Muse" khác lọt vào kết quả search)

Search trả về nhiều sản phẩm khác tên Muse — **không phải Meta Muse, không dùng làm nguồn cho spec**:

| Sản phẩm trong kết quả search | Đây là gì | Vì sao loại |
|---|---|---|
| museai.suncodevn.com ("Muse AI Studio" / "Muse AI API Gateway") | Gateway bên thứ ba (Việt Nam), reverse-engineer Noise protocol của Muse để bán REST API (`/api/v1/chat`, `/api/v1/generate-image`, `/api/v1/video/generate`, trả phí theo request) | Không phải của Meta; FAQ của chính họ nói Meta chưa có REST API cho dev bên thứ ba |
| musehub.ai ("MuseHub") | Nền tảng versioning/state riêng (content-addressed objects, snapshot, Ed25519, MSign auth) | Dự án khác, không liên quan Meta |
| ai696.cc ("MuseAI" Open API) | Nền tảng tạo ảnh/video AI có API riêng (key `mk_…`, 120 req/phút) | Sản phẩm khác, không liên quan Meta |
| Muse Code (dev.meta.ai, musemuse.dev mirror) | Coding agent CLI của Meta (terminal, `muse` binary, skills SKILL.md, MCP `mcp_servers`, `META_API_KEY`) | Cùng hãng Meta nhưng **sản phẩm khác** app Muse cá nhân; chỉ dùng khi nói rõ là Muse Code |
| win4r/MuseAI-Skills (GitHub) | Mirror cộng đồng của docs nội bộ `~/docs/` | Chỉ là bản sao, không phải nguồn chính thức |

## Tổng kết lượt 2 (12:10 +07)

- **Sitemap đầy đủ: KHÔNG lấy được** — search index chỉ trả về đúng 1 trang platform.muse.ai (`/docs`, Connector Guidelines); `site:platform.muse.ai` = 0 kết quả; `browser.open` trang gốc bị chặn ở tầng control plane (`control_plane_destination_blocked`) và không thử lại.
- **Phủ 18 mục: 5 mục có nội dung từ snippet trang gốc** (1 sitemap — một phần; 5 connectors; 9 custom connector — một phần; 10 API/auth — một phần qua §5; 18 security — một phần qua §4). **7 mục chỉ có nguồn thứ cấp** (4 skills, 8 custom skill, 11 browser/mobile app, 12 Feed/Ideas, 13 scheduling, 14 goals, 17 pricing). **6 mục CHƯA XÁC MINH hoàn toàn** (2 tổng quan, 3 kiến trúc, 6 tools, 7 VM, 15 memory, 16 voice) — trong đó 2/3/6/7/15/16 là chủ đề **không thuộc platform docs** (platform chỉ làm về connector), nên việc chưa xác minh được chúng ở đây là đúng bản chất, không phải thiếu sót của lượt search; cần lấy từ luồng C / Help Center thay vì ép vào B.
- **Phát hiện lớn nhất của lượt 2:** giả định ban đầu "platform.muse.ai/docs là tài liệu tổng quan về Muse AI" là **sai** — đây là cổng developer (Connector Platform) với đúng 1 trang guidelines công khai được index. Spec đầy đủ (bước D) phải ghi rõ giới hạn này: phần connector-platform lấy từ B; phần app người dùng (skills, tools, VM, Feed/Ideas/goals/memory/voice, pricing, security) lấy từ luồng A + C, không gán cho platform docs.

## CHƯA XÁC MINH (cập nhật sau lượt 2 — chỉ liệt kê những gì vẫn chưa có nguồn)

1. Sitemap đầy đủ của platform.muse.ai (chỉ xác nhận 1 trang /docs; sidebar Getting started 01/02/03 trong ảnh user chưa đọc được tiêu đề).
2. Toàn văn trang /docs (chỉ có snippet search các mục 1–4; nội dung §3.4, §4 phần sau, §5 chi tiết, §6 chi tiết chưa đọc được).
3. Tổng quan platform (landing page) — chỉ có tagline.
4. Kiến trúc Muse / cách hoạt động (không có trong platform docs).
5. Tools của Muse (không có trong platform docs).
6. VM — kiến trúc chi tiết (chỉ có mô tả thứ cấp về Secure VM + Sentinel; Confidential VM chưa xác minh độc lập).
7. Memory — cơ chế, phạm vi, cách xóa (không có trong platform docs).
8. Voice (không có nguồn nào trong lượt này).
9. Artifacts / Spaces trên platform docs (không có; chỉ có ghi chú nội bộ luồng C).
10. Cron / hooks — cơ chế kỹ thuật (không có nguồn nào mô tả).
11. Goals — cơ chế phía server (chỉ có mô tả giao diện tab).
12. Phí nộp / phí niêm yết connector trên platform (platform không công bố).
13. Giá consumer ($20/$100, 500M/3B tokens/tuần) — nguồn thứ cấp, có thể đổi; cần đối chiếu muse.ai lúc viết spec.
14. Wonder / Wonder Full — ngày rollout cho consumer (chưa công bố).
15. Bounty $300K cho VM escape; Amazon chặn Muse mua hàng (nguồn thứ cấp đơn lẻ, chưa xác minh độc lập).
16. Training opt-out mặc định bật (techsifted nói vậy; cần kiểm chứng Help Center).
17. Luồng deep link custom connector (`/connect/api-key`, flag `voyager_is_employee`) — gist cộng đồng, chưa kiểm chứng độc lập.
18. Thủ phạm extension nào chặn platform.muse.ai ở tab thường (nghiên cứu E kết luận extension Muse không phải thủ phạm trực tiếp; extension cụ thể vẫn chưa xác định).
19. Có hay không các trang platform.muse.ai khác ngoài /docs (terms, policies, form nộp cần đăng nhập) — form nộp cần Meta login nên không đọc bằng search.

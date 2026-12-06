# 01 — Muse app: sự thật về sản phẩm (consumer, không phải CLI)

> Nguồn chính: `ai.meta.com/muse`, `about.fb.com/news/2026/09/introducing-muse-personal-ai-agent`, `muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse`, Meta Help Center, Reuters/heise 09–12/2026.

## 1. Sản phẩm là gì

**Muse = Meta's personal AI agent** — ra mắt **08/09/2026**. Nhận task thật (gửi email, đặt lịch, mua hàng, negotiate, nghiên cứu, theo dõi mục tiêu), làm việc nền sau khi đóng app, chủ động đề xuất, nhớ ngữ cảnh lâu dài. Chạy trên model **Muse Spark**. **KHÔNG phải** Muse Code CLI (product khác, dành cho dev — xem `_archive-v1-muse-code/`).

| Khía cạnh | Sự thật |
|---|---|
| Kênh dùng | iOS app · Android app · **web `muse.ai`** · **Mac app** (mid-Sep, có computer-use) · **WhatsApp** (message + voice mode) · **Chrome Extension** (side panel, browse bằng Chrome cá nhân của bạn) · AI glasses "coming soon" |
| Runtime | **Muse Secure VM**: VM Linux chuyên dụng do Meta host, **1 VM riêng cho 1 account**, persist, có browser đầy đủ, storage/CPU/RAM làm việc thật |
| Trong VM còn có | Biên dịch code agent viết, **develop custom skills**, **concurrent sub-agents + crons** [D — security blog] → Muse app cũng có fanout nền + lịch bên trong, chỉ là không mở API ra ngoài |
| Tuổi | **18+** (Meta Terms) |
| Training opt-out | Toggle **Data controls** trong Settings — người dùng chọn có cho dùng interactions train model không |

## 2. Kiến trúc bảo mật trong VM [D — muse.ai security blog, 09/2026]

```
Muse Secure VM (Meta cloud, 1 người = 1 VM, cách ly hoàn toàn)
├── Runtime cell (systemd-nspawn container)
│    ├── Hatch 1 daemon (agentic harness) — cell root ≠ host root
│    ├── Filesystem workspace + binaries + tools Muse chạy
│    ├── Filtered syscalls (no io_uring), limited caps (no CAP_SYS_PTRACE/NET_ADMIN)
│    └── Built-in connector CLIs CHỈ parse args → gửi typed args qua Unix socket
├── hatch-safety (NGOÀI cell): models + classifiers độc lập soi request/response
│    → phát hiện prompt injection; attacker trong cell không tắt được
├── privsep workers (NGOÀI cell): logic connector built-in chạy với privilege hẹp,
│    credential allowlist per worker (calendar worker không xin được email credential)
├── hatch-authd: credential storage (OAuth tokens nằm TRONG VM, không ở hạ tầng
│    tập trung Meta) + **credential surrogation** — agent chỉ thấy surrogate token,
│    Sentinel thay bằng credential thật tại network boundary → prompt injection
│    ép lộ secret = vô ích
├── Sentinel (NGOÀI cell): **duy nhất quyền cấp phép** connector actions + network egress
│    ├── Egress L4/L7: hostname, IP cuối, port, protocol, method, path, decoded request
│    ├── SSRF protection; tainted egress tracking (eBPF cgroup + LSM hooks):
│    │    process đọc user data → tainted → mất auto-allow, phải hỏi người
│    └── Approvals: dialog TRỰC TIẾP trong client (KHÔNG qua hội thoại với Muse)
│         grant types: one-time / session / task / time-bounded / perpetual
└── Postgres state DB (tách khỏi runtime cell + credential store)
```

Communication cell↔services: Unix domain sockets + SO_PEERCRED + peer ACLs (kernel-authenticated, least-privilege, không secret để steal).

**Giới hạn đã công bố**: kiến trúc VM hiện tại **không ngăn Meta truy cập dữ liệu** khi cần support/secure/operate service → **Muse Confidential VM** (toàn VM mã hoá, key chỉ người giữ — "not even Meta") dự kiến **cuối 2026** [D]. Trước khi Confidential VM ra: coi như Meta có thể đọc khi cần; dữ liệu nhạy cảm cá nhân/công ty cân nhắc kỹ.

## 3. Connectors [D — Help Center + press]

**Cách thêm**: Settings → Connectors → Connect, hoặc **nhờ Muse trong chat** ("Connect my Gmail"). Meta xây API + viết SKILLs riêng cho từng connector.

| Nhóm | Connectors (biết đến 11–12/2026) |
|---|---|
| Google | Gmail, Calendar, **Drive, Sheets, Docs, Slides**, Contacts, Tasks, Forms |
| Microsoft | Outlook Mail, Calendar, Contacts |
| Meta | Facebook, Instagram, Threads (tự động nếu cùng Accounts Center), Messenger |
| Work/Business | **Notion, GitHub, Dropbox, Box, Zoom, Canva, Asana, Slack, Stripe, QuickBooks (Intuit), Klaviyo, Lovable, Shopify, HighLevel, Figma** |
| Shopping/Dining/Events | Walmart, Best Buy, American Eagle, DICK'S, Fanatics, Gap, Michael Kors, Sephora, Ulta, Wayfair, Instacart, Ticketmaster, OpenTable; UK: M&S, Currys, Ocado, Trainline, Argos, Sainsbury's, ASOS, Jet2, easyJet, JD Sports; Canada: Loblaw; Expedia "coming soon" |
| Health/Finance | Apple Health, Peloton, Withings, Function Health, Healthfix, **Plaid** (bank/card) |
| Khác | Spotify, Todoist, Readwise, Runway, Carly (multi-account) |
| Payments | **Link by Stripe** (one-time-use card, che card thật; protection: damaged/lost, price drops, no-fee returns), Shop Pay, 1Password support; PayPal "coming soon" (UK) |

**Custom connectors**: service không có trong list → **nhờ Muse tự build** (nó viết client trên VM của nó) nếu service có API/CLI. Key nhập qua **secure credentials prompt** (vào Secure Credentials Store) — **không paste vào chat** (lịch sử chat). Meta **KHÔNG review** custom connectors → công ty tự review. Custom connector **không được privsep** như built-in, nhưng Sentinel vẫn áp.

**MCP**: 2 đường — (a) **Meta-reviewed MCP connectors** trong directory (dev submit, 3-stage review: risk assessment → tool review → end-to-end QA); (b) **custom MCP**: nhờ Muse viết client (Streamable HTTP hoặc stdio) — bên thứ 3 test xác nhận hoạt động; **server phải reachable từ Meta cloud**, không chỉ từ laptop cá nhân [T — tokenrip/Parallel test 10/2026].

**Giới hạn connector**: Gmail/Outlook connector ban đầu 1 account/provider — nay (10/2026) hỗ trợ **nhiều Gmail + nhiều calendar accounts**, label/unsubscribe/trash mail [T — usecarly update 29/09 + walkthrough 09/10]; **không có shared mailbox/helpdesk connector**. Calendar connector **push update tự động** khi lịch thay đổi. Email: Muse **không download toàn bộ inbox** trừ khi được yêu cầu.

## 4. Browser & computer use

- **Browser trong VM**: visible, cả người và Muse control được; Open browser / **Take control** (pause Muse, tự click, trả lại) / Stop task. Logins vào **Secure Credentials Store** — model không thấy password; password trên webpage bị xoá khỏi text trước khi Muse đọc.
- **Chrome Extension**: Muse trong side panel Chrome **bằng Chrome cá nhân của bạn** — dùng được mọi site đã login, không thấy saved passwords/history/settings; tabs Muse mở trong group riêng, chỉ action trong đó; pause bằng click page/Esc/kéo tab ra group. Activity attribution = bạn (Google account, ads…). Log out account không muốn cho Muse trước khi connect.
- **Mac app computer-use**: với permission, drive bất kỳ app nào trên Mac, làm tiếp khi bạn absence.
- **Site chống lại**: **Amazon chặn Muse** ("unauthorized AI agent" popup); **Target chặn automated checkout** (cho browse). Browser fallback = lớp mong manh nhất (site đổi là vỡ) [D/T].

## 5. Approvals, audit, memory

| Cơ chế | Chi tiết |
|---|---|
| Approval mặc định | Action quan trọng (gửi email, mua hàng, share info qua connector) = **hỏi trước**; allow once / always / deny; per-connector settings; **Web access default** trong Settings → Permissions |
| Approval dialog | Sentinel gửi **trực tiếp vào client UI** (dialog riêng, không phải tin nhắn trong chat với Muse) → không thể bị "nói chuyện" qua mặt trong hội thoại |
| Grant scopes | one-time / session / task / time-bounded / perpetual — Sentinel quyết loại grant nào được present, match chính xác scope |
| Audit trail | **Toàn bộ** action đã làm + sắp làm, xem được sau; revoke connector bất kỳ lúc nào |
| Memory | **Soul & Memory settings** trong app [T — walkthrough 10/2026]; memory là files inspect/edit/download được; **persist sau khi disconnect connector**; yêu cầu "forget" được |
| Goals/monitor | Goal → action plan → tự tiến triển; **monitor things you care about** + notify khi cần attention; ideas → "Let's do it" → toggle **recurring task** (VD: check giá mỗi tuần) [T] |

## 6. Pricing & availability

### Pricing [D — Help Center/Reuters/heise]

| Gói | Giá | Usage |
|---|---|---|
| Free | $0 | **Weekly usage limit** (~100M tokens/tuần — con số Zuckerberg, không phải Help Center) |
| **Power** | **$20/tháng** | ~500M tokens/tuần |
| **Maximum** | **$100/tháng** | ~3B tokens/tuần |
| Token top-up | mua 1 lần khi hết free limit | — |

- Subscribe **phải đang ở nước có Muse** (Help Center). Paid plans mua **usage capacity, không phải feature** (free cùng agent, ít quota hơn).
- India pricing report (Rs 1,799 / Rs 8,999) — unconfirmed [U].

### Availability (check 05/12/2026) [D/T]

| nước | từ khi |
|---|---|
| US | 08/09/2026 |
| Canada | 18/09/2026 |
| Japan | 23/10/2026 |
| **Singapore** | 27–28/10/2026 |
| Mexico | 05/11/2026 |
| Australia | 17/11/2026 |
| UK | 24/11/2026 |
| Brazil | 03/12/2026 |

- **Việt Nam: KHÔNG có** — không ngày công bố; trang đăng ký VN hiện "advance registration message", không dùng được (báo chí VN xác nhận 10/2026); App Store VN không có app. **Gate ở account layer** (web muse.ai load bình thường nhưng sign-in blocked).
- **Malaysia/Philippines/Indonesia/Thailand/Vietnam: no date** — icon Muse trong Instagram share menu **không** phải dấu hiệu sắp có.
- **VPN để bypass = vi phạm Meta Terms** [T — museaicodes] → rủi ro ban account + mất dữ liệu VM. **Không khuyến nghị, không thiết kế trên giả định này.**
- EU: EC 30/11/2026 nói Meta đã báo sẽ launch, không ngày.

## 7. Enterprise path [U]

Meta đã công bố **business unit mang Muse agent + Muse API + Muse Code đến businesses/developers** (kodemsecurity 10/2026) — tức sẽ có **API chính thức cho agent** nhúng vào hệ thống công ty. Chưa có ngày/điều kiện công khai → monitor; khi có, kiến trúc "shared place" trong [02] có thể thay bằng API bus chính thống.

## 8. Small Business mode

Định vị riêng cho chủ small business (29/09/2026): connect **Instagram Business, Facebook Pages, Meta ad accounts** + QuickBooks, Shopify, Klaviyo, Slack, Stripe… → review books, draft campaigns, check storefront. **Relevant cho công ty nếu vận hành kinh doanh trên Meta platforms** — nhưng vẫn per-person, không có team console.

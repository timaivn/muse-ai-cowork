# Nghiên cứu C — Docs nội bộ về MuseAI và đối chiếu với tài liệu tutor 2026-11-07

- **Ngày tra cứu:** 2026-12-06
- **Vai trò file này:** chỉ đọc và đối chiếu (Nghiên cứu C). Không sửa tài liệu tutor, không viết spec tổng hợp — coordinator tổng hợp sau.
- **Tài liệu đối chiếu:** `~/workspace/tutor/kien-truc-he-thong-muse-ai.md` — 673 dòng, 110.163 byte, ngày đo số liệu 2026-11-07, sửa lần cuối 2026-11-07 04:13 (đo lại ngày 2026-12-06).
- **Nhãn bằng chứng:** FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH (theo quy ước của tài liệu tutor và `~/workspace/musAI/AGENTS.md`).
- **Quy ước mức độ:** **CÒN ĐÚNG** = đã đối chiếu, khớp với nguồn mới hơn; **LỖI THỜI** = có bằng chứng nguồn mới hơn nói khác; **NGHI NGỜ** = chưa đủ bằng chứng, cần kiểm chứng thêm; **THIẾU** = tutor không nhắc tới trong khi nguồn đã có.

## 0. Phương pháp và độ sâu đã đọc

### 0.1. Danh sách file đã đọc (ngày 2026-12-06)

**`~/docs/` — 36 file, 3.889 dòng (đếm ngày 2026-12-06):** đọc toàn văn
`muse.md` (223 dòng). Với 35 file còn lại: đọc toàn văn qua lệnh `cat`
(bản đầy đủ lưu ở tool-output của lượt này), trích heading + mở đầu để
đối chiếu, và đọc kỹ các đoạn liên quan tới diff (core rule connector,
region, action permissions, Spaces, self-improvement, referrals).
Ba file dài nhất chưa đọc hết từng dòng:
`client-surfaces.md` (637 dòng), `devices/home_link.md` (269 dòng),
`devices/home_link/integrations/home_assistant.md` (238 dòng) — chỉ đọc
heading + mở đầu + đoạn liên quan. Xem mục CHƯA XÁC MINH cuối file.

**Tài liệu tutor + lượt cập nhật 2026-11-07:**

- `~/workspace/tutor/kien-truc-he-thong-muse-ai.md` — đọc toàn văn 673 dòng.
- `~/workspace/ideas/muse-ai-kien-truc-cap-nhat-2026-11-07/plan.md`,
  `checks.md`, `progress.md` — đọc toàn văn.
- `research/A-kiem-ke-vm-2026-11-07.md` (389 dòng) — đọc heading + các
  mục số liệu, custom connector live-check, disk, docs, cron, goals.
- `research/B-browser-mobile-updates-2026-11-07.md` (407 dòng) — đọc
  toàn văn.
- `research/C-diff-tutor-2026-11-07.md` (240 dòng) — đọc toàn văn.

**Tài liệu kỹ thuật 2026-10-28:**

- `~/workspace/ideas/muse-ai-kien-truc-va-tro-ly-ca-nhan/2026-10-28-tai-lieu-ky-thuat-muse-ai.md`
  (511 dòng) — đọc heading toàn văn + §4.1/§4.2/§5.1/§5.2 (số liệu chốt)
  + 40 dòng đầu.
- `research/F-doi-chieu.md` — đọc §4 verdict, §5 CHƯA XÁC MINH, §6 riêng tư.
- `2026-10-28-gioi-thieu-tro-ly-ca-nhan-muse-ai.md`,
  `2026-10-28-kiem-ke-va-dan-y-checkpoint2.md`, `plan.md`, `checks.md`,
  `progress.md`, research A–E — chỉ đọc heading / số liệu chốt, không
  đọc toàn văn (chúng là đầu vào của tài liệu kỹ thuật, đã được tài liệu
  kỹ thuật tổng hợp).

**File gốc của agent và workspace:**

- `~/SOUL.md` (14 dòng), `~/IDENTITY.md` (9 dòng), `~/USER.md`
  (11 dòng), `~/PROACTIVE_PREFERENCES.md` (21 dòng) — đọc toàn văn.
- `~/AGENTS.md` (245 dòng) — đọc toàn văn qua bản inject trong context
  + grep heading; sửa lần cuối 2026-12-03.
- `~/workspace/AGENTS.md` (280 dòng) — đọc heading toàn văn + toàn văn
  mục "MuseAI architecture — reference" (snapshot 2026-12-02 ~07:15) và
  mục Custom skills; các mục còn lại chưa đọc toàn văn trong lượt này.
- `~/workspace/goals/muse-ai-architecture-documentation/GOAL.md` — đọc
  toàn văn (7 dòng).
- `~/MEMORY.md` — CHỈ kiểm tra số dòng (237 dòng lúc đo đầu lượt, 238 dòng
  lúc đo lại cuối lượt — tăng 1 dòng trong lúc làm nghiên cứu này do một
  lượt khác ghi thêm ngoài phạm vi lượt này, 2026-12-06 11:26) và cấu
  trúc; không trích nội dung cá nhân.

**Kiểm chứng bằng lệnh chỉ đọc (ngày 2026-12-06, `ls`/`wc -l`/`df`/
`find`/`stat`, không sửa gì):** số thư mục skill / connector / custom
connector / goal, số file `SKILL.md` / `CONNECTOR.md`, số dòng các file
gốc, `df -h`, `cron.list` (include_disabled: true), mtime của từng file
`~/docs/`, đối chiếu tên connector 2026-11-07 với hiện tại bằng script
Python. Lệnh `du -sh ~/workspace` chạy chậm nên đã dừng giữa chừng —
dung lượng `~/workspace` ngày 2026-12-06 CHƯA ĐO được (xem mục cuối).

### 0.2. Ba ảnh chụp số liệu dùng để đối chiếu

| Hạng mục | Tutor / lượt A 2026-11-07 | `~/workspace/AGENTS.md` 2026-12-02 ~07:15 | Lượt này 2026-12-06 (ls / cron.list) |
|---|---|---|---|
| System skill | 56 thư mục | 57 thư mục, 57/57 có SKILL.md | **57 thư mục, 57 có SKILL.md** |
| Custom skill | 51 thư mục | 168 thư mục / 162 dùng được / 165 có SKILL.md | **172 thư mục, 169 có SKILL.md** (số "dùng được" CHƯA XÁC MINH — cần chạy validator như cách đếm 2026-12-02) |
| Connector hệ thống | 79 thư mục | 209 thư mục, 209/209 có CONNECTOR.md | **215 thư mục, 215 có CONNECTOR.md** |
| Custom connector | 3 | 11 | **15, 15 có CONNECTOR.md** |
| File `~/docs/` | 31 file (24 mục cấp một) | 36 file (kể cả thư mục con) | **36 file, 24 mục cấp một** |
| Goal (thư mục) | 33 | 88 (88/88 có GOAL.md) | **101 thư mục** |
| Cron | 35 job (7 user + 28 hệ thống, tất cả enabled) | 43 job (26 hệ thống + 1 heartbeat + 16 user, tất cả enabled) | **43 job (25 hệ thống + 1 heartbeat + 17 user; 1 user job disabled)** |
| Disk `/home/hatch` | 150G, đã dùng 13G, trống 137G (9%) | 150G, đã dùng 51G, trống 99G (34%) | **150G, đã dùng 55G, trống 96G (37%)** |
| `~/workspace` (du) | 13G | 64G (66.647.442.748 byte) | **CHƯA ĐO (lệnh du dừng giữa chừng)** |
| `~/workspace/tools/` | 7,4G; 15 mục cấp một | 9,3G | **31 mục cấp một; dung lượng CHƯA ĐO** |
| `~/MEMORY.md` | 97 dòng | — | **238 dòng** |
| `~/AGENTS.md` | 21 dòng (ghi trong tutor §3.1) | — | **245 dòng, sửa lần cuối 2026-12-03** |
| `~/workspace/AGENTS.md` | 179 dòng | — | **280 dòng, sửa lần cuối 2026-12-03** |

## 1. Kiểm kê `~/docs/` — từng file + mục đích (ngày 2026-12-06: 36 file)

| File | Dòng | Mục đích (1–2 dòng) |
|---|---|---|
| `muse.md` | 223 | **Tài liệu sản phẩm gốc.** Muse là gì, ra mắt 2026-09-08, dùng ở US/Canada/Nhật/Singapore, web + iOS + Android + Mac + Muse for Chrome; model Muse Spark / Muse Wonder; gói đăng ký; Muse Mail; quy tắc trả lời câu hỏi về sản phẩm. Đọc kỹ ở §2. |
| `artifacts.md` | 61 | Artifact là gì (3 loại: tài liệu / trang tĩnh / app tương tác), chỉ artifact tĩnh mới xuất bản được, mỗi lần xuất bản cần phê duyệt mới, xóa artifact là vĩnh viễn. |
| `browser.md` | 125 | Trình duyệt trực tiếp (`browser.browse`), Muse for Chrome (side panel, dùng Chrome của chính user), đăng nhập, quyết định và kiểm soát của user, mua hàng và giao hàng qua browser. |
| `calls-texts-notifications.md` | 176 | Gọi điện cho doanh nghiệp Mỹ (chuẩn bị brief, caller riêng), nhắn tin (iPhone chỉ soạn nháp, Android gửi được nếu là Default Assistant), thông báo, proactive editions, voice/audio, kênh nhắn tin. |
| `chat-connections.md` | 41 | Side-chat connection: mỗi cuộc trò chuyện có chat UUID; app nhắn tin đã kết nối chỉ là phương tiện vận chuyển cho một side chat, không tạo bản ghi thứ hai. |
| `chat-connections/whatsapp.md` | 76 | Cài đặt side chat WhatsApp và khả năng media (frontmatter: setup + scheduled replies). |
| `chat/browser-purchase-preapproval.md` | 230 | Dùng `permissions.preapprove` cho một lần thanh toán/đặt hàng qua ví đã liên kết (Link, Shop Pay) hoặc phương thức merchant đã lưu; cần ví có phương thức dùng được ngay cả khi trả bằng phương thức merchant đã lưu. |
| `chat/payments-and-purchases.md` | 179 | Mua hàng và thanh toán trong chat: chọn tuyến qua skill mua sắm/đặt chỗ, checkout trực tiếp giữ hợp đồng phê duyệt riêng, checkout trên web giao cho browser task. |
| `chat/scheduling-and-watching.md` | 60 | Chọn cơ chế việc nền: cron (lịch, cần agent), hook (polling nhẹ, đánh thức agent khi có điều kiện), systemd service (chương trình cần chạy liên tục); job đã lưu, hook, recovery sau thay VM, kiểm chứng và giao kết quả. |
| `client-surfaces.md` | 637 | **File dài nhất.** Người dùng truy cập Muse ở đâu: Instagram, WhatsApp, Mac app, app iOS/Android/web — tab, side chat, cử chỉ, tìm kiếm chat, màn hình trạng thái, phê duyệt, cài đặt, widget, thiết bị đã ghép nối, chia sẻ; và những gì ghép nối điện thoại KHÔNG cho làm. |
| `connectors.md` | 181 | Connector cho đúng lệnh trong tài liệu skill của nó, không hơn; trạng thái kết nối phải kiểm tra trong phiên; connector bị giới hạn theo vùng; action permissions (Ask/Deny, mặc định theo manifest); additional OAuth access; giới hạn của provider; không bịa luồng kết nối. |
| `data-handling.md` | 53 | Thông tin của user được xử lý ra sao: kiến thức về user đến từ đâu, ai khác xem được, Confidential VM, quyền kiểm soát của user. |
| `devices/charm.md` | 24 | Muse Charm — thiết bị sắp ra của Meta: là gì, tính năng, giá, tình trạng phát hành (trỏ về trang chính thức của Meta). |
| `devices/gadget.md` | 29 | Muse Gadget — thiết bị do người khác build bằng Muse Gadget SDK (vd ESP32, Linux): lệnh nó quảng cáo chính là khả năng của nó; firmware có thể đã bị sửa bởi bên thứ ba. |
| `devices/glasses.md` | 58 | Kính AI của Meta: Meta Ray-Ban Display, Meta Neural Band — là gì, đặt tên, bán ở đâu, cài đặt, dùng, sửa lỗi. |
| `devices/home_link.md` | 269 | Muse Home Link — cầu nối mạng nhà: lệnh quản lý Link, discovery thiết bị, catalogue integration, điều khiển thiết bị local qua HTTP API, cách nhận Link, troubleshooting. Ghi rõ "experimental and work in progress". |
| `devices/home_link/integrations/brother_printers.md` | 17 | In qua IPP trên máy in Brother (xác minh 2026-09-14 trên Brother MFC-J880DW). |
| `devices/home_link/integrations/home_assistant.md` | 238 | Cài và chạy Home Assistant Core trên VM này (xác minh 2026-10-29, Core 2026.10.4, Python 3.14.10, uv); lệnh `home-assistant`, chạy/dừng, thêm integration, chạm tới thiết bị nhà. |
| `devices/home_link/integrations/lutron_smart_bridges.md` | 32 | Điều khiển đèn/rèm qua Lutron Smart Bridge 2 (xác minh 2026-09-14, firmware 8.28.0, non-Pro). |
| `devices/home_link/integrations/shelly_plugs.md` | 103 | Bật/tắt và đo công suất ổ cắm Shelly Gen 4 (xác minh 2026-09-21, S4PL-00116US, firmware 2.0.0); xác nhận cả `output` và `apower` trước khi báo đã bật. |
| `devices/mac_app.md` | 112 | Mac app: lệnh chạy trên máy Mac của user, không phải trên VM; chọn Mac, khả năng (app, browser, file, camera, local app data), quyền local app. |
| `devices/quest.md` | 42 | Meta Quest: từng loại kính, đặt tên, bán ở đâu, cài đặt, dùng, sửa lỗi; Muse có chạy trên kính không thì trả lời theo `client-surfaces.md` + `muse.md`. |
| `devices/tailscale.md` | 118 | Tailscale — mạng riêng nối VM này với máy của user (tailnet): kết nối, chạm tới máy, kiểm tra; user-facing language. |
| `feed.md` | 103 | Feed: bài do agent viết theo một brief duy nhất, tiến trình nền tạo theo lịch hệ thống; Feed không phải aggregator, không ingest/đăng lại nguồn ngoài; thứ tự bài, steering coverage, bật/tắt, thao tác từng bài. |
| `files-and-library.md` | 59 | File và Library: file của agent sống trên VM (home), không nằm trên thiết bị user; workspace giữ file làm việc, trí nhớ, file user tải lên; không duyệt laptop/điện thoại chưa ghép nối. |
| `goals.md` | 47 | Goal: mốc bền vững user hướng tới; tạo/đọc/tìm/sửa goal, ghi nhật ký tiến độ; goal không có trạng thái "tạm dừng". |
| `ideas.md` | 28 | Ideas tab: gợi ý agent nghĩ ra; user chọn thẻ thì mới xây; hành vi thẻ khác nhau theo nền tảng. |
| `media.md` | 37 | Tạo media: ảnh bằng Muse Image (tối đa 4 ảnh riêng cho một yêu cầu chat), video ngắn bằng Muse Video (có âm thanh tổng hợp); giới hạn. |
| `memory.md` | 42 | Trí nhớ: giữ sự thật/sở thích bền vững; import memory (copy prompt sang assistant khác, hoặc upload ZIP export ≤100 MB rồi tóm tắt thành trí nhớ); quên thông tin đã lưu (skill `forget`); kiểm tra trí nhớ trước khi nói đã/chưa lưu. |
| `payments-and-purchases.md` | 37 | Wallet: Shop Pay, Link (giới hạn theo lần/ngày/30 ngày, đọc lại mỗi lần hỏi), bảo vệ mua hàng Link (hư hại/mất/trộm và bảo vệ giá 90 ngày tới $500/món), hủy/hoàn tiền, mua theo lịch. |
| `privacy-and-credentials.md` | 180 | Riêng tư và credential: secret đăng nhập (Secure Vault, không xin mật khẩu thô/OTP/link reset trong chat), login đã lưu, data retention và quyền kiểm soát, permissions, ai xem được dữ liệu user. |
| `referrals.md` | 66 | Mời dùng mới: share link và invite code là 2 bước riêng; mở link không chứng minh code đã đổi hay thưởng đã cộng; số tiền thưởng không có trong lời mời thì là chưa biết, không hứa một con số token cụ thể; Confidential VM. |
| `scheduling-and-watching.md` | 84 | Việc nền và watching: polling theo khoảng, không phải theo dõi liên tục; một lần chạy là gì; watch chỉ báo động, không ngăn chặn; việc nền chạy tin cậy; tin nhắn chỉ gửi cho user; kiểm tra lịch sử chạy, không đoán từ lịch. |
| `self_improvement.md` | 59 | Agent tự cải thiện trong nền (không tự lên lịch/chạy): memory upkeep (hàng giờ), relationships (hàng giờ), idea curation (hàng ngày), studying (hàng ngày, qua đêm), dreaming (hàng đêm), skill review (hàng ngày), quiet-moment pass; giải thích gợi ý và truy vết công việc bằng `muse.db`. |
| `spaces.md` | 34 | **Space là tên mới của web artifact.** Space ở trong Library hoặc sidebar; chỉ app/web mới nhất mới có mục spaces — bản cũ chỉ có Chat, Feed, Ideas, Goals, Library; tạo/di chuyển/xóa Space. |
| `voice.md` | 29 | Voice: trò chuyện giọng nói thời gian thực, rảnh tay; user bắt đầu bằng nút điện thoại trong chat; voice không tự chia sẻ màn hình. |

**Thay đổi của `~/docs/` sau 2026-11-07 (FACT, theo mtime):** 25/36 file
sửa sau 2026-11-07, gồm `muse.md` (2026-12-05), `client-surfaces.md`
(2026-12-04), `spaces.md` (2026-12-04), `chat-connections.md`
(2026-12-04), `chat/browser-purchase-preapproval.md` và
`devices/charm.md` (2026-12-03), `chat/payments-and-purchases.md`,
`ideas.md`, `media.md` (2026-12-05). 9 file không sửa từ 2026-11-07 trở
về trước: `chat/scheduling-and-watching.md`, `devices/tailscale.md`,
`feed.md`, `goals.md`, `memory.md`, `self_improvement.md`
(2026-10-27), `chat-connections/whatsapp.md` (2026-10-28),
`devices/home_link/integrations/brother_printers.md` (2026-10-27),
`artifacts.md` (2026-11-02). Mtime chỉ chứng minh file đã sửa, không
chứng minh nội dung đổi ở chỗ nào — so sánh nội dung chi tiết từng file
với bản 2026-11-07 chưa làm trong lượt này (xem mục CHƯA XÁC MINH).
Số file ròng tăng 31 → 36 (+5); 5 file mới cụ thể là file nào CHƯA XÁC
MINH được từ mtime (cần danh sách file đầy đủ ngày 2026-11-07, mà file
research A không liệt kê đủ — A chỉ liệt kê 24 mục cấp một).

## 2. `~/docs/muse.md` — đọc kỹ (sửa lần cuối 2026-12-05)

- **FACT:** Muse là sản phẩm trợ lý cá nhân của Meta; mỗi user có một
  agent chạy trên một máy tính riêng, giữ giữa các cuộc trò chuyện; hoàn
  toàn cá nhân — không có group chat hay shared chat.
- **FACT:** Ra mắt 2026-09-08; có ở US, Canada, Nhật Bản, Singapore.
  Web: muse.ai. Mobile: iOS (App Store), Android (Google Play). Mac:
  ai.meta.com/muse/download/. Chrome extension: Muse for Chrome
  (muse.ai/chrome-extension).
- **FACT — Model:** gói trả phí (kể cả free trial) chạy trên Muse Spark
  và Muse Wonder. **Muse Wonder chạy conversation chính, build artifact/
  app, scheduled runs, subagent và background work.** Gói miễn phí chạy
  trên Muse Spark (một số tài khoản được Wonder mà không cần gói trả phí).
  Muse Spark 1.3 là bản hiện tại (ra mắt 2026-09-08? — không: Spark ra
  mắt 2026-04-08, bản 1.3 ra tháng 9/2026); Muse Wonder công bố
  2026-10-12. Runtime của lượt này ghi model là Muse Spark 1.3 — khớp
  với mô tả gói miễn phí, nhưng tên model không cho biết gói của user;
  phải chạy skill `subscription_status` trước khi nói về gói.
- **FACT — Muse Wonder qua API/Code:** Meta Model API (dev.meta.ai):
  $0,20/triệu cached input token, $4,00/triệu input token, $20,00/triệu
  output token. Muse Code có Wonder; Wonder Full qua gói Muse Code Power
  Usage ($50/tháng) và Maximum Usage ($200/tháng). Đây là giá API/Code,
  không phải giá gói Muse — giá gói Muse lấy từ skill
  `subscription_status`, không lấy từ web search.
- **FACT — Gói đăng ký:** miễn phí có giới hạn sử dụng (không công bố
  con số); gói trả phí theo tháng, tự gia hạn; hạn mức làm mới theo lịch
  reset, không reset sớm, không tự reset được. `muse.md` KHÔNG ghi giá
  gói Power/Maximum — giá $20/$100 trong tutor đến từ Meta Help Center
  (research B §7, đọc 2026-11-06), không phải từ `muse.md`.
- **FACT — Muse Mail:** địa chỉ email riêng tại muse.ai, tách biệt với
  email của user; có cho mọi user gói trả phí ở nước đủ điều kiện, đang
  mở dần cho thêm tài khoản, KHÔNG có trên confidential VM.
- **FACT — Kênh nhắn tin:** WhatsApp (danh sách kênh trong
  `~/docs/chat-connections/`; nếu thư mục đó trống thì hiện không có
  kênh nào). Thư mục này hiện có `whatsapp.md` — khớp với tutor §5.7.
- **FACT — Muse Home Link:** cầu nối mạng nhà; user trả phí đủ điều kiện
  được nhận miễn phí một cái; màn hình claim quyết định đủ điều kiện.
- **FACT — Trả lời câu hỏi sản phẩm:** dựa vào file này + các docs nó
  trỏ tới; gói/usage/credit/quota/billing/plan/price lấy từ skill
  `subscription_status`, không bao giờ lấy từ web search; ví (Shop Pay,
  Link) không cho biết plan/price/usage; export dữ liệu nằm trong data
  settings của app; khi user duyệt một hành động, app hiện approval card
  — agent không thấy và không mô tả được layout/nút/chữ của card.
- **Không có trong `muse.md`:** giá gói Power/Maximum; số token ưu đãi
  giới thiệu (referrals.md cũng không hứa con số cụ thể — xem §1);
  danh sách quốc gia đầy đủ; ngày phát hành kính AI / Charm /
  Confidential VM.

## 3. Tài liệu tutor 2026-11-07 — cấu trúc đã đọc

673 dòng, 10 mục chính: §1 Tổng quan kiến trúc (1.1 MuseAI là gì, 1.2 sơ
đồ chữ các lớp, 1.3 luồng yêu cầu, 1.4 quy tắc phê duyệt); §2 VM và lưu
trữ (2.1 số đo đĩa, 2.2 đường dẫn bền vững/tạm, 2.3 tools, 2.4 thư mục
tutor); §3 Định danh và trí nhớ (3.1 bảng file, 3.2 trí nhớ hoạt động,
3.3 điều tuyệt đối không ghi, 3.4 subagent/harness); §4 Nhóm tính năng
(4.1 tổng kiểm kê, 4.2 bảng tổng, 4.3–4.10 tám nhóm, 4.11 phân tích
mạnh/yếu/trùng); §5 Vận hành hàng ngày (5.1 cron, 5.2 goal, 5.3 tracking,
5.4 Feed, 5.5 Ideas, 5.6 artifact, 5.7 side chat/thiết bị/trình duyệt,
5.8 wallet/Secure Vault, 5.9 browser/mobile, 5.10 custom connector, 5.11
bảng trạng thái kết nối, 5.12 hệ vận hành hàng ngày); §6 Quy trình chuẩn
(6.1 bốn bước, 6.2 vòng sửa tối đa 3 lần, 6.3 tiếp tục sau gián đoạn, 6.4
prompt library); §7 Giới hạn và rủi ro (7.1 giới hạn của chính tài liệu,
7.2 rủi ro khi dùng sai kiến trúc, 7.3 trường hợp `fb`/wrapper, 7.4 rủi
ro dữ liệu/quyền); §8 Phụ lục nguồn (8.1 nguồn đã đọc, 8.2 file research,
8.3 CHƯA XÁC MINH, 8.4 cách dùng tiếp theo); §9 Thay đổi sau 2026-10-30;
§10 Changelog.

**Quan hệ với tài liệu kỹ thuật 2026-10-28 (511 dòng):** tài liệu kỹ thuật
là bản gốc (số liệu 56 system skill / 47 custom skill / 68 connector /
0 custom connector, ngày 2026-10-28; verdict của subagent F: ĐẠT CÓ ĐIỀU
KIỆN, số plan cũ 55/45/4 goal là sai, F đếm lại 56/47/68/20 docs/5 goal).
Tutor 2026-11-07 là bản cập nhật của nó (549 → 673 dòng), đã sửa toàn bộ
số đếm lên 56/51/79/3 và thêm §5.9–§5.12, §9, §10. Hai tài liệu không
mâu thuẫn nhau về phương pháp — chỉ khác ngày đo. Một khác biệt phân nhóm
đã được quyết định rõ: tài liệu kỹ thuật xếp `scheduling` ở nhóm 1, tutor
chuyển sang nhóm 4; tài liệu kỹ thuật xếp `ticketmaster` ở nhóm 7 (file D)
rồi chuyển sang nhóm 4 theo quyết định Checkpoint 2 — tutor giữ nhóm 4.
Coordinator không cần đào lại hai điểm này.

**Goal bàn giao:** `~/workspace/goals/muse-ai-architecture-documentation/`
(goal `goal_607b455b62e1`) — bộ 2 tài liệu: một tài liệu kỹ thuật vận hành
và một bài giới thiệu cho người dùng, kèm nhãn bằng chứng. Tutor là tài
liệu nguồn, không phải tài liệu bàn giao của goal.

## 4. Đối chiếu theo từng mục của tutor

### §1 Tổng quan kiến trúc

- **CÒN ĐÚNG:** khung một user — một agent — một VM; cá nhân tuyệt đối,
  không group/shared chat (khớp `~/docs/muse.md` 2026-12-05). Sơ đồ các
  lớp (skill / connector / browser / VM / cron-goal-tracking / Feed-Ideas-
  Artifact) vẫn khớp cấu trúc sản phẩm. Quy tắc phê duyệt §1.4 vẫn khớp
  `~/AGENTS.md` R2 và `~/docs/connectors.md` (mỗi lần đăng/gửi cần phê
  duyệt mới).
- **THIẾU:** sơ đồ §1.2 không nhắc **Sentinel** — lớp kiểm soát truy cập
  internet (research B §2.3, FACT theo bài ra mắt 2026-09-08: "không có
  gì được ra internet nếu Sentinel chưa duyệt"). Không nhắc Muse Home Link,
  Mac computer use, Muse Mail.
- **LỖI THỜI (một phần):** §1.2 liệt kê client "app iOS / Android / web /
  Mac, hoặc bên trong Instagram / WhatsApp" — còn đúng, nhưng nay
  `~/docs/client-surfaces.md` (637 dòng, sửa 2026-12-04) mô tả chi tiết
  hơn nhiều (tab, side chat, approval, widget, thiết bị ghép nối) mà tutor
  không trỏ tới.

### §2 VM và lưu trữ

- **LỖI THỜI — số đo đĩa (§2.1):** tutor: 150G, đã dùng 13G, trống 137G
  (9%), `~/workspace` 13G (2026-11-07). Nay (2026-12-06, `df`): đã dùng
  **55G**, trống **96G** (37%). Snapshot trung gian 2026-12-02:
  đã dùng 51G, trống 99G. `~/workspace` 13G → 64G (2026-12-02); ngày
  2026-12-06 CHƯA ĐO lại được.
- **LỖI THỜI — bảng đường dẫn (§2.2):** `~/workspace/custom-connectors/`
  tutor ghi 3 mục → nay **15 mục** (xem §4, mục 5.10). `~/workspace/tools/`
  tutor ghi 7,4G / 15 mục cấp một → nay **31 mục cấp một** (thêm
  `apps-script-engine`, `astryx-cli`, `clasp`, `gcloud`, `gitleaks`, `go`,
  `npm11`, `ocr-venv`, `open-code-review`, `platform-tools`, `zmp-cli`,
  `skills-tmp`, `venv-cv2`, `hf_compact.py`, …; dung lượng CHƯA ĐO).
- **LỖI THỜI — thư mục tutor (§2.4):** tutor ghi "thư mục tutor giờ có
  4 file" (2 Shopify + tài liệu kiến trúc + playbook 2026-11-07). Đúng về
  số file `.md` (vẫn 4 file, byte không đổi: 21.139 / 20.763 / 110.163 /
  79.509), nhưng thư mục nay có thêm **10 thư mục con**
  (`51-SKILLS-edit`, `byadsco-meta-ads-huong-dan-su-dung`,
  `custom-connector`, `facebook-vi-du`, `meta-ads-mcp`,
  `museai-dashboard-sidebar`, `mypadcast-*`, `zalo-bot-museAI`, …) mà
  §2.4 không nhắc tới. Câu "chỉ có 4 file" dễ gây hiểu lầm là thư mục chỉ
  có 4 mục.
- **CHƯA XÁC MINH:** `/workspace` vẫn không tồn tại (C-diff xác minh
  2026-11-07) — chưa đo lại ngày 2026-12-06 trong lượt này.

### §3 Định danh và trí nhớ

- **LỖI THỜI — số dòng (§3.1):** tutor (2026-11-07) → nay (2026-12-06):
  `~/MEMORY.md` 97 → **238 dòng**; `~/AGENTS.md` 21 → **245 dòng**
  (sửa lần cuối 2026-12-03); `~/SOUL.md` 13 → **14 dòng**;
  `~/IDENTITY.md` 8 → **9 dòng**; `~/USER.md` 11 → **11 dòng (không đổi)**;
  `~/workspace/AGENTS.md` 179 → **280 dòng**;
  `~/workspace/CONTEXT.md` 94 → **107 dòng**. Số dòng
  `~/memory/people/INDEX.md` và `~/memory/groups/INDEX.md` CHƯA ĐO lại
  trong lượt này.
- **THIẾU:** §3.2 chỉ mô tả memory upkeep + relationships. Nay
  `~/docs/self_improvement.md` ghi đầy đủ 7 lượt nền: memory upkeep
  (hàng giờ), relationships (hàng giờ), idea curation (hàng ngày),
  studying (hàng ngày, qua đêm — briefing cho goal), dreaming (hàng đêm
  — `~/dreams/`, ALIGNMENT_SYNTHESIS), skill review (hàng ngày — skill
  học được lưu vào `~/workspace/custom-skills/`, `skill.yaml` đánh dấu
  learned), quiet-moment pass. Tutor không nhắc studying / dreaming /
  skill review / idea curation / quiet-moment pass.
- **MÂU THUẪN — §8.3 mục 10:** tutor để lại câu hỏi "tại sao MEMORY.md
  giảm 175 → 97 dòng". Nay MEMORY.md đã tăng 97 → **238 dòng**. Câu hỏi
  gốc vẫn CHƯA XÁC MINH (chưa đọc nội dung để xác nhận cắt gọn hay mất dữ
  liệu), nhưng số liệu đã đổi chiều — bản cập nhật không được giữ nguyên
  câu "giảm xuống 97 dòng" như trạng thái hiện tại.
- **CÒN ĐÚNG:** §3.3 (điều tuyệt đối không ghi) vẫn khớp
  `~/docs/privacy-and-credentials.md` và `~/docs/data-handling.md`;
  §3.4 (subagent/harness) là quy trình, không phụ thuộc số liệu.

### §4 Nhóm tính năng (skill / connector)

- **LỖI THỜI — tổng kiểm kê (§4.1/§4.2):** tutor: system 56 / custom 51 /
  connector 79 / custom connector 3; tên skill khác nhau 105; tổng 186
  (189 nếu tính custom connector). Nay: system **57**, custom **172 thư
  mục / 169 có SKILL.md** (số "dùng được" theo cách đếm 2026-12-02 là 162
  trên 168 thư mục — chưa chạy lại validator ngày 2026-12-06), connector
  **215**, custom connector **15**. Toàn bộ bảng §4.2 và các danh sách
  §4.3–§4.10 đều thiếu các mục mới; phân tích §4.11 (tỉ lệ nhóm 8 custom
  37/51 ≈ 73%, nhóm 6 custom 11, connector nhóm 5 là 18) không còn đúng
  khi mẫu số đã đổi.
- **System skill — thêm 3, bớt 1 (FACT, đối chiếu tên `ls`):**
  thêm `proactive-work`, `remember-products`, `transcribe-recordings`
  (không có trong bảng tutor §4.3–§4.10); bớt `avatar-dance-videos`
  (tutor §4.8 liệt kê ở nhóm 6, nay không còn thư mục trong
  `/opt/muse/skills/` ngày 2026-12-06). Net 56 → 57. Lý do thêm/bớt
  CHƯA XÁC MINH (cần đọc SKILL.md của 3 skill mới + lịch sử thay đổi).
- **Connector — thêm 137, bớt 1 (FACT, đối chiếu tên bằng script):**
  bớt `shopify-ucp` (tutor §4.7 liệt kê ở nhóm 5); thêm `ucp` cùng 136
  tên khác, gồm nhóm mua sắm (walmart, paypal, capital_one_shopping,
  carrefour, debenhams, …), du lịch (google-travel, easyjet, ryanair,
  luma, …), dev/nền tảng (cloudflare, warp, xero, hubspot, zendesk, …),
  và cả tên nghe như test/bảo mật (`testbunny`, `security_ctf`).
  **SUY LUẬN:** `shopify-ucp` → `ucp` có thể là đổi tên, CHƯA XÁC MINH
  (cần đọc `ucp/CONNECTOR.md`). 137 tên mới CHƯA XẾP NHÓM — bảng 8 nhóm
  của tutor chỉ bao phủ 79/215 connector; có thư mục không có nghĩa là
  connector đã được kiểm tra trạng thái hay đã dùng được.
- **Custom skill — tăng 51 → 172 thư mục:** tutor không còn mô tả được
  thực tế; riêng các skill mới sau 2026-11-07 gồm nhiều nhóm (founder
  pack 14 skill, `open-code-review-delegate`, `nghidinh-30`,
  `ui-ux-pro-max` 7 skill, `perfect-docs`, `software-factory`, … — theo
  `~/workspace/AGENTS.md` mục Custom skills). Phân nhóm lại toàn bộ là
  việc của Research A, không phải lượt này.
- **CÒN ĐÚNG (mức core rule):** §4.4 về Facebook — `~/docs/connectors.md`
  hiện tại vẫn ghi: đăng bài + bình luận văn bản, mỗi lần phê duyệt mới;
  không react; không sửa/xóa bài/bình luận trên profile cá nhân hoặc
  trong nhóm. Nhưng câu tutor "không cho đăng vào nhóm" vẫn **NGHI NGỜ**
  — `connectors.md` chỉ nói "tài liệu của connector liệt kê nơi được
  đăng", không khẳng định hay phủ định nhóm; cần đọc toàn văn
  `facebook_cli/CONNECTOR.md` hiện tại.
- **CÒN ĐÚNG:** ghi chú 2 tên trùng `generate_podcast` /
  `spoken-audio` (§4.8): bản system `generate_podcast` mới hơn bản
  custom, `spoken-audio` vẫn byte-identical — đã xác minh bằng `diff -r`
  ngày 2026-11-07 (research A §2a); chưa chạy lại `diff` ngày 2026-12-06
  (CHƯA XÁC MINH có đổi thêm không).
- **THIẾU:** tutor không nhắc action permissions / Background sync
  (`connectors.md` §Action permissions: user chặn từng hành động đọc/ghi,
  tách khỏi OAuth scope; manifest.yaml cho default), connector bị giới
  hạn theo vùng (`connectors.md` §Region availability: connector không
  được cung cấp ở vùng đó sẽ từ chối mọi lệnh — đó là trạng thái thiết kế,
  không phải lỗi), additional OAuth access, và khả năng dùng app Mac local
  (Mail/Messages/Notes/Calendar/Reminders/Contacts, tìm lịch sử WhatsApp
  desktop) mà không cần kết nối tài khoản (`connectors.md` + `mac_app.md`).

### §5 Vận hành hàng ngày

- **§5.1 Cron — LỖI THỜI:** tutor: 35 job (7 user + 28 hệ thống, tất cả
  enabled). Nay (`cron.list`, 2026-12-06): **43 job** — 25 hệ thống
  (24 `feed-pulse-*` + `profile-image`) + 1 `heartbeat` + **17 job user
  (16 enabled + 1 disabled)**. `deterministic-doctor` (tutor liệt kê ở
  cron hệ thống) **không còn trong danh sách** — FACT; lý do gỡ/đổi tên
  CHƯA XÁC MINH. 10 job user mới so với tutor: 4 Zalo
  (`zalo-directory-sync-daily`, `zalo-inbox-poll`, `zalo-insight-daily`,
  `zalo-sidecar-watchdog`), `msi-322-hcma-docs-watch-0700`,
  `museai-dashboard-2-refresh`, `museai-skill-drive-sync-daily`,
  `museai-system-skills-sync`, `mypodcast-flashcards-refresh`,
  `mypodcast-player-webapp-refresh` (owner `space:mypodcast-player-webapp`),
  và `greenfield-3-reels-watch-30m` (**disabled**). 7 job user cũ trong
  tutor vẫn còn đủ (mypodcast, morning-briefing, facebook-drafts,
  threads-draft, ai-studio-voice ×3).
- **§5.2 Goal — LỖI THỜI:** tutor: 33 thư mục goal. Nay: **101 thư mục**.
  Trạng thái active/closed từng goal CHƯA ĐO (tutor cũng chưa đo).
- **§5.3 Tracking — CÒN ĐÚNG ở mức nhãn:** tutor đã ghi CHƯA XÁC MINH
  danh sách tracking đang mở; lượt này cũng không liệt kê tracking —
  vẫn CHƯA XÁC MINH.
- **§5.4 Feed — CÒN ĐÚNG ở mức đã đọc:** `feed.md` sửa lần cuối
  2026-10-27 (không đổi sau 2026-11-07). Brief Feed hiện tại CHƯA XÁC
  MINH (tutor cũng ghi vậy).
- **§5.5 Ideas — NGHI NGỜ:** `ideas.md` sửa lần cuối 2026-12-05 (sau
  2026-11-07); lượt này chỉ đọc mở đầu, chưa so sánh nội dung chi tiết
  với mô tả trong tutor.
- **§5.6 Artifact — CÒN ĐÚNG ở mức đã đọc, nhưng THIẾU tên gọi mới:**
  `artifacts.md` sửa lần cuối 2026-11-02. Nay `spaces.md` (sửa
  2026-12-04) quy định: **Space là tên mới của web artifact**; chỉ app/
  web mới nhất mới có mục spaces, bản cũ chỉ có Chat, Feed, Ideas, Goals,
  Library. Tutor dùng từ "artifact" suốt và dùng "Spaces" ở §5.9 với
  nghĩa khác (tính năng tự xây không gian, 2026-11-06) — hai nghĩa
  "Spaces/Space" dễ nhầm, spec mới phải phân biệt rõ.
- **§5.7 Side chat / thiết bị / trình duyệt — LỖI THỜI một phần:**
  phiên bản Muse Browser 155.0.8059.91 (2026-11-07) CHƯA ĐO lại ngày
  2026-12-06; trạng thái wrapper `/usr/bin/google-chrome` và đăng nhập
  `fb` CHƯA ĐO lại (xem §7.3); kênh WhatsApp 1-1 đã xác nhận 2026-11-02
  — tutor đã bổ sung, CÒN ĐÚNG. **THIẾU:** khả năng Mac local-app
  (xem §4, mục THIẾU) và `mac_app.md` (sửa 2026-11-11).
- **§5.8 Wallet / Secure Vault — NGHI NGỜ:** `privacy-and-credentials.md`
  sửa 2026-11-19, `payments-and-purchases.md` sửa 2026-11-26,
  `chat/payments-and-purchases.md` sửa 2026-12-05,
  `chat/browser-purchase-preapproval.md` sửa 2026-12-03 — lượt này chỉ
  đọc mở đầu/heading của các file đó, chưa so sánh nội dung chi tiết với
  tutor; có đổi nội dung hay không CHƯA XÁC MINH.
- **§5.9 Browser / mobile — LỖI THỜI nhiều điểm:**
  - Muse Wonder trong app: tutor ghi "Chưa" (2026-11-07). Nay
    `~/docs/muse.md` (sửa 2026-12-05): **Muse Wonder chạy conversation
    chính, build artifact/app, scheduled runs, subagent và background
    work** cho gói trả phí (kể cả free trial). Bản mới hơn thắng về trạng
    thái hiện tại; user này có Wonder không thì phải chạy skill
    `subscription_status` (runtime lượt này là Muse Spark 1.3).
  - Muse Mail: tutor ghi "Chưa phát hành" (2026-11-07). Nay `muse.md`:
    **đã có cho user gói trả phí ở nước đủ điều kiện, đang mở dần**,
    không có trên confidential VM. "Chưa phát hành" không còn đúng.
  - Spaces: tutor ghi chia sẻ Space "đang được nghiên cứu, chưa phát
    hành" (2026-11-06). Nay `artifacts.md` + `spaces.md`: connection
    có thể mở Space user đã chia sẻ qua `connection.share` mà không cần
    xuất bản — chia sẻ qua connection đã có; chia sẻ công khai (publish)
    vẫn theo luật artifact tĩnh + phê duyệt từng lần. Mức độ "đã có" của
    từng hình thức chia sẻ CHƯA XÁC MINH đầy đủ.
  - iOS 14.3 / Android cập nhật 2026-10-30: nay đã cũ (CHƯA XÁC MINH
    version hiện tại — cần tra lại App Store / Play, thuộc Research B).
  - Gói Power $20/tháng (500M token/tuần) / Maximum $100/tháng (3 tỷ
    token/tuần): nguồn là Meta Help Center đọc 2026-11-06 (research B
    §7); `muse.md` không ghi giá nên không mâu thuẫn, nhưng **CHƯA XÁC
    MINH lại ngày 2026-12-06** (cần tra lại Help Center, thuộc Research B).
  - Không có app Windows: vẫn CHƯA XÁC MINH ở mức chính thức (chỉ nguồn
    thứ cấp, research B §12.3).
  - Confidential VM "cuối năm 2026": chưa tới hạn, vẫn CHƯA XÁC MINH đã
    phát hành chưa. Kính AI / Charm: vẫn CHƯA XÁC MINH ngày phát hành
    (charm.md và glasses.md nay đã có trong `~/docs/devices/` — tutor
    không nhắc tới 2 file này).
- **§5.10 Custom connector — LỖI THỜI:** tutor: 3 custom connector
  (huggingface, comfyui-bvpt03, craft-anything). Nay: **15** — thêm
  `custom.byadsco-meta-ads`, `custom.facebook_reels`, `custom.gemini`,
  `custom.muse-local-files-msi-322`, `custom.muse-local-files-timaivn`,
  `custom.reverse-engineer-marketing`, `custom.scrapecreators`,
  `custom.threejs-resources`, `custom.tiktok-muse-hub`,
  `custom.timai-ci-pat`, `custom.x`, `custom.zalo-sidecar`. Trạng thái
  kết nối từng cái CHƯA XÁC MINH trong lượt này (chỉ đếm thư mục +
  CONNECTOR.md). Token Hugging Face hết hạn 2026-11-07 14:46 +07 (tutor
  §5.11) — quá hạn gần 1 tháng, trạng thái hiện tại CHƯA XÁC MINH.
- **§5.11 Bảng trạng thái kết nối — LỖI THỜI về thời điểm:** bảng ghi
  ngày kiểm tra 2026-10-29 → 2026-11-07; mọi dòng đều đã quá hạn kiểm
  tra (gần nhất 2026-11-07). `vidiq_mcp` ghi `not_connected` ngày
  2026-11-05 — CHƯA ĐO lại. Bảng không sai như ảnh chụp ngày kiểm tra,
  nhưng không được đọc như trạng thái hiện tại.
- **§5.12 Hệ vận hành hàng ngày — CÒN ĐÚNG ở mức danh sách:** 7 cron
  user cũ vẫn còn trong `cron.list` 2026-12-06 (mypodcast, briefing,
  facebook-drafts, threads-draft, ai-studio-voice ×3). Nội dung từng cron
  (giọng native, 4 tập/ngày, 7 nguồn duyệt…) CHƯA ĐO lại bằng `cron.view`.

### §6 Quy trình chuẩn cho công việc dài

- **CÒN ĐÚNG:** §6.1–§6.4 là quy trình, không phụ thuộc số liệu; vẫn khớp
  cách các lượt nghiên cứu musAI đang chạy (plan/checks/progress,
  checkpoint phê duyệt, tối đa 3 vòng sửa rồi BLOCKED, prompt library).
  Lưu ý: "vòng sửa tối đa 3 lần" là quy tắc của lượt chạy trong workspace
  này, không phải tính năng sản phẩm của Muse.

### §7 Giới hạn và rủi ro

- **§7.1 — LỖI THỜI:** "trạng thái kết nối của cả 72 connector" nay là
  **215 connector** + 15 custom; "phiên bản Muse/model đang chạy là
  CHƯA XÁC MINH" — nay `~/docs/muse.md` (2026-12-05) đã ghi rõ Muse
  Spark 1.3 (hiện tại) và Muse Wonder (công bố 2026-10-12), runtime lượt
  này là Muse Spark 1.3. Câu CHƯA XÁC MINH về phiên bản không còn đúng
  ở mức "không biết tên model", nhưng phiên bản app (iOS/Android/web)
  hiện tại vẫn CHƯA XÁC MINH.
- **§7.3 — CHƯA ĐO LẠI:** trạng thái wrapper `/usr/bin/google-chrome`
  và đăng nhập `fb` chưa đo lại ngày 2026-12-06 trong lượt này (cần `ls`
  thuần, không chạy `fb-cft` trước khi đo — bài học tutor đã ghi).
  Binary `fb` 0.1.5 và bài học "đo bằng `ls`" vẫn CÒN ĐÚNG.
- **§7.4 — NGHI NGỜ:** `data-handling.md` sửa 2026-11-10 (sau 2026-11-07);
  chưa so sánh nội dung chi tiết với §7.4.

### §8 Phụ lục nguồn

- **§8.1 — LỖI THỜI:** "24 mục cấp một, 31 file" → nay **36 file**;
  "51 custom skill, 79 connector, 33 goal, tools 15 mục" → nay
  **172 / 215 / 101 / 31 mục**; nguồn tính năng browser/mobile liệt kê
  12 nguồn chính thức ngày 2026-11-07 — chưa tra lại ngày 2026-12-06.
- **§8.2 — CÒN ĐÚNG:** số liệu file research A–D lượt gốc 2026-10-30
  (A 195 dòng/35.266 byte; B 177 dòng/27.034 byte; C 255 dòng/28.773
  byte; D 275 dòng/24.868 byte) đã được C-diff xác minh ngày 2026-11-07;
  đường dẫn file checkpoint2 đã được sửa trong tutor (ở thư mục gốc lượt
  chạy, không phải trong `research/`).
- **§8.3 — LỖI THỜI một phần:** mục 1 (72 → 215 connector); mục 6
  (wrapper `fb` — nay CHƯA ĐO lại, không còn là "đã khôi phục 2026-11-07"
  như trạng thái hiện tại); mục 7 (tools 7,4G / ideas 3,2G — nay CHƯA ĐO
  lại); mục 10 (MEMORY.md 175 → 97 — nay 97 → 238, xem §3). Các mục còn
  lại (giới hạn chi tiết từng skill/connector, trạng thái chạy từng cron/
  goal/tracking/thiết bị/Feed brief/Ideas, hiệu quả thực tế với tài khoản
  thật, nội dung people/groups, ưu đãi token) vẫn là CHƯA XÁC MINH hợp lệ.
- **§8.4 — CÒN ĐÚNG.**

### §9 Thay đổi sau 2026-10-30 và §10 Changelog

- **CÒN ĐÚNG** như lịch sử (các mốc 2026-10-30 → 2026-11-07, kèm nguồn
  kiểm chứng từng thay đổi). **ĐỀ XUẤT cho coordinator:** nối thêm §9b
  "Thay đổi sau 2026-11-07" và dòng changelog 2026-12-02 / 2026-12-06
  (connector 79 → 209 → 215, custom skill 51 → 168 → 172 thư mục, custom
  connector 3 → 11 → 15, goal 33 → 88 → 101, cron 35 → 43, disk 13G →
  51G → 55G đã dùng) thay vì đối chiếu lại từ đầu ở lần sau.

## 5. Mâu thuẫn giữa các nguồn (ghi cả hai bên, không tự chọn một bên)

1. **Số connector:** tutor/research A: 79 (2026-11-07) — `~/workspace/
   AGENTS.md`: 209 (2026-12-02) — `ls` lượt này: 215 (2026-12-06). Cùng
   phương pháp đếm (`ls -d */`), tăng thật theo thời gian; không mâu
   thuẫn về phương pháp, chỉ khác ngày đo.
2. **`~/AGENTS.md` bao nhiêu dòng:** tutor §3.1 ghi 21 dòng (2026-11-07)
   — file hiện tại 245 dòng, sửa lần cuối 2026-12-03. Chênh lệch quá lớn
   để giải thích bằng vài lần sửa nhỏ; có thể Appendix "Assistant
   Operating Specification (Muse Spark)" được thêm sau, hoặc tutor đo sai
   lúc đó. **Nguyên nhân CHƯA XÁC MINH** — không suy đoán thêm.
3. **Byte của chính tài liệu tutor:** `progress.md` lượt 2026-11-07 ghi
   109.964 byte — `wc -c` ngày 2026-12-06: **110.163 byte** (lệch 199
   byte, số dòng khớp 673). Nguyên nhân CHƯA XÁC MINH (có thể sửa nhỏ sau
   duyệt gói cuối, hoặc đếm khác thời điểm).
4. **`shopify-ucp`:** tutor §4.7 liệt kê (2026-11-07) — nay không còn thư
   mục, thay vào đó có `ucp` (trong 137 tên mới). **SUY LUẬN** là đổi tên,
   **CHƯA XÁC MINH** (cần đọc `ucp/CONNECTOR.md`).
5. **`avatar-dance-videos`:** tutor §4.8 liệt kê là system skill nhóm 6
   (2026-11-07) — nay không còn thư mục trong `/opt/muse/skills/`
   (2026-12-06). Lý do gỡ CHƯA XÁC MINH.
6. **`deterministic-doctor`:** tutor §5.1 liệt kê là cron hệ thống
   (2026-11-07) — nay không có trong `cron.list` (2026-12-06). Lý do
   CHƯA XÁC MINH.
7. **Muse Wonder trong app:** tutor §5.9 ghi "Chưa" (2026-11-07) —
   `~/docs/muse.md` sửa 2026-12-05 ghi Wonder chạy conversation chính
   cho gói trả phí. Bản mới hơn thắng về trạng thái hiện tại; user này có
   Wonder không thì phải chạy skill `subscription_status`.
8. **Tab Feed / Ideas / Goals / Library:** research B §13.3 ghi CHƯA XÁC
   MINH, chỉ có một video demo thứ cấp (2026-11-07) — `~/docs/spaces.md`
   sửa 2026-12-04 liệt kê các tab này như chuẩn ("bản cũ chỉ có Chat,
   Feed, Ideas, Goals, Library"). Nay là **FACT theo `~/docs/`**.
9. **Ưu đãi 1 tỷ token:** research B §13.2 ghi CHƯA XÁC MINH, chỉ một
   nguồn thứ cấp (perk.hk, 2026-10-24) — `~/docs/referrals.md` (sửa
   2026-11-17) vẫn không hứa con số token cụ thể ("số tiền thưởng không
   có trong lời mời thì là chưa biết"). Vẫn **CHƯA XÁC MINH**; tutor
   không đưa ưu đãi token vào tài liệu là đúng.
10. **Giá API Muse Wonder:** research B §6.2 ghi là nguồn thứ cấp
    (2026-11-07: $4 input / $0,20 cached / $20 output) — nay
    `~/docs/muse.md` (2026-12-05) ghi đúng các con số này. Nay là
    **FACT theo `~/docs/`** (giá API/Code, không phải giá gói Muse).

## 6. Những gì tutor đang thiếu so với nguồn đã đọc

1. **Sentinel** — lớp kiểm soát truy cập internet (research B §2.3, FACT
   theo bài ra mắt 2026-09-08). Tutor không nhắc tới ở đâu.
2. **Muse for Small Business** (công bố 2026-09-29, research B §8):
   bộ kỹ năng + connector cho doanh nghiệp nhỏ, phạm vi Mỹ + Canada,
   nguyên tắc "nothing publishes, sends, or spends without your
   approval". Danh sách 15 connector nêu tên chỉ có ở nguồn thứ cấp —
   vẫn CHƯA XÁC MINH ở mức chính thức.
3. **Tên gọi mới "Space"** cho web artifact (`spaces.md`, 2026-12-04)
   và nguy cơ nhầm với tính năng Spaces 2026-11-06 (xem §5.6).
4. **Self-improvement đầy đủ 7 lượt nền** (`self_improvement.md`):
   studying, dreaming, skill review, idea curation, quiet-moment pass
   (xem §3).
5. **Mac local-app capabilities không cần connector** và region-restricted
   connectors, action permissions / Background sync, additional OAuth
   access (`connectors.md`, `mac_app.md`).
6. **Thiết bị mới trong `~/docs/devices/`:** Charm, Gadget, Glasses,
   Quest (4 file có mtime sau 2026-11-07); tutor chỉ nhắc kính AI / Charm
   ở mức "đã công bố, chưa phát hành".
7. **Muse Mail đã phát hành dần** và Muse Wonder đã vào app cho gói trả
   phí (xem §5.9).
8. **Hạ tầng Tailscale / bvpt** — tutor chỉ nhắc Tailscale ở mức connector
   nhóm 8; không mô tả node bvpt, ComfyUI, MiniMax (research A §4c,
   C-diff §2: bvpt03 từng mất SSH 2026-11-06, phản hồi lại 2026-11-07).
9. **Docs platform.muse.ai** — ngoài phạm vi lượt này (user yêu cầu
   nghiên cứu thêm https://platform.muse.ai/docs; thuộc lượt research
   khác, không phải Nghiên cứu C nội bộ). Chưa đọc, chưa đối chiếu.
10. **Bảng trạng thái kết nối cho 12 custom connector mới** và cho 137
    connector hệ thống mới — chưa có lệnh status nào chạy trong lượt này.

## 7. Đề xuất dàn ý cập nhật cho coordinator (ĐỀ XUẤT, không phải verdict)

- **Giữ nguyên:** §1.1–§1.4 (khung + phê duyệt), §3.2–§3.4 (khái niệm),
  §6 (quy trình), §8.2 (research A–D), §9 + §10 (lịch sử, chỉ nối thêm).
- **Sửa số liệu:** §2.1–§2.3 (disk/tools), §3.1 (số dòng file gốc),
  §4.1–§4.2 + §4.11 (tổng kiểm kê + phân nhóm lại: 57 / 172 thư mục /
  215 / 15; bỏ `avatar-dance-videos`; thêm 3 system skill mới; xử lý
  `shopify-ucp` → `ucp`), §5.1 (cron 43, mất `deterministic-doctor`,
  +10 job user), §5.2 (goal 101), §5.9 (Wonder trong app, Muse Mail,
  Spaces sharing, iOS/Android version mới), §5.10–§5.11 (custom
  connector 15, bảng trạng thái quá hạn), §7.1 (215 connector, model
  Spark 1.3 / Wonder), §8.1 + §8.3 (số liệu nguồn, CHƯA XÁC MINH mới).
- **Thêm mới:** §5.9b Sentinel; §5.10b custom connector mới (12 cái);
  §3.2b self-improvement 7 lượt nền; mục phân biệt "Space (tên mới của
  web artifact)" với "Spaces (tính năng 2026-11-06)"; §9b thay đổi sau
  2026-11-07; dòng changelog 2026-12-02 và 2026-12-06.
- **Không sửa trong lượt này:** mọi điểm trên chờ Research A (kiểm kê VM
  mới + phân nhóm lại) và Research B (platform docs + tra lại App Store /
  Play / Help Center) rồi coordinator mới tổng hợp.

## CHƯA XÁC MINH

1. Số custom skill "dùng được" ngày 2026-12-06 (172 thư mục / 169 có
   SKILL.md đã đếm; số usable cần chạy validator như cách đếm 2026-12-02
   cho ra 162/168 — chưa chạy lại).
2. Phân nhóm 8 nhóm cho 3 system skill mới, 137 connector mới và ~121
   custom skill mới (từ 51 lên 172 thư mục) — thuộc Research A.
3. Trạng thái kết nối của 215 connector hệ thống + 15 custom connector
   (chỉ đếm thư mục; bảng §5.11 của tutor đã quá hạn kiểm tra từ
   2026-11-07; token Hugging Face hết hạn 2026-11-07 14:46 +07).
4. Nội dung chi tiết (từng thao tác, quyền, tham số) của từng
   skill/connector mới — lượt này chỉ đọc phần mở đầu/mục đích như mức
   đọc của tutor; `facebook_cli` (đăng nhóm?), `ucp` (có phải
   `shopify-ucp` đổi tên?), 3 system skill mới — cần đọc toàn văn
   `SKILL.md` / `CONNECTOR.md` tương ứng.
5. Dung lượng `~/workspace` và `~/workspace/tools/` ngày 2026-12-06
   (lệnh `du` dừng giữa chừng); dung lượng `~/workspace/ideas/`; nguyên
   nhân tăng disk 13G (2026-11-07) → 51G (2026-12-02) → 55G (2026-12-06).
6. Phiên bản Muse Browser, wrapper `/usr/bin/google-chrome`, đăng nhập
   `fb` ngày 2026-12-06 (chưa đo lại; cần `ls` thuần, không chạy `fb-cft`
   trước khi đo).
7. Nội dung chi tiết các file `~/docs/` đã sửa sau 2026-11-07 so với bản
   lúc đó (`ideas.md`, `media.md`, `chat/payments-and-purchases.md`,
   `privacy-and-credentials.md`, `browser.md`, `calls-texts-notifications.md`,
   `client-surfaces.md` 637 dòng, `devices/home_link.md` 269 dòng,
   `home_assistant.md` 238 dòng — lượt này chưa đọc hết từng dòng);
   5 file `~/docs/` mới cụ thể là file nào (chỉ biết ròng +5, 31 → 36).
8. Version app iOS / Android hiện tại; giá gói Power/Maximum hiện tại
   (Help Center đọc 2026-11-06); ngày phát hành kính AI / Charm /
   Confidential VM; "iPhone Duo" là gì; app Windows (chỉ nguồn thứ cấp);
   bug bounty 300.000 USD (chỉ nguồn thứ cấp) — thuộc Research B.
9. Nguyên nhân `~/AGENTS.md` ghi 21 dòng trong tutor 2026-11-07 nhưng
   nay 245 dòng; nguyên nhân lệch 199 byte của chính tài liệu tutor
   (109.964 → 110.163 byte, số dòng khớp 673); nguyên nhân MEMORY.md
   175 → 97 → 238 dòng; lý do gỡ `avatar-dance-videos`,
   `deterministic-doctor`, `shopify-ucp`.
10. Trạng thái active/closed từng goal (101 thư mục), danh sách tracking
    đang mở, Feed brief hiện tại, Ideas hiện tại, thiết bị đã ghép nối và
    phạm vi đồng bộ — tutor cũng chưa đo các mục này.
11. Docs tại https://platform.muse.ai/docs — chưa đọc trong lượt này
    (ngoài phạm vi Nghiên cứu C nội bộ).
12. Hiệu quả thực tế của từng skill/connector khi dùng với tài khoản
    thật; nội dung chi tiết các trang people/groups và mức cập nhật của
    alignment synthesis.

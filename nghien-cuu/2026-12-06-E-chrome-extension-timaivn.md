# Nghiên cứu E — Extension Muse for Chrome qua MuseLink (timaivn): vì sao platform.muse.ai bị chặn, và các cách nâng cấp / custom

- **Ngày tra cứu:** 2026-12-06
- **Vai trò file này:** chỉ đọc và phân tích (Nghiên cứu E). Không thay đổi gì trên timaivn, không cài/gỡ extension, không đổi setting Chrome, không tạo mailbox hay file nào trên timaivn.
- **Nhãn bằng chứng:** FACT / SUY LUẬN / CHƯA XÁC MINH (theo quy ước của `~/workspace/musAI/AGENTS.md`).
- **Bối cảnh:** trang https://platform.muse.ai/docs bị chặn trên Muse for Chrome với lỗi ERR_BLOCKED_BY_CLIENT ("blocked by an extension"). Ảnh chụp của user 2026-12-06 11:46 cho thấy: chrome://policy "No policies set"; extension Muse ID `jnakhhjmpmoohbjgfccbcfoifnmbdjd` version 2.1.30, mục Site access liệt kê agent.meta.ai, hatch.club, hatch.ecto1.ai, hatch.meta.ai, muse.ai, production.museai.com — KHÔNG có platform.muse.ai, các toggle từng site đều đang tắt. Không có ô "Add a new site" trên trang detail (user xác nhận 11:48). Tiền lệ: ngày 2026-12-01 lỗi tương tự với agent.meta.ai đã sửa bằng cách bật toggle xám bên cạnh dòng https://agent.meta.ai/* — nhưng lần này domain cần mở không có trong danh sách.

## 0. Phương pháp và đường dẫn đã đọc trên timaivn

Kết nối: connector `custom.muse-local-files-timaivn`, helper `~/workspace/custom-connectors/custom.muse-local-files-timaivn/bin/client.py` (đọc kỹ `CONNECTOR.md` trước khi làm). `roots` lúc 11:49 +07: root duy nhất `root` (read/search/write), `exec: false`, version 1 — đúng như task giao, exec không chạy được trên timaivn nên không thử.

Các đường dẫn đã list/read qua MuseLink (chỉ đọc):

| Đường dẫn trên timaivn | Kết quả |
|---|---|
| `home/phongpheo/.config/google-chrome` (list) | 403 `file access denied` |
| `home/phongpheo/.config/google-chrome/Default` (list) | 403 `file access denied` |
| `home/phongpheo/.config/google-chrome/Default/Extensions/jnakhhjmpmoohbjgfccbcfoifnmbdjd/2.1.30/manifest.json` (read, 1 lần) | 403 `file access denied` |
| `home/phongpheo/.config/chromium` (list) | 403 `file access denied` |
| `home/phongpheo/.config` (list) | OK — thấy `chrome-fb-2222`, `google-chrome-for-testing`, `google-chrome-headless`, KHÔNG thấy `google-chrome` trong danh sách trả về |
| `home/phongpheo/.config/google-chrome-for-testing` (list) | OK — chỉ có `Crash Reports` |
| `home/phongpheo/.config/google-chrome-headless` (list) | OK — rỗng |
| `home/phongpheo/.config/chrome-fb-2222` (list) | OK — profile Chrome đầy đủ (Default, Local State, Variations…) |
| `home/phongpheo/.config/chrome-fb-2222/Default/Extensions` (list) | OK — chỉ 2 extension: `ghbmnnjooekpmoecnnnilnnbdlolhkhi` (Google Docs Offline), `nmmhkkegccagdldgiimedpiccmgmieda` (Google Wallet). KHÔNG có extension Muse. |
| `home/phongpheo/.var/app/com.google.Chrome/config/google-chrome` (list) | OK — chỉ có `NativeMessagingHosts`, không phải profile thật |
| `home/phongpheo/snap` (list) | 404 `not a directory` (không tồn tại) |
| `home/phongpheo/.config/does-not-exist-xyz` (list, đối chứng) | 404 `not a directory` |
| Search theo tên `jnakhhjmpmoohbjgfccbcfoifnmbdjd` (2 lần) | 0 hit, `complete: false`, scope `partial` — chỉ mục chưa đầy đủ, không kết luận được |

**Điểm mấu chốt về 403:** đường dẫn không tồn tại trả 404, còn `google-chrome` trả 403 ở cả list và read — tức thư mục profile thật CÓ tồn tại nhưng agent MuseLink trên timaivn từ chối truy cập nó (không phân biệt được từ ngoài là do agent chặn hay do quyền filesystem; ghi đúng như đo được). Hệ quả: **manifest.json của extension Muse KHÔNG đọc được qua MuseLink** — mọi khẳng định về manifest dưới đây đều lấy từ bản public trên Chrome Web Store (qua trang mirror, xem §2), không phải từ file trên máy user.

File Preferences của Chrome profile: KHÔNG đọc (nằm trong thư mục profile thật đang bị 403; profile duy nhất đọc được là chrome-fb-2222, mà profile đó không cài extension Muse nên không có setting liên quan). Không secret, token, cookie hay dữ liệu cá nhân nào được copy vào file này.

## 1. Extension Muse for Chrome là gì (FACT, nguồn công khai)

- Tên trên Store: **"Muse from Meta"**, publisher **Meta Platforms, Inc.**, website https://muse.ai, Store ID `jnakhhjmpmoohbjgfccbcfoifnmbdjd`, category Tools.
- Công bố: Alexandr Wang (Chief AI Officer của Meta) đăng trên X ngày 2026-11-20 ("muse chrome extension, available now!"); TestingCatalog phát hiện listing từ 13/11/2026; đã có 200.000 user lúc công bố.
- Chức năng: mở Muse trong side panel của Chrome, làm việc trên các site user đã đăng nhập, mở tab của nó trong một tab group riêng và chỉ hành động trong các tab đó; phím tắt Alt+Shift+C; yêu cầu Chrome 137 trở lên.
- Giới hạn theo Meta (nguồn thứ cấp — Digital Trends qua i10x.ai / riglabs.ai, 2026-11-20–23): Muse không thấy mật khẩu đã lưu, lịch sử duyệt web hay setting Chrome; mật khẩu trên trang bị gỡ khỏi text trước khi Muse đọc.

## 2. Manifest của bản public trên Store (FACT — đọc từ bản public, KHÔNG phải từ máy user)

Nguồn: trang mirror Chrome Web Store (broext / pixelstech), crawl ngày 2026-12-06 04:51 UTC, ghi rõ "Read from the published package, version 2.1.41, on Dec 5, 2026" — https://sudoku.pixelstech.net/extensions/chrome/jnakhhjmpmoohbjgfccbcfoifnmbdjd

- **Version trên Store lúc tra cứu: 2.1.41, cập nhật 2026-12-05.** Lịch sử version: 2.1.9 (20/11), 2.1.12 (22/11), 2.1.23 (02/12), 2.1.30 (04/12), 2.1.41 (05/12). **Bản user đang cài là 2.1.30 — cũ hơn Store 1 version.**
- **Websites (host_permissions khai báo): agent.meta.ai, hatch.club, hatch.ecto1.ai, hatch.meta.ai, muse.ai, production.museai.com — KHÔNG có platform.muse.ai, ngay cả ở bản mới nhất 2.1.41.** Khớp chính xác 6 site trong ảnh chụp của user.
- **Permissions khai báo (nguyên văn từ trang mirror):** "Attach the browser debugger to your tabs", "See the address and title of your open tabs", "See which pages you navigate to", **"Block or redirect network requests"**, "Talk to programs installed on your computer", "Organise tab groups", "Store its own data", "Schedule background tasks", "Open a side panel", "Add items to the right-click menu". "May ask for later: Manage your other extensions".
- Users: 900.000, rating 4.6 (322 ratings) lúc tra cứu.

## 3. Cơ chế site access của Chrome MV3 (FACT — nguồn công khai, tra cứu 2026-12-06)

Nguồn: MV3 Extension Dev Hub — "Host Permissions & Site Access" và "Handling User-Restricted Site Access" (mv3-extension.com); Extension.js — "Build an ad blocker"; Host-Tracker — "ERR_BLOCKED_BY_CLIENT: what it means and how to fix it"; RunXBuild và SpeedTestHQ về cùng lỗi.

- **Manifest `host_permissions` chỉ là "yêu cầu", setting site-access của user mới là "quyết định".** "On all sites" cấp hết những gì manifest xin; "On specific sites" chỉ cấp phần giao nhau giữa manifest và danh sách của user; "On click" không cấp gì bền vững — bấm icon extension trên một site thì cấp site đó cho tab đó tới khi điều hướng (cơ chế tương đương `activeTab`), kể cả khi manifest không khai `activeTab`.
- **Không có ô "Add a new site" để gõ tay một domain bất kỳ.** User chỉ cấp quyền cho site bằng cách bấm icon extension khi đang ở site đó (grant tạm thời cho tab), hoặc bật/tắt toggle của các site ĐÃ CÓ trong danh sách ở trang detail. Một domain không nằm trong `host_permissions` của manifest thì không thể đưa vào danh sách "automatically allow" bằng tay.
- **ERR_BLOCKED_BY_CLIENT (mã -20) nghĩa là request bị hủy trước khi rời khỏi máy**, bởi một extension dùng webRequest / declarativeNetRequest với rule chặn khớp URL. Khi rule chặn `main_frame` (điều hướng top-level), Chrome hiện đúng trang lỗi "This page has been blocked by an extension" + mã ERR_BLOCKED_BY_CLIENT.
- **Điểm quan trọng — DNR rule chỉ có tác dụng khi extension có host permission bao phủ site đó.** Extension.js: "Chrome needs a host permission that covers the site. Without it the rule is a silent no-op" (không có host permission thì rule chặn lặng lẽ không có tác dụng, trang vẫn load bình thường).
- **Cách chẩn đoán chuẩn (các nguồn trên đều đồng ý):** mở trang trong cửa sổ Ẩn danh (extension tắt mặc định) — mở được thì chắc chắn do extension; rồi tắt từng extension trên chrome://extensions và load lại để tìm thủ phạm; xem tab Network trong DevTools (F12) để biết request nào bị chặn.

## 4. Kết luận nguyên nhân chặn (phân biệt FACT và SUY LUẬN)

**FACT:**
- `platform.muse.ai` không nằm trong `host_permissions` của extension Muse — cả bản user đang cài (2.1.30, theo ảnh chụp) lẫn bản mới nhất trên Store (2.1.41, theo bản public). Vì vậy không có toggle nào để bật cho domain này, và không có cách nào trong giao diện Chrome để thêm nó vào danh sách "automatically allow" của extension Muse.
- Không có policy tổ chức nào chặn (chrome://policy: "No policies set", ảnh chụp của user).
- Manifest thật trên máy user chưa đọc được (403 qua MuseLink), nên không xác minh được extension có rule DNR nào nhắm tới platform.muse.ai hay không.

**SUY LUẬN (khả năng cao nhất): extension Muse KHÔNG PHẢI là thủ phạm chặn trực tiếp.**
- Lý do: để một DNR rule chặn được `platform.muse.ai`, extension phải có host permission bao phủ site đó — mà nó không có. Rule (nếu có) sẽ là silent no-op. Quyền "Block or redirect network requests" trong manifest chỉ là khả năng khai báo, không phải bằng chứng nó chặn domain này.
- Thủ phạm khả năng cao hơn: **một extension khác trên Chrome của user (chặn quảng cáo / bảo mật / VPN / bảo mật doanh nghiệp)** có filter rule khớp URL platform.muse.ai hoặc đường dẫn docs. Nhưng danh sách extension đầy đủ của user chưa từng được xem, nên thủ phạm cụ thể là CHƯA XÁC MINH.
- Giả thuyết thay thế (chưa xác minh cơ chế): tab của browser task do extension Muse quản lý (tab group riêng) điều hướng tới một origin ngoài danh sách host được cấp, khiến điều hướng thất bại — nhưng cơ chế này bình thường không sinh ra ERR_BLOCKED_BY_CLIENT, nên đây chỉ là giả thuyết yếu, cần kiểm chứng bằng test Ẩn danh ở §5 cách 2.

**Điểm khác biệt cốt lõi với tiền lệ 2026-12-01:** lần đó domain agent.meta.ai ĐÃ CÓ trong danh sách, chỉ bị toggle tắt — bật toggle là xong. Lần này platform.muse.ai KHÔNG CÓ trong danh sách nên không có toggle để bật; cách sửa của lần trước không áp dụng được.

## 5. Các cách nâng cấp / custom — KHÔNG thực hiện cách nào trong lượt này

| # | Cách làm | Ai làm | Rủi ro / lưu ý | Phê duyệt |
|---|---|---|---|---|
| 1 | **Bấm icon extension Muse khi đang ở tab platform.muse.ai/docs** (grant tạm thời kiểu activeTab cho tab đó), rồi load lại trang | User bấm tay trên Chrome của mình | Grant hết khi tab điều hướng sang origin khác hoặc đóng tab — phải làm lại mỗi phiên; có thể không sửa được gì nếu thủ phạm là extension khác | Không cần phê duyệt (hành động của user), nhưng báo kết quả lại để ghi nhận |
| 2 | **Tìm đúng thủ phạm rồi allow-list trong chính nó:** (a) mở docs trong cửa sổ Ẩn danh để xác nhận do extension; (b) tắt từng extension trên chrome://extensions, load lại sau mỗi lần, tìm ra cái nào tắt xong thì trang mở được; (c) allow-list `platform.muse.ai` trong extension đó (vd uBlock: bấm icon → tắt chặn trên site này) | User bấm tay | An toàn với browser; chỉ tốn thời gian thử từng extension. Cần xem danh sách extension đầy đủ của user (chưa từng được chụp) | Không cần phê duyệt (hành động của user trên máy mình) |
| 3 | **Cập nhật extension Muse lên 2.1.41** (chrome://extensions → Update, hoặc gỡ rồi cài lại từ Web Store) | User bấm tay | Rủi ro thấp; **nhưng bản 2.1.41 vẫn khai báo đúng 6 host cũ, KHÔNG có platform.muse.ai** — cập nhật một mình không mở được domain này | Không cần phê duyệt (hành động của user), nhưng đừng kỳ vọng nó sửa được lỗi này |
| 4 | **Chờ / đề nghị Meta thêm platform.muse.ai vào host_permissions** ở bản phát hành sau (vd `https://platform.muse.ai/*`) | Meta phát hành; user chỉ có thể gửi phản hồi qua Help Center / Store (kênh cụ thể CHƯA XÁC MINH) | Không có cách nào từ phía user ép được; thời gian không biết trước; Store đang ở 2.1.41 vẫn chưa có | Cần phê duyệt riêng nếu muốn gửi phản hồi / yêu cầu chính thức thay user |
| 5 | **Load unpacked bản sửa manifest** (lấy CRX public, sửa `host_permissions` thêm platform.muse.ai, bật Developer mode → Load unpacked) | User hoặc agent — CHỈ khi user duyệt riêng | **Rủi ro cao, không khuyến nghị vội:** mất chữ ký Meta; bản unpacked không tự cập nhật theo Store (kẹt ở version cũ, lỡ bản vá bảo mật); có thể gãy native messaging / đăng nhập side panel; extension có quyền debugger (rất mạnh) nên bản sửa là rủi ro bảo mật nếu nguồn CRX không sạch; có thể vi phạm điều khoản Store / Meta | **BẮT BUỘC phê duyệt riêng nêu rõ cách này** — chưa duyệt thì không làm |
| 6 | **Đọc docs platform bằng đường khác, không qua extension Muse** (cloud browser cho trang docs công khai này, hoặc đọc text qua search/fetch) | Agent, theo phê duyệt | Đi ngược chỉ đạo "dùng Muse for Chrome" của user cho lượt này — user đã chọn đường allow-list trên Chrome thay vì cloud (11:25 +07) nên chỉ làm khi user đổi ý | **Cần phê duyệt riêng** (user đã từ chối ngầm đường này ở lựa chọn trước) |

## 6. Đề xuất thứ tự thử (đề xuất, không phải hành động)

1. Cách 2 trước (test Ẩn danh 30 giây → xác nhận có phải do extension; rồi tắt từng extension để tìm thủ phạm) — vì nó xác định đúng thủ phạm thay vì đoán.
2. Song song: cách 1 (bấm icon extension Muse trên tab docs) — rẻ, làm trong 10 giây.
3. Cách 3 (update lên 2.1.41) làm luôn cho sạch, nhưng không kỳ vọng sửa lỗi này.
4. Nếu cách 1+2 đều thất bại: cân nhắc cách 4 (gửi phản hồi cho Meta) hoặc cách 6 (đọc docs bằng đường khác, cần duyệt lại).
5. Cách 5 chỉ xem xét sau cùng, khi các cách trên đều thất bại và user vẫn cần mở docs trong chính Muse for Chrome.

## CHƯA XÁC MINH

- Nội dung thật của `manifest.json` trên máy user (version, `host_permissions`, `declarativeNetRequest` / rulesets, `content_scripts`, `externally_connectable`, `update_url`) — bị chặn 403 qua MuseLink ở cả list và read; chỉ có bản public 2.1.41 từ Store mirror làm nguồn thay thế.
- Extension nào đã chặn request tới platform.muse.ai (danh sách extension đầy đủ trên Chrome của user chưa từng được xem; chỉ biết extension Muse và 2 extension trong profile chrome-fb-2222).
- Cơ chế chính xác khiến điều hướng tới platform.muse.ai sinh ERR_BLOCKED_BY_CLIENT trong tab do extension Muse quản lý (giả thuyết ở §4 chưa được kiểm chứng bằng test Ẩn danh).
- Meta có kế hoạch thêm platform.muse.ai vào host_permissions của extension Muse ở bản sau không; kênh gửi phản hồi / yêu cầu chính thức tới Meta là kênh nào.
- File Preferences của profile Chrome thật có setting nào liên quan platform.muse.ai hay extension này không (nằm trong thư mục bị 403; không đọc được, không copy secret/token/cookie).
- Search index của MuseLink trên timaivn đang `partial` — kết quả search 0 hit cho ID extension không chứng minh được extension không có trên máy.
- Vì sao agent MuseLink từ chối truy cập `~/.config/google-chrome` trong khi vẫn list được `chrome-fb-2222` (chưa rõ là policy chặn của agent hay quyền filesystem — chỉ ghi đúng mã lỗi đo được: 403 vs 404).

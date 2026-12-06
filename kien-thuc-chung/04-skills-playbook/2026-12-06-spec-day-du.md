# 04 — Skills / playbook (spec đầy đủ, v1)

- **Chủ đề:** Skills (playbook) của MuseAI — định nghĩa, skill hệ thống, custom skill trên VM này (cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta — xem quy ước D-Q1 ở dưới), mâu thuẫn thuật ngữ "custom skill", bảng phân nhóm 8 nhóm của tutor (LỖI THỜI), trùng tên system ↔ custom, phân biệt với skills của Muse Code.
- **Ngày tra cứu:** 2026-12-06.
- **Nguồn chính đã đọc:** `~/workspace/musAI/AGENTS.md` · `~/workspace/musAI/GLOSSARY.md` · outline `~/workspace/musAI/nghien-cuu/2026-12-06-spec-outline.md` (§4) · A `~/workspace/musAI/nghien-cuu/2026-12-06-A-kiem-ke-vm.md` (§0, §1, §2, §9) · B `~/workspace/musAI/nghien-cuu/2026-12-06-B-platform-muse-ai-docs.md` (§4, §8) · C `~/workspace/musAI/nghien-cuu/2026-12-06-C-docs-noi-bo-va-tutor-diff.md` (§0.2, §4, §5) · tài liệu tutor `~/workspace/tutor/kien-truc-he-thong-muse-ai.md` (§4.1–§4.11, đo 2026-11-07) · `~/workspace/AGENTS.md` (mục Custom skills, snapshot 2026-12-02).
- **Trạng thái:** spec v1, chờ phê duyệt cuối ở checkpoint 2. Mọi con số kèm ngày đo 2026-12-06; số nào chưa kiểm chứng được gắn nhãn CHƯA XÁC MINH / NGUỒN-THỨ-CẤP / SUY LUẬN ngay trong câu.
- **Phạm vi:** chỉ nhóm 04 (skills). Connector thuộc nhóm 05 (trỏ sang, không viết lại ở đây); cron/hooks/subagent thuộc nhóm 06; Muse Mail, gói đăng ký, client surfaces thuộc nhóm 01.

## Quy ước đọc — quyết định D-Q1 về từ "custom skill" (đã chốt, không hỏi lại)

Trong toàn bộ file này, **mỗi lần dùng từ "custom skill" đều mang nghĩa nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta** — cụ thể: custom skill là file `SKILL.md` + `skill.yaml` trong `~/workspace/custom-skills/`, do user/Muse viết thêm, agent đọc và làm theo; đây là **cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta (Meta: skills do Meta phát triển, đã có sẵn)**. Quy ước này (quyết định D-Q1, chốt ngày 2026-12-06) áp dụng cho mọi lần xuất hiện của từ "custom skill" trong file này, kể cả trong tiêu đề, bảng và danh sách; chi tiết hai phía của mâu thuẫn thuật ngữ xem §4.4. Ghi chú mâu thuẫn trong `GLOSSARY.md` đã được coordinator cập nhật theo D-Q1 ngày 2026-12-06 (xem mục CHƯA XÁC MINH số 10, đã xử lý).

Nhãn bằng chứng dùng chung với tài liệu tutor (theo `~/workspace/musAI/AGENTS.md` + `GLOSSARY.md`): FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH. Nguồn thứ cấp được ghi rõ là NGUỒN-THỨ-CẤP. Ví dụ trong file này dùng dữ liệu giả và ghi rõ là ví dụ.

## 4.1 Định nghĩa + cách đọc

**Skill là playbook có sẵn cho một loại việc** (FACT, `GLOSSARY.md`, mục Skill). Ví dụ (dữ liệu giả, chỉ để minh hoạ cách đọc): người dùng nhờ "đặt vé máy bay đi Đà Nẵng cuối tuần này" thì skill `flight-booking` là playbook cho loại việc đó; người dùng nhờ "làm một tập podcast tin sáng" thì skill `generate_podcast` là playbook cho loại việc đó.

**Định nghĩa sống trong file `SKILL.md` của skill đó — đọc file gốc trước khi dùng, không dùng tóm tắt từ trí nhớ** (FACT, `GLOSSARY.md`, mục Skill; `~/workspace/musAI/AGENTS.md`, mục Commands; `~/workspace/AGENTS.md`, mục Custom skills: "read its `SKILL.md` before invoking it, and follow that file, not a summary from memory"). Quy tắc này áp dụng cho cả system skill và custom skill (cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta — xem quy ước D-Q1 ở đầu file).

**Nơi sống của hai loại skill** (FACT, `GLOSSARY.md`):

- **System skill** — skill đi kèm hệ thống, sống ở `/opt/muse/skills/`.
- **Custom skill** (cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta — xem quy ước D-Q1 ở đầu file) — skill cài thêm cho user này, sống ở `~/workspace/custom-skills/` (số nhiều; đường dẫn số ít `~/workspace/custom-skill` đã gỡ ngày 2026-10-27, không tạo lại — theo `GLOSSARY.md` và `~/workspace/AGENTS.md`).

**Cách tìm một skill:** dùng skill search theo tác vụ, hoặc `ls ~/workspace/custom-skills/` đối với custom skill (cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta — xem quy ước D-Q1 ở đầu file) và `ls /opt/muse/skills/` đối với system skill (theo `~/workspace/musAI/AGENTS.md`, mục Commands). Không bịa tên skill: tên nào không có trong listing đó hoặc trong skill search thì không được coi là đã cài (theo `~/workspace/AGENTS.md`, mục Custom skills).

## 4.2 System skills: 57 (đo 2026-12-06)

**FACT (đo 2026-12-06, A §0/§1; đếm lại bằng lệnh thật trong lượt viết spec này, khớp A): 57 thư mục, 57/57 có `SKILL.md`.** Lệnh: `ls -d /opt/muse/skills/*/ | wc -l` → 57; `ls /opt/muse/skills/*/SKILL.md | wc -l` → 57. **Không đổi so với snapshot 2026-12-02** (57/57 — A §0; `~/workspace/AGENTS.md`, snapshot 2026-12-02 ~07:15).

**Danh sách 57 tên** (FACT, A §1, đo 2026-12-06). Mục đích 1 dòng của từng skill **không copy vào spec** — xem bảng đầy đủ 57 dòng ở A §1 (mục đích lấy từ `description` trong frontmatter của `SKILL.md`, nếu không có thì từ đoạn mở đầu, cắt ở 280 ký tự).

| # | Skill | Skill | Skill |
|---|---|---|---|
| 1–3 | `advertising-campaigns` | `business-finance` | `custom-connector-setup` |
| 4–6 | `customer-outreach` | `device-data` | `documents` |
| 7–9 | `email-management` | `event-tickets` | `file-hosting` |
| 10–12 | `financial-planning` | `fitness-tracking` | `flight-booking` |
| 13–15 | `flight-tracking` | `forget` | `form-design` |
| 16–18 | `generate_podcast` | `goals` | `groceries` |
| 19–21 | `health-review` | `home-control` | `home-search` |
| 22–24 | `hotel-booking` | `image-search` | `knowledge-organization` |
| 25–27 | `live-page-checks` | `marketplaces` | `media-library` |
| 28–30 | `meeting-follow-up` | `messaging` | `mortgage-comparison` |
| 31–33 | `muse-early-access` | `muse-feedback` | `muse_db` |
| 34–36 | `music-discovery` | `place-discovery` | `proactive-work` |
| 37–39 | `remember-products` | `restaurant-reservations` | `scheduling` |
| 40–42 | `self-awareness` | `share-ideas` | `shopping` |
| 43–45 | `smb-product-shots` | `social-content-performance` | `social-publishing` |
| 46–48 | `spoken-audio` | `store-operations` | `style-tryon` |
| 49–51 | `subscription-status` | `task-management` | `transcribe-recordings` |
| 52–54 | `translation` | `trip-planning` | `trip-transport` |
| 55–57 | `wearables-comms` | `wide-research` | `workout-planning` |

**Thay đổi so với tài liệu tutor (đo 2026-11-07: 56 system skill) — FACT đối chiếu tên bằng `ls` (C §4): thêm 3, bớt 1, net 56 → 57.**

- Thêm 3 (không có trong bảng tutor §4.3–§4.10): `proactive-work`, `remember-products`, `transcribe-recordings`.
- Bớt 1: `avatar-dance-videos` (tutor §4.8 liệt kê ở nhóm 6, nay không còn thư mục trong `/opt/muse/skills/` ngày 2026-12-06 — C §4).
- **Lý do thêm/bớt CHƯA XÁC MINH** (C §4: cần đọc `SKILL.md` của 3 skill mới + lịch sử thay đổi).

**Giới hạn đọc: chi tiết từng thao tác / quyền / tham số của từng system skill là CHƯA XÁC MINH** (A §1: lượt kiểm kê chỉ đọc phần mở đầu `SKILL.md` để lấy mục đích 1 dòng; A §9 #10: chi tiết từng thao tác, quyền, tham số CHƯA XÁC MINH cho tới khi đọc toàn bộ file gốc tương ứng).

## 4.3 Custom skills trên VM này (cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta): 166 dùng được (đo 2026-12-06)

Từ "custom skill" ở mục này mang nghĩa nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta (Meta: skills do Meta phát triển, đã có sẵn) — xem quy ước D-Q1 ở đầu file.

**FACT (đo 2026-12-06, A §0/§2; đếm lại bằng lệnh thật trong lượt viết spec này, khớp A): 172 thư mục, 169 có `SKILL.md`, 167 có `skill.yaml`, 166 skill dùng được.** Lệnh: `ls -d ~/workspace/custom-skills/*/ | wc -l` → 172; `ls ~/workspace/custom-skills/*/SKILL.md | wc -l` → 169; `ls ~/workspace/custom-skills/*/skill.yaml | wc -l` → 167.

**Phương pháp đếm số "dùng được"** (FACT theo cách đếm 2026-12-02, A §2): 172 thư mục − 3 folder workspace không có `SKILL.md` (`batdongsan-workspace`, `huong-dan-muse-workspace`, `nghidinh-30-workspace`) − 3 backup snapshot (`bao-hiem-nhan-tho-v2-backup-2026-11-10`, `bao-hiem-nhan-tho-v3.1-backup-2026-11-10`, `batdongsan-v1-backup-2026-11-10`) = **166**. Ngoài ra có 3 file lẻ ở gốc thư mục (không phải thư mục, không tính vào tổng): `bao-hiem-nhan-tho-v2-2026-11-10.skill`, `batdongsan-en.skill`, `batdongsan.skill` (A §2). Không có symlink trong thư mục này (kiểm bằng `find -maxdepth 1 -type l`, 0 kết quả — A §2).

**Không có `skill.yaml` (FACT, A §2): 5 thư mục** — 3 folder workspace nêu trên + `meta-ads-skill` + `x` (2 folder này có `SKILL.md` nhưng không có `skill.yaml`).

**Tăng so với snapshot 2026-12-02 (FACT, A §0/§2): 168 → 172 thư mục (+4), 165 → 169 có `SKILL.md` (+4), 163 → 167 có `skill.yaml` (+4), 162 → 166 dùng được (+4).** Cả 4 tên mới đều xác định được bằng thời gian tạo thư mục (`stat -c %w`, đổi sang giờ +07) và cả 4 đều có `SKILL.md` + `skill.yaml`:

| Skill mới | Sinh (giờ +07) |
|---|---|
| `threejs` | 2026-12-02 10:27 |
| `last30days` | 2026-12-03 22:48 |
| `verify_transient_status` | 2026-12-04 12:40 |
| `tiktok-muse` | 2026-12-04 21:41 |

(Lưu ý đối chiếu giờ, A §2: snapshot 2026-12-02 ~07:10 +07 ghi 168; 2 folder `perfect-docs` + `software-factory` sinh 2026-12-02 07:04 +07 đã nằm trong 168 đó; `threejs` sinh sau snapshot đó nên không nằm trong 168.)

**Danh sách tên đầy đủ trỏ về A §2** (bảng 169 dòng kèm mục đích 1 dòng từng skill; 3 thư mục không có `SKILL.md` liệt kê riêng ở cuối A §2). Spec này không copy toàn bộ bảng đó, theo outline §4.3.

**Lưu ý về số "dùng được": CHƯA XÁC MINH validator.** Số 166 theo cách đếm 2026-12-02 (trừ folder workspace + backup như trên); C lưu ý **CHƯA CHẠY LẠI validator ngày 2026-12-06** (C §0.2 bảng đối chiếu: "số 'dùng được' CHƯA XÁC MINH — cần chạy validator như cách đếm 2026-12-02"; C CHƯA XÁC MINH #1). Validator ở cách đếm 2026-12-02 là `quick_validate.py` (theo outline §4.3; snapshot 2026-12-02 trong `~/workspace/AGENTS.md` ghi validator 128/165 đạt). Cho tới khi validator chạy lại, 166 là con số theo công thức trừ folder, không phải kết quả validate từng skill ngày 2026-12-06.

## 4.4 Mâu thuẫn thuật ngữ "custom skill" — ĐIỂM KHÓ (đã chốt cách dùng theo D-Q1)

Từ "custom skill" ở mục này mang nghĩa nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta (Meta: skills do Meta phát triển, đã có sẵn) — xem quy ước D-Q1 ở đầu file. Trạng thái: **MÂU THUẪN THUẬT NGỮ, đã chốt cách dùng theo quyết định D-Q1** (giữ từ "custom skill" với nghĩa nội bộ VM, nhưng mọi chỗ dùng đều ghi rõ đây là cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta). Outline §4.4 lúc viết còn ghi "chờ user chốt (câu hỏi D-Q1)"; quyết định D-Q1 đã chốt sau đó và spec này ghi theo quyết định đã chốt, không ghi "chờ chốt" nữa.

**Phía (1) — Theo Meta (NGUỒN-THỨ-CẤP, B §4/§8, 2 nguồn thứ cấp độc lập khớp nhau):** "Skills are developed by Meta and are already part of Muse" — skills là khả năng tích hợp sẵn do Meta viết; **KHÔNG có nút upload / cài skill chính thức trong app Muse cho người dùng (tính đến 10/2026)**. Nguồn: `https://openaimaster.com/how-to-create-custom-muse-skills/` và `https://metaflow.life/blog/how-to-create-meta-muse-skills` (trích trong B §4). Platform docs (`platform.muse.ai/docs`) không có mục skills và không hướng dẫn cài custom skill (cơ chế nội bộ của VM này — xem quy ước D-Q1 ở đầu file; không phải tính năng cài đặt chính thức của Meta) — vì platform chỉ làm về connector (B §4, B §8). Cách cộng đồng mô phỏng skill (không chính thức, B §4): dán file `SKILL.md` vào chat để Muse dùng, hoặc nhờ Muse viết skill từ một task đã xong; và dùng Goals / memory / Custom Connector để mô phỏng hành vi skill. **Không phải cơ chế cài đặt chính thức.**

**Phía (2) — Trên VM này (FACT, A §2, đo 2026-12-06):** 166 custom skill (cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta — xem quy ước D-Q1 ở đầu file) dạng file `SKILL.md` + `skill.yaml` trong `~/workspace/custom-skills/`, agent đọc và làm theo. Con số: 172 thư mục / 169 có `SKILL.md` / 167 có `skill.yaml` / 166 dùng được (xem §4.3). Đây là **cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta**.

**Ghi chú GLOSSARY đã ghi mâu thuẫn này ngày 2026-12-06** (`GLOSSARY.md`, mục "Custom skill — mâu thuẫn thuật ngữ"): hai nghĩa khác nhau; trong spec phải ghi rõ đang dùng nghĩa nào ở từng chỗ. Spec này thực hiện đúng như vậy bằng quy ước D-Q1 ở đầu file (GLOSSARY đã cập nhật theo D-Q1 ngày 2026-12-06).

**Hệ quả thực hành (SUY LUẬN từ hai phía trên, ghi rõ là suy luận):** khi nói với người ngoài VM này (người dùng app Muse khác, tài liệu Meta), không được trình bày "166 custom skill" như một tính năng có sẵn của app Muse; khi làm việc trong VM này, "custom skill" vẫn là từ dùng hàng ngày với nghĩa nội bộ VM, kèm ghi chú D-Q1. Tính đến 10/2026 là mốc của nguồn thứ cấp B §4 — trạng thái sau 10/2026 CHƯA XÁC MINH (xem mục CHƯA XÁC MINH số 7).

## 4.5 Phân nhóm 8 nhóm — LỖI THỜI, cần phân nhóm lại

Từ "custom skill" ở mục này mang nghĩa nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta (Meta: skills do Meta phát triển, đã có sẵn) — xem quy ước D-Q1 ở đầu file.

**Bảng 8 nhóm của tutor (§4.3–§4.10) chỉ bao phủ 79/215 connector và 51 custom skill (cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta — xem quy ước D-Q1 ở đầu file) cũ — LỖI THỜI (C §4).** Bảng dưới đây là bảng tổng của tutor (§4.2, đo 2026-11-07), ghi lại nguyên vẹn để đối chiếu, **kèm nhãn LỖI THỜI — không dùng các con số này làm trạng thái hiện tại**:

| Nhóm (tutor §4.2) | System skill | Custom skill | Connector | Tổng |
|---|---|---|---|---|
| 1. Trợ lý lõi và trí nhớ | 9 | 0 | 3 | 12 |
| 2. Giao tiếp | 7 | 0 | 14 | 21 |
| 3. Tri thức và tài liệu | 6 | 3 | 11 | 20 |
| 4. Công việc và di chuyển | 10 | 0 | 14 | 24 |
| 5. Mua sắm và thanh toán | 11 | 0 | 18 | 29 |
| 6. Sáng tạo và media | 5 | 11 | 5 | 21 |
| 7. Nhà, sức khỏe và đời sống | 5 | 0 | 8 | 13 |
| 8. Xây dựng và tự động hóa | 3 | 37 | 6 | 46 |
| **Tổng (tutor 2026-11-07)** | **56** | **51** | **79** | **186** |

(3 custom connector của tutor — `custom.huggingface`, `custom.comfyui-bvpt03`, `custom.craft-anything` — không xếp vào bảng này vì tutor coi chúng là cầu nối tự xây, không thuộc 8 nhóm trên; cộng chúng vào tổng kiểm kê tutor là 189 mục — tutor §4.2. Nay custom connector đã là 15 — xem nhóm 05.)

*Chú thích cột "Custom skill" trong bảng tutor: theo quy ước D-Q1, cột này đọc với nghĩa nội bộ của VM này — cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta (Meta: skills do Meta phát triển, đã có sẵn).*

**Tổng kiểm kê tutor 2026-11-07 (FACT, tutor §4.1):** system skill 56, custom skill (cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta — xem quy ước D-Q1 ở đầu file) 51, connector 79, custom connector 3. Mục skill (system + custom) là 107, nhưng tên skill khác nhau chỉ là 105, vì 2 tên trùng (`generate_podcast`, `spoken-audio`) tồn tại ở cả hai tầng (xem §4.6). Tổng kiểm kê (skill + connector) là **186 mục**; cộng thêm 3 custom connector là **189 mục**.

**Thành viên từng nhóm theo tutor (§4.3–§4.10) — LỖI THỜI, trỏ về tutor, không copy toàn bộ 186 dòng vào spec:** danh sách tên từng nhóm sống ở tutor §4.3 (nhóm 1) → §4.10 (nhóm 8), kèm vai trò trong ngày, luồng đầu-cuối mẫu và giới hạn từng nhóm. Hai ghi chú của tutor vẫn đáng giữ khi đọc bảng cũ (tutor §4.1, §4.10): nhóm 1 gồm 6 skill nội bộ phục vụ chính Muse, không phục vụ trực tiếp một việc đời sống; nhóm 8 phần lớn là custom skill (cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta — xem quy ước D-Q1 ở đầu file) làm công cụ cho kỹ sư — đọc con số 46 của nhóm 8 phải kèm ghi chú này, không đọc như độ mạnh của trợ lý hàng ngày.

**Danh sách mục CHƯA XẾP NHÓM (FACT về số lượng, C §4 + A §1/§2; phân nhóm mới là CHƯA XÁC MINH — C CHƯA XÁC MINH #2):**

- **3 system skill mới CHƯA XẾP NHÓM:** `proactive-work`, `remember-products`, `transcribe-recordings` (xem §4.2; C §4).
- **~121 custom skill (cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta — xem quy ước D-Q1 ở đầu file) mới CHƯA XẾP NHÓM:** 172 thư mục ngày 2026-12-06 − 51 thư mục tutor 2026-11-07 = 121 thư mục mới (FACT về phép trừ; C §4 ghi "~121 custom skill mới"). Các nhóm mới tiêu biểu, theo `~/workspace/AGENTS.md` mục Custom skills (trích trong C §4): founder pack 14 skill (`founder-board`, `founder-brand`, `founder-cfo`, `founder-competitors`, `founder-consumer`, `founder-launch`, `founder-market`, `founder-legal`, `founder-marketing`, `founder-offer`, `founder-ops`, `founder-plan`, `founder-pricing`, `founder-tech`); `open-code-review-delegate`; `nghidinh-30`; pack `ui-ux-pro-max` 7 skill (`ui-ux-pro-max`, `design`, `design-system`, `brand`, `banner-design`, `slides`, `ui-styling`); `perfect-docs`; `software-factory`. Danh sách tên đầy đủ của 172 thư mục ở A §2.
- **137 connector hệ thống mới CHƯA XẾP NHÓM:** bảng 8 nhóm của tutor chỉ bao phủ 79/215 connector (C §4: "137 tên mới CHƯA XẾP NHÓM"). Chi tiết 137 tên và phân nhóm connector thuộc nhóm 05 — spec này chỉ ghi nhận ở mức skill: mẫu số connector đã đổi nên phân tích §4.11 của tutor không còn đúng (xem dưới).

**Phân tích §4.11 của tutor — LỖI THỜI (C §4):** tutor §4.11 kết luận custom skill (cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta — xem quy ước D-Q1 ở đầu file) lệch mạnh về nhóm 8 (**37/51, khoảng 73%**) và nhóm 6 (11), trong khi nhóm 1, 2, 4, 5, 7 có 0 custom skill nhóm chính; connector lớn nhất ở nhóm 5 (18), yếu nhất ở nhóm 1 (3) và nhóm 6 (5). Các tỉ lệ này **không còn đúng khi mẫu số đã đổi** (custom skill 51 → 172 thư mục / 166 dùng được; connector 79 → 215). Spec v1 không đưa ra tỉ lệ mới — **phân nhóm lại toàn bộ là việc riêng, chưa làm trong lượt này**, vì cần đọc toàn văn `SKILL.md` từng skill mới (theo outline §4.5; C §4: "Phân nhóm lại toàn bộ là việc của Research A, không phải lượt này").

## 4.6 Trùng tên system ↔ custom

Từ "custom skill" ở mục này mang nghĩa nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta (Meta: skills do Meta phát triển, đã có sẵn) — xem quy ước D-Q1 ở đầu file.

**Chỉ 2 tên trùng — `generate_podcast` và `spoken-audio` — có ở cả `/opt/muse/skills/` và `~/workspace/custom-skills/`** (FACT, A §2; `~/workspace/AGENTS.md`, mục Custom skills: "System skills and their custom copies").

**Lần kiểm chứng gần nhất: 2026-11-07 (`diff -r`, tutor §4.8; C §4):** bản system `generate_podcast` mới hơn bản custom (bản system có thêm quy tắc giữ cast cố định của series, file `podcast_preferred_voices.json` chỉ có ở system, và `production.md`/`publishing.md` cùng script `podcast-helper` đã cập nhật theo quy tắc cast mới; bản custom copy từ 2026-10-28 vẫn dùng mặc định cũ); `spoken-audio` vẫn byte-identical giữa system và custom. Trước đó, ngày 2026-10-28, cả hai từng được kiểm chứng giống hệt nhau bằng `diff -r` (theo `~/workspace/AGENTS.md`). Vì vậy khẳng định "hai bản byte-identical" ở tài liệu ngày 2026-10-30 nay **sai đối với `generate_podcast`** (tutor §4.8); tên skill khác nhau là 105, không phải 107, và hai tên này không được đếm thành 4 skill khác nhau (tutor §4.1/§4.8).

**CHƯA CHẠY LẠI diff ngày 2026-12-06** (A §9 #3: "chưa diff lại trong lượt này (lần kiểm chứng gần nhất 2026-10-28 theo `~/workspace/AGENTS.md`)"; C §4: "chưa chạy lại `diff` ngày 2026-12-06 (CHƯA XÁC MINH có đổi thêm không)"). Trạng thái hiện tại của 2 cặp trùng tên là **CHƯA XÁC MINH**. Có đồng bộ lại bản custom hay không là quyết định riêng, chưa được đưa ra (tutor §4.8).

**Quy tắc khi trích dẫn:** nêu rõ vị trí mỗi khi nhắc một trong hai tên này, vì cùng một tên tồn tại ở hai chỗ (theo `~/workspace/AGENTS.md`: "Name the location explicitly whenever you cite either skill, because the same name now exists in two places").

## 4.7 Phân biệt Muse Code skills (ngắn)

**Muse Code là coding agent CLI của Meta (terminal, binary `muse`) — sản phẩm KHÁC app Muse cá nhân; không dùng làm nguồn cho spec app, trừ khi nói rõ là Muse Code** (FACT, `GLOSSARY.md`, mục Muse Code; B, mục "Những gì KHÔNG được nhầm").

Muse Code có skills dạng thư mục `SKILL.md` với YAML frontmatter, 4 nguồn (built-in / user / project / plugin), kiểm tra bằng `muse skills validate`, gọi bằng `/<skill-id>` (NGUỒN-THỨ-CẤP, B §4: nguồn `https://meta-models.github.io/muse-code-sdk/next/guides/extend/skills/` và `https://dev.meta.ai/docs/cookbook/bundled-skills`, các skill built-in `/plan`, `/grilling`, `/grill-with-docs`, `/taste`). **Cơ chế này KHÔNG áp dụng cho app Muse cá nhân** (B §4). Không nhầm skills của Muse Code với skill của app Muse (system skill ở `/opt/muse/skills/`, custom skill — cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta — ở `~/workspace/custom-skills/`).

## CHƯA XÁC MINH

1. **Lý do thêm/bớt system skill:** vì sao thêm `proactive-work`, `remember-products`, `transcribe-recordings` và gỡ `avatar-dance-videos` (C §4 — cần đọc `SKILL.md` của 3 skill mới + lịch sử thay đổi).
2. **Chi tiết từng skill:** từng thao tác, quyền, tham số của từng system skill và custom skill (cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta — xem quy ước D-Q1 ở đầu file) — A chỉ đọc phần mở đầu `SKILL.md` (A §1, A §9 #10).
3. **Số custom skill (cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta — xem quy ước D-Q1 ở đầu file) "dùng được" 166:** validator `quick_validate.py` CHƯA CHẠY LẠI ngày 2026-12-06 (C §0.2, C CHƯA XÁC MINH #1); 166 là kết quả công thức trừ folder theo cách đếm 2026-12-02, chưa phải kết quả validate từng skill ngày 2026-12-06.
4. **Phân nhóm lại toàn bộ:** 3 system skill mới, ~121 custom skill (cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta — xem quy ước D-Q1 ở đầu file) mới và 137 connector mới CHƯA XẾP NHÓM (C §4, C CHƯA XÁC MINH #2); phân nhóm lại cần đọc toàn văn `SKILL.md` từng skill mới — chưa làm trong lượt này.
5. **Phân tích tutor §4.11 còn đúng phần nào:** tỉ lệ nhóm 8 custom 37/51 ≈ 73% và các nhận xét mạnh/yếu/trùng của tutor không còn đúng khi mẫu số đã đổi (51 → 172 thư mục custom; 79 → 215 connector) — cần phân nhóm lại xong mới kết luận lại (suy ra từ mục 4).
6. **2 tên trùng system ↔ custom:** `generate_podcast` và `spoken-audio` có còn giữ đúng trạng thái đã kiểm chứng 2026-11-07 không — CHƯA CHẠY LẠI `diff -r` ngày 2026-12-06 (A §9 #3, C §4).
7. **Trạng thái sau 10/2026 của khẳng định Meta "không có nút cài skill chính thức":** B §4/§8 là nguồn thứ cấp, mốc tính đến 10/2026; Meta có thay đổi sau mốc đó không thì chưa tra lại.
8. **Toàn văn trang `platform.muse.ai/docs`:** chỉ có snippet search các mục 1–4 (crawl ~04/12/2026); nội dung §3.4, §4 phần sau, §5–§6 chi tiết chưa đọc được (B CHƯA XÁC MINH #2) — chỉ liên quan gián tiếp tới nhóm này qua B §4/§8.
9. **Mâu thuẫn `expedia`:** tutor §4.6 đã liệt kê `expedia` trong nhóm 4 (mới từ đợt 2026-11-07), trong khi A §3 ghi thư mục `expedia` sinh ngày 2026-12-06 10:58 +07 — thư mục bị tạo lại hay tutor liệt kê từ nguồn khác, CHƯA XÁC MINH.
10. ~~**GLOSSARY.md chưa cập nhật theo D-Q1**~~ — **ĐÃ XỬ LÝ ngày 2026-12-06 (coordinator):** mục "Custom skill — mâu thuẫn thuật ngữ" trong `GLOSSARY.md` nay ghi ĐÃ CHỐT theo D-Q1 ngày 2026-12-06 12:18 (giữ từ "custom skill" nghĩa nội bộ VM, mọi chỗ dùng ghi rõ cơ chế nội bộ VM, không phải tính năng cài đặt chính thức của Meta). Giữ lại dòng này để ghi nhận.

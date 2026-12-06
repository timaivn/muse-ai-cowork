# 2026-12-06 — Spec nhóm 07: Nghiệp vụ người dùng / use cases (spec MuseAI v1)

- **Chủ đề:** Nghiệp vụ người dùng (business use cases) của MuseAI — mặt bằng tính năng đã đọc, kênh + thiết bị, khung use-case catalog, và Muse Mail như một use case.
- **Ngày tra cứu:** 2026-12-06
- **Trạng thái file: SKELETON — chưa điền use case thật.** File này chỉ viết khung + nguồn đã có + nhãn CHƯA XÁC MINH. Không có use case người dùng thật nào được điền trong spec v1 (xem §7.3 và mục CHƯA XÁC MINH cuối file).
- **Nguồn chính đã đọc:**
  - Outline spec: `~/workspace/musAI/nghien-cuu/2026-12-06-spec-outline.md` (§7), tổng hợp ngày 2026-12-06.
  - Nghiên cứu C: `~/workspace/musAI/nghien-cuu/2026-12-06-C-docs-noi-bo-va-tutor-diff.md` (§1, §5.4–§5.7, §6) — đọc 36 file `~/docs/` + tài liệu tutor 673 dòng, ngày 2026-12-06.
  - Nghiên cứu B: `~/workspace/musAI/nghien-cuu/2026-12-06-B-platform-muse-ai-docs.md` (§12) — web search ngày 2026-12-06.
  - Hồ sơ D: `~/workspace/musAI/nghien-cuu/2026-12-06-D-muse-mail-mailbox.md` (§7–§8) — đo bằng CLI thật ngày 2026-12-06.
  - Nghiên cứu A: `~/workspace/musAI/nghien-cuu/2026-12-06-A-kiem-ke-vm.md` (§8.2) — đo bằng lệnh thật ngày 2026-12-06.
  - Thuật ngữ: `~/workspace/musAI/GLOSSARY.md` (§B) và quy tắc làm việc `~/workspace/musAI/AGENTS.md`.
- **Nhãn bằng chứng:** FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH (theo `~/workspace/musAI/AGENTS.md` + GLOSSARY, dùng chung với tài liệu tutor).
- **Quy tắc của file này:** mọi khẳng định có nguồn (file + § + ngày) hoặc nhãn CHƯA XÁC MINH / NGUỒN-THỨ-CẤP / SUY LUẬN gắn ngay trong câu; không bịa số, tính năng hay use case; không dữ liệu cá nhân thật; không secret/token; ví dụ dùng dữ liệu giả và ghi rõ là ví dụ. Mọi chỗ dùng từ "custom skill" đều ghi rõ "cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta" (xem GLOSSARY, mục mâu thuẫn thuật ngữ "custom skill").

## 0. Cách đọc

- Spec này là một nhóm trong spec đầy đủ về MuseAI (bước E, v1), map vào nhóm 07 `kien-thuc-chung/07-nghiep-vu-nguoi-dung-use-cases/` theo outline §7 (nguồn: outline, 2026-12-06).
- "Use case" ở đây theo GLOSSARY §B: một việc người dùng thật làm với MuseAI từ đầu tới cuối (nguồn: GLOSSARY §B, định nghĩa chờ nghiên cứu xác minh). "Persona" theo GLOSSARY §B: chân dung một nhóm người dùng, dùng để thiết kế use case — phải ghi rõ nguồn (user nói, hay suy luận) (nguồn: GLOSSARY §B).
- File này KHÔNG điền use case thật. Lý do xem §7.3.

## 7.1 Mặt bằng tính năng (đã đọc, có nguồn)

### 7.1.1 Các tab: Chat, Feed, Ideas, Goals, Library

- Các tab Feed / Ideas / Goals / Library là FACT theo `~/docs/spaces.md` (sửa 2026-12-04) (nguồn: C §5 #8, 2026-12-06). Đây là đính chính research B 2026-11-07 ghi CHƯA XÁC MINH (nguồn: C §5 #8, 2026-12-06).
- Lưu ý phân biệt (FACT theo C §5.6, 2026-12-06): "Space" là tên mới của web artifact theo `~/docs/spaces.md` (sửa 2026-12-04); "Spaces" là tính năng tự xây không gian được nhắc trong tutor §5.9 (2026-11-06) — hai nghĩa khác nhau, không được nhầm (nguồn: GLOSSARY, mục Space/Spaces).

### 7.1.2 Feed — briefing cá nhân

- Feed là briefing cá nhân theo "Your feed prompt" (sửa bằng Edit → Generate) (nguồn: B §12, NGUỒN-THỨ-CẤP — mô tả giao diện từ metamuseai.site, test trên tài khoản thật ngày 05/10/2026, không phải cơ chế server, 2026-12-06).
- Mỗi item trong Feed có tiêu đề, tóm tắt ngắn, thời gian, heart, nút Discuss (nguồn: B §12, NGUỒN-THỨ-CẤP, test 05/10/2026).
- Nội dung Feed trộn tin tức + dữ liệu từ tài khoản đã nối (nguồn: B §12, NGUỒN-THỨ-CẤP, test 05/10/2026; ví dụ trong nguồn là email follow-up — đó là ví dụ của nguồn, không phải dữ liệu thật của user này).
- `feed.md` sửa lần cuối 2026-10-27, không đổi sau 2026-11-07 (nguồn: C §5.4, CÒN ĐÚNG, 2026-12-06). Nội dung chi tiết của `feed.md` (103 dòng, theo bảng kiểm kê C §1, 2026-12-06) đã được C đọc ở mức heading + mở đầu + đoạn liên quan; brief Feed hiện tại CHƯA XÁC MINH (nguồn: C §5.4 + C CHƯA XÁC MINH #10, 2026-12-06).

### 7.1.3 Ideas — gợi ý Muse nghĩ có thể giúp

- Ideas là gợi ý Muse nghĩ có thể giúp; mỗi ý có "Let's do it", "More like this", "Not interested" (nguồn: B §12, NGUỒN-THỨ-CẤP — mô tả giao diện từ metamuseai.site, test 05/10/2026, không phải cơ chế server, 2026-12-06).
- `ideas.md` sửa lần cuối 2026-12-05 (nguồn: C §1, theo mtime, 2026-12-06). C chỉ đọc mở đầu, chưa so sánh chi tiết với tutor (NGHI NGỜ, nguồn: C §5.5, 2026-12-06). Ideas hiện tại CHƯA XÁC MINH (nguồn: C CHƯA XÁC MINH #10, 2026-12-06).

### 7.1.4 Goals — việc Muse tiếp tục làm nền

- Goals là việc Muse tiếp tục làm nền (daily checks, price watches) (nguồn: B §12, NGUỒN-THỨ-CẤP — mô tả giao diện từ metamuseai.site, test 05/10/2026, không phải cơ chế server, 2026-12-06).
- Tạo goal bằng chat hoặc chọn category; tab Goals có danh sách Tracking + "Create a goal" 7 categories (nguồn: B §12, NGUỒN-THỨ-CẤP, test 05/10/2026). Con số "7 categories" là mô tả giao diện từ nguồn thứ cấp này, không phải cơ chế server (nguồn: B §12, 2026-12-06).
- Goal dùng weekly allowance (nguồn: B §12, NGUỒN-THỨ-CẤP, test 05/10/2026; cơ chế goal/tracking phía server CHƯA XÁC MINH — nguồn: B §14, 2026-12-06).
- Số goal trên VM này: 101 thư mục goal, 101/101 có `GOAL.md`, đo ngày 2026-12-06 (nguồn: A §8.2, FACT theo đếm disk). Trạng thái active/closed từng goal CHƯA ĐO (nguồn: C CHƯA XÁC MINH #10, 2026-12-06). Lưu ý mâu thuẫn đã ghi trong A: `user_goal.list` (tool, limit 100) trong phiên A chỉ trả về 1 goal trong khi disk có 101 thư mục — nguyên nhân CHƯA XÁC MINH, số 1 không dùng làm tổng số goal (nguồn: A §8.2, 2026-12-06).

### 7.1.5 Artifacts / Space — 3 loại, luật xuất bản và xóa

- Artifact có 3 loại: tài liệu, trang tĩnh, app tương tác (nguồn: C §1, `artifacts.md` 61 dòng, 2026-12-06).
- Chỉ artifact tĩnh mới xuất bản được; mỗi lần xuất bản cần phê duyệt mới; xóa artifact là vĩnh viễn (nguồn: C §1, `artifacts.md` 61 dòng, 2026-12-06).
- Space là tên mới của web artifact (nguồn: C §5.6, `spaces.md` sửa 2026-12-04, 2026-12-06). `spaces.md` có 34 dòng (nguồn: C §1, 2026-12-06).
- `artifacts.md` sửa lần cuối 2026-11-02 (nguồn: C §1, theo mtime, 2026-12-06). Mức độ "đã có" của từng hình thức chia sẻ Space CHƯA XÁC MINH đầy đủ (nguồn: C §5.9, 2026-12-06).

## 7.2 Kênh + thiết bị

### 7.2.1 Side chat và app nhắn tin

- Side chat: mỗi cuộc trò chuyện có chat UUID; app nhắn tin đã nối chỉ là phương tiện vận chuyển cho một side chat, không tạo bản ghi thứ hai (nguồn: C §1, `chat-connections.md` 41 dòng, 2026-12-06).
- WhatsApp 1-1 đã xác nhận 2026-11-02 (nguồn: C §5.7, CÒN ĐÚNG, 2026-12-06). File `chat-connections/whatsapp.md` có 76 dòng (nguồn: C §1, 2026-12-06).

### 7.2.2 Gọi điện, nhắn tin, thông báo, proactive, voice/audio

- Gọi điện cho doanh nghiệp Mỹ (chuẩn bị brief, caller riêng); nhắn tin (iPhone chỉ soạn nháp, Android gửi được nếu là Default Assistant); thông báo; proactive editions; voice/audio (nguồn: C §1, `calls-texts-notifications.md` 176 dòng, 2026-12-06).
- Chi tiết từng cơ chế (ai là caller, điều kiện Default Assistant, nội dung proactive edition) CHƯA XÁC MINH đầy đủ trong lượt C — C chỉ đọc heading + mở đầu + đoạn liên quan đối với các file dài (nguồn: C §0.1, 2026-12-06).

### 7.2.3 Muse Home Link

- Muse Home Link là cầu nối mạng nhà; user trả phí đủ điều kiện được nhận miễn phí (nguồn: C §2, theo `~/docs/muse.md` sửa 2026-12-05, 2026-12-06).
- File `devices/home_link.md` có 269 dòng và được ghi rõ "experimental and work in progress" (nguồn: C §1, 2026-12-06). C chỉ đọc heading + mở đầu + đoạn liên quan của file này (nguồn: C §0.1, 2026-12-06) — chi tiết điều khiển thiết bị local CHƯA XÁC MINH đầy đủ.

### 7.2.4 Thiết bị mới: Charm, Gadget, Glasses, Quest

- 4 file thiết bị mới trong `~/docs/devices/` có mtime sau 2026-11-07: Charm (24 dòng), Gadget (29 dòng), Glasses (58 dòng), Quest (42 dòng) (nguồn: C §1 + C §6 #6, 2026-12-06).
- Tutor chỉ nhắc kính AI / Charm ở mức "đã công bố, chưa phát hành" (nguồn: C §6 #6, 2026-12-06). Ngày phát hành của các thiết bị này CHƯA XÁC MINH (nguồn: C §6 #6 + C CHƯA XÁC MINH #8, 2026-12-06).
- Muse Charm là thiết bị sắp ra của Meta: là gì, tính năng, giá, tình trạng phát hành (trỏ về trang chính thức của Meta) (nguồn: C §1, `devices/charm.md`, 2026-12-06). Kính AI của Meta: Meta Ray-Ban Display, Meta Neural Band (nguồn: C §1, `devices/glasses.md`, 2026-12-06).

### 7.2.5 Khả năng Mac local-app — trỏ về nhóm 05

- Khả năng dùng app Mac local (Mail/Messages/Notes/Calendar/Reminders/Contacts, tìm lịch sử WhatsApp desktop) mà không cần kết nối tài khoản là điểm tutor THIẾU (nguồn: C §5.7, 2026-12-06). Nội dung đầy đủ thuộc nhóm 05 §5.5 (outline §5.5) — file này chỉ trỏ về, không chép lại (nguồn: outline §7.2, 2026-12-06).

### 7.2.6 Version app iOS/Android hiện tại

- Version app iOS/Android hiện tại CHƯA XÁC MINH (nguồn: C §5.9 + C CHƯA XÁC MINH #8, 2026-12-06). Tutor ghi iOS 14.3 / Android cập nhật 2026-10-30 — nay đã cũ (nguồn: C §5.9, 2026-12-06).

## 7.3 Use-case catalog — SKELETON

### 7.3.1 Định nghĩa khung (theo GLOSSARY §B)

- **Use case** — một việc người dùng thật làm với MuseAI từ đầu tới cuối (nguồn: GLOSSARY §B, định nghĩa chờ nghiên cứu xác minh, 2026-12-06).
- **Persona** — chân dung một nhóm người dùng, dùng để thiết kế use case — phải ghi rõ nguồn (user nói, hay suy luận) (nguồn: GLOSSARY §B, định nghĩa chờ nghiên cứu xác minh, 2026-12-06).
- Mỗi use case, khi điền thật, phải ghi: ai làm, bước nào, dùng skill / connector nào, kết quả bàn giao là gì, chỗ nào hay kẹt (phê duyệt, đăng nhập tay, QR…) (nguồn: README nhóm 07, `kien-thuc-chung/07-nghiep-vu-nguoi-dung-use-cases/README.md`, 2026-12-06).
- Lưu ý thuật ngữ: mọi chỗ dùng từ "custom skill" trong catalog sau này đều phải ghi rõ "cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta" (nguồn: GLOSSARY, mục mâu thuẫn thuật ngữ "custom skill", 2026-12-06).

### 7.3.2 Khung phân loại use case (chỉ liệt kê khung, không điền nội dung)

Khung 1 — theo 8 nhóm tính năng của tutor (nguồn: `~/workspace/AGENTS.md`, mục "Skill and connector groups", 8 nhóm; tutor §4.3–§4.10, qua C §4, 2026-12-06):

1. Trợ lý lõi và trí nhớ
2. Giao tiếp
3. Tri thức và tài liệu
4. Công việc và di chuyển
5. Mua sắm và thanh toán
6. Sáng tạo và media
7. Nhà / sức khỏe / đời sống
8. Xây dựng và tự động hóa

- Lưu ý: bảng 8 nhóm của tutor chỉ bao phủ 79/215 connector và 51 custom skill cũ; ~121 custom skill mới và 137 connector mới CHƯA XẾP NHÓM (nguồn: C §4, 2026-12-06; outline §4.5 ghi bảng nhóm cũ là LỖI THỜI, 2026-12-06). Phân nhóm lại toàn bộ là việc riêng, chưa làm trong lượt này (nguồn: C §4, 2026-12-06).

Khung 2 — theo 101 goal folders trên VM này (nguồn: A §8.2, đo 2026-12-06):

- Danh sách slug đầy đủ của 101 goal trỏ về A §8.2 — file này không copy danh sách đó (nguồn: A §8.2, 2026-12-06).
- Mỗi goal folder là một ứng viên use case (một việc user đang theo đuổi, có workspace riêng ở `~/workspace/goals/<goal-slug>/` và file `GOAL.md`) — nhưng nội dung use case thật của từng goal CHƯA được rút ra trong spec v1 (xem §7.3.3).

Khung 3 — personas (chỉ liệt kê tên khung, không điền chân dung thật):

- Persona là ĐỀ XUẤT cho tới khi có nguồn — persona không có nguồn thì ghi là ĐỀ XUẤT, không trình bày như sự thật về user (nguồn: README nhóm 07, 2026-12-06).
- Các persona ví dụ trong README nhóm 07 (người không biết code, founder solo, sale, chủ shop, ban tổ chức giải…) chỉ là câu hỏi gợi ý của nhóm, chưa phải persona đã xác minh (nguồn: README nhóm 07, 2026-12-06). Không điền chân dung chi tiết cho persona nào trong file này.

### 7.3.3 Vì sao spec v1 không điền use case thật

- Lựa chọn "Làm nghiệp vụ nhóm 07 + 08 trước" lúc tạo workspace (2026-12-06 11:20) CHƯA được duyệt/làm riêng (nguồn: nhật ký tạo workspace `nghien-cuu/2026-12-06-khoi-tao-workspace.md` — checkpoint: tạo workspace xong, chờ user chọn lượt nghiên cứu đầu tiên, đề xuất gồm "kiến trúc nghiệp vụ nhóm 07 + 08"; outline §7.3 ghi rõ lựa chọn này CHƯA được duyệt/làm riêng, 2026-12-06).
- Điền chi tiết use case thật cần đọc memory/goals của user (dữ liệu người dùng thật) — cần phê duyệt riêng (nguồn: outline §7.3, 2026-12-06).
- Quyết định đã chốt D-Q3 (theo giao việc bước E): viết dạng SKELETON, không hỏi lại (nguồn: giao việc bước E, 2026-12-06; outline §7.3 trạng thái SKELETON, chờ quyết định).
- Bước tiếp theo đề xuất: 1 lượt nghiên cứu riêng sau (đọc memory/goals của user để rút use case thật + mô hình SaaS), sau khi có phê duyệt riêng cho lượt đó (nguồn: outline §7.3 + outline mục "Câu hỏi D-Q3", 2026-12-06). Lượt đó chưa mở, chưa làm trong file này.

### 7.3.4 Ví dụ minh họa khung (dữ liệu giả, chỉ để thấy hình dạng một mục catalog)

- Ví dụ (dữ liệu giả, không phải use case thật): Persona "người dùng ví dụ A" (ĐỀ XUẤT, chưa có nguồn) — Use case "nhận briefing sáng" (ĐỀ XUẤT): bước 1 mở tab Feed, bước 2 đọc item, bước 3 bấm Discuss — kết quả bàn giao CHƯA XÁC MINH, điểm kẹt CHƯA XÁC MINH. Ví dụ này chỉ minh họa hình dạng một mục catalog, không phải một use case đã xác minh.

## 7.4 Muse Mail như một use case (ngắn, 3 dòng trạng thái)

1. Chưa tạo được vì tài khoản chưa đủ điều kiện: `mailbox get` và `mailbox check` đều bị chặn `connector_manifest_account_not_eligible` (terminal, đo 2026-12-06 11:29–11:30) (nguồn: D §1–§2, FACT theo đo CLI thật, 2026-12-06).
2. Việt Nam có nằm trong danh sách nước đủ điều kiện của Muse Mail không CHƯA XÁC MINH; handle có trống không cũng CHƯA XÁC MINH (lệnh check bị chặn ở tầng eligibility nên chưa tới bước kiểm tra handle) (nguồn: D §2 + D CHƯA XÁC MINH, 2026-12-06).
3. Đề xuất địa chỉ + display name đã chốt với user ngày 2026-12-06 11:43 — trỏ về hồ sơ D §7, KHÔNG chép tên user hay địa chỉ đề xuất vào file spec chung này (nguồn: D §7, 2026-12-06; quy tắc không dữ liệu cá nhân thật trong `kien-thuc-chung/`, theo AGENTS.md musAI).
- Phương án dùng ngay hôm nay: Gmail đã kết nối, dùng được ngay (nguồn: D §8, đo `status` lúc 11:30 +07 ngày 2026-12-06: connected). Outlook chưa kết nối; hộp thư trên domain riêng chưa có MX nên chưa dùng được ngay (nguồn: D §8, 2026-12-06).
- Vị trí của Muse Mail trong spec: tính năng sản phẩm thuộc nhóm 01; hồ sơ đầy đủ ở D (nguồn: outline §1.6, 2026-12-06). File này chỉ ghi 3 dòng trạng thái use case, không chép lại quy trình tạo mailbox (D §6) hay đường nâng cấp (D §5).

## CHƯA XÁC MINH

1. Brief Feed hiện tại + Ideas hiện tại (nguồn: C CHƯA XÁC MINH #10, 2026-12-06).
2. Nội dung chi tiết của `ideas.md` sau lần sửa 2026-12-05 so với mô tả trong tutor (nguồn: C §5.5, NGHI NGỜ, 2026-12-06).
3. Cơ chế server của Feed / Ideas / Goals (weekly allowance, tracking) — chỉ có mô tả giao diện từ nguồn thứ cấp (nguồn: B §12 + B §14, 2026-12-06).
4. Mức độ "đã có" của từng hình thức chia sẻ Space (chia sẻ qua connection vs chia sẻ công khai) (nguồn: C §5.9, 2026-12-06).
5. Ngày phát hành kính AI / Charm / Confidential VM (nguồn: C CHƯA XÁC MINH #8, 2026-12-06).
6. Version app iOS / Android hiện tại (nguồn: C CHƯA XÁC MINH #8, 2026-12-06).
7. Trạng thái active/closed từng goal trong 101 goal folders; danh sách tracking đang mở (nguồn: C CHƯA XÁC MINH #10, 2026-12-06).
8. Chi tiết cơ chế gọi điện / nhắn tin / proactive editions / voice/audio trong `calls-texts-notifications.md` (176 dòng) và chi tiết Muse Home Link (269 dòng) — C chỉ đọc heading + mở đầu + đoạn liên quan (nguồn: C §0.1, 2026-12-06).
9. Toàn bộ use case thật + persona thật của user (chờ 1 lượt nghiên cứu riêng sau, cần phê duyệt riêng để đọc memory/goals) (nguồn: outline §7.3, 2026-12-06).
10. Muse Mail: Việt Nam có đủ điều kiện không; handle có trống không; sau khi nâng gói trả phí có được mở ngay không; VM này có phải confidential VM không (nguồn: D CHƯA XÁC MINH, 2026-12-06).
11. Khả năng Mac local-app đầy đủ (thuộc nhóm 05 §5.5; file này chỉ trỏ về) (nguồn: C §5.7, 2026-12-06).

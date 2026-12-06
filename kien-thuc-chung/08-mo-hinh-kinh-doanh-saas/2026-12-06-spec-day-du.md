# 08 — Mô hình kinh doanh / SaaS (spec MuseAI v1)

- **Chủ đề:** Mô hình kinh doanh của MuseAI — giá gói consumer, ưu đãi giới thiệu (referral), giá API/Code, Muse for Small Business, Connector Platform (giá/chia doanh thu), và mô hình SaaS (bán skill / bán MuseAI cho nhiều người).
- **Ngày tra cứu:** 2026-12-06.
- **Trạng thái file: SKELETON — mô hình SaaS là ĐỀ XUẤT, chưa phải mô hình đã có.** File này viết khung + nguồn đã có + nhãn CHƯA XÁC MINH theo quyết định đã chốt D-Q3 (viết dạng skeleton, không hỏi lại). Nhóm 08 chưa có lượt nghiên cứu nghiệp vụ riêng trong lượt này (như nhóm 07) — không điền mô hình kinh doanh thật, không bịa giá hay mô hình.
- **Nguồn chính đã đọc:**
  - Outline spec: `~/workspace/musAI/nghien-cuu/2026-12-06-spec-outline.md` (§8, ngày 2026-12-06).
  - B: `~/workspace/musAI/nghien-cuu/2026-12-06-B-platform-muse-ai-docs.md` (§17, §18, mục CHƯA XÁC MINH #12, #13, #14; lượt 2 web search 2026-12-06 12:10 +07).
  - C: `~/workspace/musAI/nghien-cuu/2026-12-06-C-docs-noi-bo-va-tutor-diff.md` (§2, §5 #9, §5 #10, §6 #2; đọc 36 file `~/docs/` + tutor 673 dòng, ngày 2026-12-06).
  - `~/docs/muse.md` (sửa lần cuối 2026-12-05, qua C §2) và `~/docs/referrals.md` (sửa 2026-11-17, qua C §1/§5 #9).
  - Ghi chú nghiên cứu team workspace 2026-11-30 (xem §8.6 — đính chính vị trí nguồn ở đó).
  - Thuật ngữ: `~/workspace/musAI/GLOSSARY.md` (§B về SaaS, §F về cụm từ không dùng).
  - Quy tắc làm việc: `~/workspace/musAI/AGENTS.md` (SSOT workspace musAI).
- **Cách đọc:** nhãn FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH dùng chung với tài liệu tutor (GLOSSARY, mục FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH). Mọi khẳng định có nguồn (file + § + ngày) hoặc nhãn gắn ngay trong câu. "Custom skill" trong file này luôn được hiểu là cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta (xem khung ở §8.6 và GLOSSARY, mục "Custom skill — mâu thuẫn thuật ngữ").

## 8.1 Giá consumer — NGUỒN-THỨ-CẤP, CHƯA XÁC MINH lại ngày 2026-12-06

Giá gói consumer dưới đây là **NGUỒN-THỨ-CẤP, CHƯA XÁC MINH lại ngày 2026-12-06** — lấy từ B §17 (nguồn thứ cấp, kiểm chứng chéo 3 nguồn khớp nhau, nhưng giá có thể đổi; lấy từ muse.ai, không phải platform docs):

- Free $0 (có giới hạn dùng) — NGUỒN-THỨ-CẤP (B §17, 2026-12-06).
- Power $20/tháng — 500M tokens/tuần — NGUỒN-THỨ-CẤP (B §17, 2026-12-06).
- Maximum $100/tháng — 3B tokens/tuần — NGUỒN-THỨ-CẤP (B §17, 2026-12-06).
- Chỉ trả theo tháng, không có gói năm — NGUỒN-THỨ-CẤP (B §17, 2026-12-06).
- Free allowance chính xác không công bố công khai (dựa vào meter trong app) — NGUỒN-THỨ-CẤP (B §17, 2026-12-06).

Ba nguồn khớp nhau theo B §17: techsifted (`techsifted.com/reviews/meta-muse-review-2026/`), toolradar kiểm tra 30/09/2026 từ muse.ai (`toolradar.com/tools/meta-muse`), aiagentslist (`aiagentslist.io/agents/meta-muse`), myclaw (`myclaw.ai/blog/muse-ai`) — B §17 liệt kê 4 đường dẫn, ghi "3 nguồn khớp nhau" (B §17, 2026-12-06).

Hai giới hạn phải ghi rõ:

- `~/docs/muse.md` (sửa 2026-12-05) **không ghi giá** gói Power/Maximum — FACT (C §2, 2026-12-06). Giá $20/$100 trong tutor đến từ Meta Help Center (research B §7, đọc 2026-11-06), không phải từ `muse.md` — FACT (C §2, 2026-12-06).
- Khi cần số giá hiện tại, lấy từ skill `subscription_status`, không lấy từ web search — FACT theo quy tắc trong `~/docs/muse.md` (C §2, 2026-12-06: "gói/usage/credit/quota/billing/plan/price lấy từ skill `subscription_status`, không bao giờ lấy từ web search"). B §17 cũng ghi: "Lưu ý riêng cho tài khoản của user (đo trong luồng Muse Mail 06/12/2026…): user hiện không có subscription (free), đã dùng 100% free weekly limit, reset 08/12 11:59 +07. Con số này lấy từ `subscription-status` trong phiên, không lấy từ search" — đây là số đo của riêng tài khoản user ngày 2026-12-06, không dùng làm số chung cho mọi người dùng.

## 8.2 Referral — ưu đãi 1 tỷ token: CHƯA XÁC MINH

Ưu đãi 1 tỷ token cho referral là **CHƯA XÁC MINH** (C §5 #9, 2026-12-06):

- `~/docs/referrals.md` (sửa 2026-11-17) không hứa con số token cụ thể — FACT (C §5 #9, 2026-12-06): "số tiền thưởng không có trong lời mời thì là chưa biết" (C §1, bảng file `~/docs/`, 2026-12-06).
- Nguồn thứ cấp duy nhất (perk.hk, 2026-10-24) không đủ để khẳng định con số 1 tỷ token — CHƯA XÁC MINH (C §5 #9, 2026-12-06; research B §13.2 trước đó cũng ghi CHƯA XÁC MINH).
- Tutor không đưa ưu đãi token vào tài liệu là đúng — FACT (C §5 #9, 2026-12-06).
- Quy tắc gốc trong `~/workspace/AGENTS.md` (mục "Token promotion rule", ghi 2026-10-28): ưu đãi 1 tỷ token không tìm thấy trong `~/docs/` ngày 2026-10-28; điều khoản, hạn dùng và việc đã cộng hay chưa vẫn CHƯA XÁC MINH; không trích điều khoản ưu đãi, không suy ra từ giá trong `~/docs/muse.md`.

Kết luận cho spec v1: không ghi "referral tặng 1 tỷ token" như một FACT; chỉ ghi trạng thái CHƯA XÁC MINH như trên.

## 8.3 Giá API/Code — KHÔNG phải giá gói Muse

Mục này ghi giá của Meta Model API và Muse Code — **đây là giá API/Code, không phải giá gói Muse** (C §2, 2026-12-06). Không dùng các con số này để suy ra giá gói consumer ở §8.1.

- Meta Model API (dev.meta.ai): $0,20/triệu cached input token, $4,00/triệu input token, $20,00/triệu output token — **FACT theo `~/docs/muse.md` (sửa 2026-12-05)** (C §2, 2026-12-06). Đây là đính chính: research B 2026-11-07 (§6.2) ghi các con số này là nguồn thứ cấp; nay `~/docs/muse.md` (2026-12-05) ghi đúng các con số này nên nâng lên FACT theo `~/docs/` — FACT (C §5 #10, 2026-12-06).
- Muse Code có Wonder; Wonder Full qua gói Muse Code Power Usage ($50/tháng) và Maximum Usage ($200/tháng) — **NGUỒN-THỨ-CẤP** (B §17, 2026-12-06; theo techsifted). Ngày rollout Wonder Full cho consumer **CHƯA XÁC MINH** (chưa có ngày công bố, tính đến 11/2026) — CHƯA XÁC MINH (B §17 + B CHƯA XÁC MINH #14, 2026-12-06).
- Muse Code là coding agent CLI của Meta (terminal, binary `muse`, skills SKILL.md, `META_API_KEY`) — sản phẩm KHÁC app Muse cá nhân; không dùng làm nguồn cho spec app, trừ khi nói rõ là Muse Code — FACT (B, mục "Những gì KHÔNG được nhầm", 2026-12-06; GLOSSARY, mục Muse Code).

## 8.4 Muse for Small Business — trỏ sang nhóm 01 §1.7, không chép lại

Nội dung chi tiết của Muse for Small Business thuộc nhóm 01 §1.7 (spec nhóm 01, `kien-thuc-chung/01-tong-quan-san-pham/2026-12-06-spec-day-du.md` §1.7, viết cùng ngày 2026-12-06) — file này chỉ trỏ sang, không chép lại, theo quyết định trong outline §8 (2026-12-06). Nguồn bổ sung: C §6 #2.

Ý nghĩa kinh doanh (tóm tắt 2 dòng, nguồn C §6 #2, 2026-12-06): bộ kỹ năng (skill) + connector cho doanh nghiệp nhỏ, phạm vi Mỹ + Canada, nguyên tắc "nothing publishes, sends, or spends without your approval" (không gì được xuất bản, gửi hay chi tiêu mà không có phê duyệt của user).

Trạng thái bằng chứng: **CHƯA XÁC MINH ở mức chính thức** (C §6 #2, 2026-12-06). Cụ thể:

- Công bố 2026-09-29 — ghi theo C §6 #2 (2026-12-06; nguồn gốc công bố là research B §8).
- Danh sách 15 connector nêu tên chỉ có ở nguồn thứ cấp — vẫn CHƯA XÁC MINH ở mức chính thức (C §6 #2, 2026-12-06). Spec v1 không liệt kê 15 connector đó như FACT.

## 8.5 Connector Platform: no pricing, no revenue share

- Không có giá hay chia doanh thu nào được công bố trên trang public của platform — FACT theo nghĩa "không công bố" (B §17, 2026-12-06): Stacktree 19/09/2026; 9io.ai 24/10/2026 ("no developer docs, no pricing, no revenue share, no stated review time"). Đây là khẳng định về sự vắng mặt của thông tin công bố, không phải khẳng định "platform miễn phí".
- Phí nộp / phí niêm yết connector: **CHƯA XÁC MINH** — không nguồn nào nêu có phí hay miễn phí (B §17 + B CHƯA XÁC MINH #12, 2026-12-06).
- Bối cảnh: platform.muse.ai là Muse Connector Platform — cổng developer để bên thứ ba nộp connector (API hoặc MCP server) cho Muse; trang /docs là "Connector Guidelines" cho người nộp, không phải tài liệu hướng dẫn dùng Muse — FACT (B, tổng kết lượt 2, 2026-12-06; GLOSSARY, mục Muse Connector Platform). Giá consumer ở §8.1 không lấy từ platform docs (B §17 ghi rõ "không phải platform docs; platform không công bố phí").

## 8.6 SaaS — ĐỀ XUẤT, không phải mô hình đã có

### 8.6.1 Ranh giới FACT / ĐỀ XUẤT

- **SaaS** (Software as a Service: phần mềm dùng qua đăng ký / thuê bao, không mua đứt) — định nghĩa theo GLOSSARY §B (2026-12-06). Khi nói về mô hình bán skill / bán MuseAI cho nhiều người, phải ghi rõ đây là ý tưởng / đề xuất hay mô hình đã có, không mặc định là đã có (GLOSSARY §B, 2026-12-06).
- **Bán skill / bán MuseAI cho nhiều người là ý tưởng/đề xuất — ĐỀ XUẤT, chưa phải mô hình đã có.** Mọi "custom skill" nhắc tới ở đây đều là cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta (GLOSSARY, mục "Custom skill — mâu thuẫn thuật ngữ", 2026-12-06: theo Meta, không có cơ chế cài skill chính thức trong app Muse; skills do Meta phát triển và đã có sẵn — B §4/§8; theo cách gọi nội bộ trên VM này, file SKILL.md + skill.yaml trong `~/workspace/custom-skills/` do user/Muse viết thêm).
- Nhóm 08 chưa có nghiên cứu nghiệp vụ riêng trong lượt này (như nhóm 07) — **SKELETON, chờ quyết định** (outline §8.6, 2026-12-06; quyết định D-Q3: viết skeleton). File này không điền mô hình kinh doanh thật.

### 8.6.2 Muse là personal-only — FACT (ranh giới cứng cho mọi đề xuất SaaS)

Muse là personal-only — không có team workspace, admin controls hay business data terms — FACT theo nghiên cứu 2026-11-30 theo Meta docs (ghi trong `~/MEMORY.md`, mục 2026-11-30, về giải pháp MuseAI cho team). Đính chính vị trí nguồn: outline §8.6 ghi nguồn này "ghi trong `~/AGENTS.md`", nhưng kiểm tra lại ngày 2026-12-06 không tìm thấy đoạn đó trong `~/AGENTS.md`; bản ghi thực tế nằm ở `~/MEMORY.md` (mục 2026-11-30). Nội dung nghiên cứu đó, theo `~/MEMORY.md` 2026-11-30:

- User hỏi giải pháp MuseAI cho team (các phòng ban nội bộ dùng chung một project/workspace, MuseAI làm trợ lý công việc; mục tiêu: tự động hoá công việc hàng ngày + quản lý dự án).
- Kết quả nghiên cứu: MuseAI là personal-only — không có team workspace, admin controls hay business data terms (Meta docs); Spaces shared-workspace chưa xác minh, không quyết định dựa vào đó.
- Hướng chuyển đã ghi: connector-first — Google Drive làm workspace chung / nguồn sự thật duy nhất (source of truth), Muse làm tầng suy luận qua connector (đã kết nối 30/11 18:12: Drive, Sheets, Gmail, Calendar, GitHub; chưa nối: Docs, Tasks, Forms, Slack, Notion, Asana; Drive + Sheets dùng đúng một tài khoản Google).
- 3 lựa chọn đang chờ user chọn (ghi ngày 2026-11-30, chưa có quyết định mới trong lượt này): (1) Google-only, (2) Google + Asana hoặc Notion, (3) Google + GitHub.

Hệ quả cho mọi đề xuất SaaS trong nhóm này: **không dùng "team MuseAI / nhiều Muse làm chung như một công ty" như một tính năng đã có** (GLOSSARY §F, 2026-12-06). Mọi đề xuất kiểu này phải ghi là ĐỀ XUẤT và đối chiếu lại với ranh giới personal-only ở trên.

### 8.6.3 Khung câu hỏi cho lượt nghiên cứu riêng sau (chưa trả lời)

Đây là khung câu hỏi, không phải câu trả lời — lượt nghiên cứu nghiệp vụ riêng sau (xem §8.6.4) mới trả lời, mỗi câu trả lời phải có nguồn hoặc nhãn CHƯA XÁC MINH:

1. Bán cái gì: bán skill (cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta) theo từng skill, theo gói, hay bán quyền dùng một agent Muse đã cấu hình sẵn? — CHƯA XÁC MINH (chưa có lượt nghiên cứu riêng).
2. Ai trả tiền, trả cho ai: người mua trả cho user, hay trả cho Meta qua gói subscription (§8.1)? Doanh thu (nếu có) đi qua kênh nào — Connector Platform có chia doanh thu không? — CHƯA XÁC MINH (xem §8.5: platform không công bố giá hay chia doanh thu).
3. Bán cho team thì khác gì bán cho cá nhân, khi Muse là personal-only (§8.6.2) và Muse for Small Business (§8.4) chỉ ở phạm vi Mỹ + Canada? — CHƯA XÁC MINH.
4. Tài liệu nội bộ đã có nào liên quan (chỉ trỏ tới, không chép nội dung): workspace `~/workspace/Muse-AI-Factory/` (tồn tại, kiểm tra bằng `ls` ngày 2026-12-06: có `AGENTS.md`, `CONTEXT.md`, `MuseAI-skill`) và founder pack 14 skill trong `~/workspace/custom-skills/founder-*/` (đếm bằng `ls` ngày 2026-12-06: 14 thư mục — board, market, competitors, legal, consumer, pricing, offer, cfo, marketing, brand, ops, tech, launch, plan). Nội dung kinh doanh bên trong các tài liệu đó CHƯA được đối chiếu trong lượt này — không trích mô hình từ đó vào spec v1.
5. Ví dụ (dữ liệu giả, chỉ để minh hoạ khung câu hỏi — không phải số thật, không phải mô hình đã có): giả sử một ngày có ý tưởng "cho thuê một bộ skill đã viết sẵn theo tháng", thì lượt nghiên cứu sau phải trả lời: ai là người trả, trả bao nhiêu, bằng kênh thanh toán nào, ai chịu trách nhiệm hỗ trợ, và việc đó có vi phạm điều khoản nào của Meta không — tất cả đều CHƯA XÁC MINH ở thời điểm viết file này.

### 8.6.4 Bước tiếp theo đề xuất (1 lượt nghiên cứu riêng sau)

**ĐỀ XUẤT** (chưa phê duyệt — chỉ ghi đề xuất, không tự chạy):

1. Một lượt nghiên cứu nghiệp vụ riêng cho nhóm 08 (sau checkpoint 2, khi user quyết), phạm vi: trả lời 5 câu hỏi khung ở §8.6.3 bằng nguồn (Meta docs / platform docs / tài liệu nội bộ đã có) + đối chiếu ranh giới personal-only (§8.6.2) và trạng thái Muse for Small Business (§8.4).
2. Lượt đó cần phê duyệt riêng trước khi đọc memory/goals của user (dữ liệu người dùng thật) — như nhóm 07, điền chi tiết use case cần phê duyệt riêng (outline §7.3, 2026-12-06).
3. Sau lượt đó, cập nhật file spec này tại chỗ (ghi ngày sửa) hoặc viết file spec v2 dated mới trong cùng thư mục nhóm 08, và cập nhật mục CHƯA XÁC MINH trong `README.md` của nhóm.

## CHƯA XÁC MINH

Mục này liệt kê những gì chưa kiểm chứng được trong file spec này (theo `~/workspace/musAI/AGENTS.md`: cuối file phải có mục CHƯA XÁC MINH; để trống rõ ràng nếu không còn gì — ở đây còn nhiều).

1. Giá consumer hiện tại — Power $20/tháng (500M tokens/tuần), Maximum $100/tháng (3B tokens/tuần), chỉ trả theo tháng, không gói năm, free allowance chính xác: NGUỒN-THỨ-CẤP, CHƯA XÁC MINH lại ngày 2026-12-06; giá có thể đổi; lấy số hiện tại từ skill `subscription_status` (B §17 + B CHƯA XÁC MINH #13; C §2).
2. Ưu đãi referral 1 tỷ token: CHƯA XÁC MINH — `~/docs/referrals.md` (2026-11-17) không hứa con số cụ thể; chỉ một nguồn thứ cấp (perk.hk, 2026-10-24); điều khoản, hạn dùng, việc đã cộng hay chưa đều chưa rõ (C §5 #9; `~/workspace/AGENTS.md`, mục "Token promotion rule").
3. Wonder Full cho consumer — ngày rollout: CHƯA XÁC MINH (chưa có ngày công bố, tính đến 11/2026) (B §17 + B CHƯA XÁC MINH #14). Giá Muse Code Power Usage $50/tháng / Maximum Usage $200/tháng chỉ là NGUỒN-THỨ-CẤP (B §17).
4. Muse for Small Business ở mức chính thức: CHƯA XÁC MINH — danh sách 15 connector nêu tên chỉ có ở nguồn thứ cấp (C §6 #2).
5. Phí nộp / phí niêm yết connector trên Connector Platform: CHƯA XÁC MINH — không nguồn nào nêu có phí hay miễn phí (B §17 + B CHƯA XÁC MINH #12). Không có giá hay chia doanh thu nào được công bố trên trang public của platform (B §17).
6. Toàn bộ mô hình SaaS (bán skill / bán MuseAI cho nhiều người): ĐỀ XUẤT, chưa phải mô hình đã có; 5 câu hỏi khung ở §8.6.3 đều CHƯA XÁC MINH, chờ 1 lượt nghiên cứu nghiệp vụ riêng sau (outline §8.6; quyết định D-Q3: skeleton).
7. Spaces shared-workspace (có dùng làm workspace chung cho team được không): CHƯA XÁC MINH, không quyết định dựa vào đó (`~/MEMORY.md`, mục 2026-11-30).
8. Ghi chú nguồn: outline §8.6 ghi nghiên cứu personal-only 2026-11-30 "ghi trong `~/AGENTS.md`" — kiểm tra lại 2026-12-06 không thấy trong `~/AGENTS.md`; bản ghi thực tế ở `~/MEMORY.md` (mục 2026-11-30). Đã đính chính vị trí nguồn trong §8.6.2 của file này.

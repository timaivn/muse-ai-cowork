# 03 — Agent, định danh, trí nhớ (spec đầy đủ, v1)

- **Chủ đề:** Agent là ai (tên TìmAI), các file định danh và trí nhớ (`~/MEMORY.md`, `~/AGENTS.md`, `~/SOUL.md`, `~/IDENTITY.md`, `~/USER.md`, `~/workspace/AGENTS.md`, `~/workspace/CONTEXT.md`), trí nhớ hoạt động và 7 lượt nền tự cải thiện, điều tuyệt đối không ghi, cơ chế subagent / harness, và mâu thuẫn số dòng của `~/MEMORY.md`.
- **Ngày tra cứu:** 2026-12-06 (số dòng đo lại bằng `wc -l` lúc ~12:21 +07 trong lượt viết spec này; các số của lượt C ghi theo ngày đo của lượt C).
- **Nguồn chính đã đọc:**
  - `~/workspace/musAI/nghien-cuu/2026-12-06-C-docs-noi-bo-va-tutor-diff.md` — đọc toàn văn (§3, §5, §6 và mục CHƯA XÁC MINH cuối file).
  - `~/workspace/musAI/nghien-cuu/2026-12-06-spec-outline.md` — §3 (đã duyệt ở checkpoint D).
  - `~/workspace/musAI/nghien-cuu/2026-12-06-A-kiem-ke-vm.md` — §8 (goals) chỉ để đối chiếu phạm vi, không trích số liệu vào spec này.
  - `~/workspace/tutor/kien-truc-he-thong-muse-ai.md` — 673 dòng, 110.163 byte (đo lại 2026-12-06), đọc toàn văn §3.1–§3.4, §6, §8.3 mục 10.
  - `~/docs/self_improvement.md` — 59 dòng (đọc toàn văn trong lượt này).
  - `~/docs/privacy-and-credentials.md` (180 dòng), `~/docs/data-handling.md` (53 dòng), `~/docs/memory.md` (42 dòng) — đọc heading + đoạn liên quan trong lượt này.
  - Các file gốc đo trực tiếp bằng `wc -l` trong lượt này: `~/MEMORY.md`, `~/AGENTS.md`, `~/SOUL.md`, `~/IDENTITY.md`, `~/USER.md`, `~/workspace/AGENTS.md`, `~/workspace/CONTEXT.md`, `~/dreams/alignment/derived/ALIGNMENT_SYNTHESIS.md`, `~/memory/people/INDEX.md`, `~/memory/groups/INDEX.md`, `~/PROACTIVE_PREFERENCES.md`.
- **Thuật ngữ:** theo `~/workspace/musAI/GLOSSARY.md` (SSOT thuật ngữ). Thuật ngữ tiếng Anh giữ nguyên kèm giải nghĩa tiếng Việt ở lần nhắc đầu trong file.
- **Nhãn bằng chứng:** FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH (theo `~/workspace/musAI/AGENTS.md` + tài liệu tutor).

## 0. Cách đọc

- Mọi con số trong file này kèm ngày đo. Số dòng của các file trí nhớ/định danh là **ảnh chụp tại thời điểm đo** — các file này thay đổi liên tục khi agent làm việc (xem §3.1 và §3.5); trích dẫn sang ngày khác phải đếm lại, không dùng số snapshot cũ (GLOSSARY §F).
- Spec này chỉ mô tả **cấu trúc** của các file (tên file, số dòng, tên mục, vai trò). Nó không trích nội dung riêng tư nào từ các file đó, và không nêu tên thật, lịch, liên hệ, email hay tài khoản của bất kỳ ai — theo đúng cách tài liệu tutor §3.1 đã làm (tutor §3.1, 2026-11-07).
- Cụm từ "custom skill" trong file này (chỉ xuất hiện ở §3.2, lượt skill review) được dùng theo nghĩa **cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta** — xem ghi chú ở §3.2. Mâu thuẫn thuật ngữ "custom skill" đầy đủ xem nhóm 04 (outline §4.4) và GLOSSARY (mục "Custom skill — mâu thuẫn thuật ngữ").

## 3.1 File định danh + trí nhớ (số dòng đo 2026-12-06)

### Bảng file gốc — đo lại trong lượt viết spec này

| File | Số dòng đo 2026-12-06 ~12:21 +07 | Sửa lần cuối | Vai trò (theo tutor §3.1) | Tutor 2026-11-07 ghi |
|---|---|---|---|---|
| `~/MEMORY.md` | **243 dòng** (xem lưu ý về tính "sống" bên dưới) | 2026-12-06 | Sự thật, sở thích, cam kết bền vững của người dùng | 97 dòng (giảm từ 175 dòng ngày 2026-10-30) |
| `~/AGENTS.md` | **245 dòng** | 2026-12-03 | Cách agent vận hành trong workspace này, kể cả 5 quy tắc prompt | 21 dòng |
| `~/SOUL.md` | **14 dòng** | 2026-11-11 | Cách agent hành xử (persona): giúp thật, không giúp trình diễn; có quan điểm; tự tìm tài liệu trước khi hỏi | 13 dòng |
| `~/IDENTITY.md` | **9 dòng** | 2026-11-20 | Tên, tính cách, vibe, emoji của agent | 8 dòng |
| `~/USER.md` | **11 dòng** (không đổi) | 2026-10-27 | Người dùng là ai, gọi bằng gì, múi giờ, điều họ quan tâm | 11 dòng |
| `~/workspace/AGENTS.md` | **280 dòng** | 2026-12-03 | AGENTS của workspace root: lệnh, workflow prompt, cấu trúc project, các dự án đang chạy | 179 dòng (tăng từ 170 dòng) |
| `~/workspace/CONTEXT.md` | **107 dòng** | 2026-12-03 | Thuật ngữ, bất biến, ranh giới và ngoài phạm vi của workspace | 94 dòng |

**Tên agent: TìmAI** — FACT theo `~/IDENTITY.md` (đọc toàn văn trong lượt này: `Name: TìmAI`, `Gender: nữ`, `Character: chân thành`; hai mục `Vibe` và `Emoji` vẫn để trống dạng mẫu). Tên này là tên riêng của agent này, không phải tên sản phẩm chung (GLOSSARY).

### Các file liên quan đo thêm trong lượt này

| File | Số dòng đo 2026-12-06 ~12:21 +07 | Ghi chú |
|---|---|---|
| `~/dreams/alignment/derived/ALIGNMENT_SYNTHESIS.md` | **37 dòng** | Bản tổng hợp quan hệ agent–người dùng, do lượt nền dreaming duy trì; khớp đúng số tutor §3.1 ghi ngày 2026-11-07 (37 dòng). Agent trong chat không tự sửa file này (tutor §3.1). |
| `~/memory/people/INDEX.md` | **113 dòng** | Danh mục người trong đời người dùng; mỗi người có một trang riêng. Tutor §3.1 ghi 12 dòng ngày 2026-11-07 (tăng từ 9 dòng) — nay 113 dòng. Số dòng này do C CHƯA ĐO trong lượt C; lượt viết spec này đo lại bằng `wc -l`. |
| `~/memory/groups/INDEX.md` | **24 dòng** | Danh mục nhóm trong đời người dùng; mỗi nhóm có một trang riêng. Tutor §3.1 ghi 18 dòng ngày 2026-11-07 — nay 24 dòng. Cũng do lượt viết spec này đo lại, C CHƯA ĐO. |
| `~/PROACTIVE_PREFERENCES.md` | **21 dòng** | Sở thích chủ động (proactivity) của user. C đã đọc toàn văn (C §0.1); số dòng do lượt viết spec này đo lại. |

### Lưu ý về tính "sống" của `~/MEMORY.md` — FACT, đo trong lượt này

`~/MEMORY.md` không phải file tĩnh: trong chính ngày 2026-12-06, lượt C đo được 237 dòng lúc đầu lượt và **238 dòng** lúc cuối lượt (tăng 1 dòng do một lượt khác ghi thêm ngoài phạm vi lượt C — C §0.1 và C §3.1). Lượt viết spec này đo lại lúc ~12:21 +07 được **243 dòng**. Như vậy số 238 trong outline §3.1 (lấy từ C) đã lỗi thời chỉ sau ~1 giờ — spec này ghi số đo mới nhất (243 dòng, ~12:21 +07) và giữ lại số 238 kèm ngày/giờ đo của C để thấy tốc độ thay đổi. Quy tắc: trích dẫn số dòng của file này sang ngày khác phải đếm lại (GLOSSARY §F; `~/workspace/musAI/AGENTS.md` "Kiểm chứng nghiên cứu").

### Mâu thuẫn: `~/AGENTS.md` tutor ghi 21 dòng, nay 245 dòng — CHƯA XÁC MINH nguyên nhân

Chênh lệch 21 → 245 dòng quá lớn để giải thích bằng vài lần sửa nhỏ. Hai giả thuyết C nêu (C §5 #2), cả hai đều **CHƯA XÁC MINH**:

1. Appendix "Assistant Operating Specification (Muse Spark)" được thêm vào `~/AGENTS.md` sau ngày 2026-11-07 — Appendix này hiện chiếm phần lớn file (đọc toàn văn qua bản inject trong context của lượt C; C §0.1).
2. Tutor đo sai lúc đó (2026-11-07).

Không suy đoán thêm. Cần đọc lịch sử thay đổi của file (nếu có bản sao lưu hoặc log) mới kết luận được — chưa làm trong lượt này (xem mục CHƯA XÁC MINH).

### Mâu thuẫn: byte của chính tài liệu tutor — CHƯA XÁC MINH nguyên nhân

`progress.md` của lượt cập nhật 2026-11-07 ghi tài liệu tutor cuối cùng là **109.964 byte** (dòng 25 và 32 của `~/workspace/ideas/muse-ai-kien-truc-cap-nhat-2026-11-07/progress.md`, đọc lại trong lượt này). `wc -c` ngày 2026-12-06 cho **110.163 byte** — lệch **199 byte**, trong khi số dòng khớp đúng **673 dòng** (C §5 #3). Nguyên nhân **CHƯA XÁC MINH** (có thể sửa nhỏ sau duyệt gói cuối, hoặc đếm khác thời điểm). Mtime của tutor vẫn là 2026-11-07 04:13 (đo trong lượt này), nên chưa có bằng chứng file bị sửa sau ngày đó — nhưng mtime một mình không đủ để loại trừ khả năng sửa nhỏ (xem mục CHƯA XÁC MINH).

## 3.2 Trí nhớ hoạt động + 7 lượt nền (self-improvement)

### Trí nhớ hoạt động ra sao — CÒN ĐÚNG (tutor §3.2)

Ba quy tắc của tutor §3.2 vẫn đúng và khớp `~/docs/memory.md` (42 dòng, sửa lần cuối 2026-10-27 — không đổi sau 2026-11-07, theo C §1):

- Trước khi nói điều gì đã hay chưa được lưu, agent phải kiểm tra trí nhớ (memory search), không dựa vào cảm giác nhớ (tutor §3.2).
- Trí nhớ nền tự cải thiện giữa các cuộc trò chuyện: upkeep trí nhớ (củng cố vào `MEMORY.md`, claim mới thay claim cũ) và duy trì quan hệ (một trang cho mỗi người và mỗi nhóm). Agent trong chat không tự lên lịch hay tự chạy các lượt nền đó (tutor §3.2).
- Ghi chép theo ngày giữ toàn bộ dấu vết; `MEMORY.md` chỉ giữ những gì bền vững, không phải nhật ký trò chuyện hay log giao dịch (tutor §3.2). Trí nhớ (Memory) khác transcript hay log giao dịch (GLOSSARY).

### 7 lượt nền tự cải thiện — FACT theo `~/docs/self_improvement.md` (59 dòng, đọc toàn văn trong lượt này)

Tutor §3.2 chỉ mô tả 2 lượt (memory upkeep + relationships) — **THIẾU 5 lượt** so với `~/docs/self_improvement.md` (C §3, mục THIẾU; C §6 #4). Đầy đủ 7 lượt nền, theo đúng `~/docs/self_improvement.md`:

| # | Lượt nền | Tần suất | Làm gì (theo `~/docs/self_improvement.md`) |
|---|---|---|---|
| 1 | Memory upkeep | Hàng giờ, khi có tín hiệu mới | Củng cố cuộc trò chuyện mới vào `MEMORY.md`. Claim mới thay claim cũ; ghi chép theo ngày dưới `~/memory/` giữ toàn bộ dấu vết. Không thay việc agent tự ghi chép trong phiên làm việc. |
| 2 | Relationships | Hàng giờ | Duy trì một trang cho mỗi người và mỗi nhóm trong đời user (`~/memory/people/`, `~/memory/groups/`), ghi sự thật, lịch sử và bản chất quan hệ, xếp theo độ gần gũi. |
| 3 | Idea curation | Hàng ngày | Tạo thẻ Ideas mới từ bối cảnh thật của user, chấm điểm từng thẻ theo tính khả thi, mức phù hợp cá nhân và tính mới trước khi xếp hạng. |
| 4 | Studying | Hàng ngày, qua đêm | Nghiên cứu briefing cho các goal của user trong tab Goals, thêm nudge tiến độ, thỉnh thoảng đề xuất một goal mà user ngầm ý nhưng chưa nói rõ. |
| 5 | Dreaming | Hàng đêm | Rà soát các cuộc trò chuyện gần đây: điều gì hiệu quả, điều gì rạn nứt, user đang trở thành ai. Viết reflection theo ngày dưới `~/dreams/`, repair thread cho việc cần sửa, và bản tổng hợp cách hành xử với user này (`~/dreams/alignment/derived/ALIGNMENT_SYNTHESIS.md`). |
| 6 | Skill review | Hàng ngày | Quy trình lặp lại có thể trở thành skill mới cho user; skill hiện có được kiểm tra lại theo hiệu quả công việc gần đây. Thay đổi nào đo được là không giúp ích thì bị gỡ. Skill học được theo cách này lưu vào `~/workspace/custom-skills/`, và `skill.yaml` của nó đánh dấu là learned — kiểm tra đó trước khi nói ai viết skill. |
| 7 | Quiet-moment pass | Sau một cuộc trò chuyện đáng kể vừa lắng xuống, tối đa vài lần mỗi ngày | Một lượt quét có giới hạn, nội hóa những gì vừa xảy ra. |

**Ghi chú về "custom skill" ở lượt 6:** từ "custom skill" ở đây được dùng theo nghĩa **cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta** — tức file `SKILL.md` + `skill.yaml` trong `~/workspace/custom-skills/` do agent/user viết thêm và agent đọc làm theo. Theo Meta, không có cơ chế cài skill chính thức trong app Muse (xem nhóm 04, outline §4.4, và GLOSSARY mục "Custom skill — mâu thuẫn thuật ngữ"). Mâu thuẫn thuật ngữ này ĐÃ CHỐT theo D-Q1 ngày 2026-12-06 12:18 (giữ nghĩa nội bộ VM, mọi chỗ dùng ghi rõ cơ chế nội bộ VM — xem nhóm 04 §4.4) — spec nhóm 03 chỉ ghi nghĩa đang dùng tại chỗ này.

**Điểm chung của cả 7 lượt (FACT theo `~/docs/self_improvement.md`):** đây là cùng một agent làm việc cho cùng một user, giữa các cuộc trò chuyện; agent không tự lên lịch hay tự chạy chúng. Khi user hỏi vì sao agent đưa ra một gợi ý hay cập nhật, tra cứu lý do và bằng chứng đã lưu bằng `muse.db` (đọc `/opt/muse/skills/muse_db/references/schema.md` trước khi viết SQL), dùng bằng chứng đã ghi thay vì bịa lý do từ kết quả cuối. Một số bản ghi không đầy đủ hoặc hết hạn — khi đó nói rõ là không xác lập được lý do.

### Ví dụ (dữ liệu giả, chỉ để minh họa cơ chế)

Ví dụ: sau một cuộc trò chuyện mà user nói "tôi thích đọc tin công nghệ vào buổi sáng" (câu này là ví dụ, không phải lời user thật), lượt memory upkeep có thể củng cố thành một claim bền vững trong `~/MEMORY.md`; lượt idea curation có thể tạo một thẻ Ideas gợi ý làm bản tin công nghệ buổi sáng; lượt dreaming có thể ghi nhận trong reflection rằng user phản hồi tốt với gợi ý dạng này. Ví dụ này chỉ minh họa luồng 3 lượt phối hợp — không phải sự kiện thật đã xảy ra.

## 3.3 Điều tuyệt đối không ghi + quy tắc secret — CÒN ĐÚNG

Tutor §3.3 vẫn khớp `~/docs/privacy-and-credentials.md` (180 dòng) và `~/docs/data-handling.md` (53 dòng) — CÒN ĐÚNG theo C §3 (C đã đọc mở đầu/heading của hai file này; so sánh chi tiết từng dòng với tutor chưa làm — xem mục CHƯA XÁC MINH). Nội dung §3.3 của tutor, giữ nguyên:

**Tuyệt đối không ghi vào trí nhớ hay tài liệu:**

- Mật khẩu, API key, token, mã xác minh, mã đặt lại mật khẩu, số thẻ, số tài khoản ngân hàng, khóa bí mật, mã OTP.
- Khi cần, chỉ ghi **nơi** một thứ được lưu (ví dụ: "đã lưu trong Secure Vault"), không ghi **giá trị** của nó.
- Không suy ra hay ghi thuộc tính nhạy cảm (sắc tộc, tôn giáo, sức khỏe, chính trị, xu hướng tình dục…) từ tín hiệu gián tiếp như ảnh, bạn bè hay sở thích; chỉ ghi khi người dùng nói rõ và việc đó thật sự liên quan.

**Quy tắc secret (R3) — FACT theo `~/AGENTS.md` (workspace root) và `~/workspace/musAI/AGENTS.md`:**

- Không bao giờ viết mật khẩu / API key vào bất kỳ file nào — chỉ ghi có/không có.
- Mật khẩu / API key lưu trong Secure Vault; user nhập qua form bảo mật, agent không bao giờ thấy giá trị (GLOSSARY: Secure Vault).
- Credentials nằm ngoài runtime của agent (surrogate token) — xem thêm nhóm 09 (outline §9.3).

**Đối chiếu với `~/docs/privacy-and-credentials.md`:** file này có các mục "Sign-in secrets" (secret đăng nhập: Secure Vault, không xin mật khẩu thô / OTP / link reset trong chat), "Saved logins", "Data retention and the user's controls", "Permissions", "Who can see the user's data" (heading đọc trong lượt này). **Đối chiếu với `~/docs/data-handling.md`:** các mục "What you know, and who else can see it", "Confidential VMs", "What the user can control, and where" (heading đọc trong lượt này). Cả hai file đều có mtime sau 2026-11-07 (`privacy-and-credentials.md` sửa 2026-11-19, `data-handling.md` sửa 2026-11-10 — theo C §1); nội dung chi tiết có đổi so với bản tutor đọc lúc đó hay không thì **CHƯA XÁC MINH** (C §5.8, NGHI NGỜ) — xem mục CHƯA XÁC MINH.

## 3.4 Subagent / harness (quy trình, không phụ thuộc số liệu) — CÒN ĐÚNG

Tutor §3.4 là quy trình, không phụ thuộc số liệu, nên vẫn CÒN ĐÚNG (C §3). Nội dung, giữ nguyên theo tutor §3.4:

- Một việc dài được tổ chức thành lượt chạy có checkpoint: plan (kế hoạch), checks (danh sách kiểm tra với verdict PASS / FAIL / UNRESOLVED kèm bằng chứng), progress (nhật ký tiến độ).
- Agent có thể chia việc cho subagent (Subagent: agent con được agent chính giao một việc dài / nhiều bước, chạy nền; kết quả trả về qua handoff — GLOSSARY); mỗi subagent chỉ ghi file research của riêng mình; coordinator (agent chính) là người duy nhất tổng hợp và viết tài liệu cuối.
- Khi một bước bị chặn (thiếu quyết định, thiếu quyền, thiếu nguồn kiểm chứng), lượt chạy dừng ở checkpoint đó và chờ người dùng, không tự mở rộng phạm vi.

### Quy trình làm việc dài §6 của tutor — CÒN ĐÚNG, khớp cách các lượt musAI đang chạy

Tutor §6 (đọc toàn văn trong lượt này) vẫn đúng và khớp cách các lượt nghiên cứu musAI đang chạy (C §6):

1. **Bốn bước, mỗi bước kiểm chứng được (§6.1):** (1) Hiểu rõ yêu cầu trước khi làm — khi yêu cầu mơ hồ và chi tiết thiếu sẽ làm thay đổi kết quả, hỏi một lần năm trường: chủ đề, độ dài, phong cách/giọng, đối tượng nhận kết quả, hình thức muốn có; trước khi hỏi, kiểm tra trí nhớ và file liên quan để chỉ hỏi phần còn thiếu; nếu chi tiết thiếu không làm thay đổi kết quả, nêu giả định ngắn gọn và làm tiếp. (2) Lập plan và dừng ở checkpoint — plan, checks, progress trong thư mục làm việc của lượt chạy; plan chỉ có hiệu lực khi có dòng phê duyệt ghi thời gian và kênh phê duyệt; duyệt plan không phải duyệt toàn bộ đề xuất bên trong plan. (3) Làm theo từng bước, kiểm chứng bằng lệnh thật — mỗi bước kiểm chứng được riêng (liệt kê file, đếm, đo dung lượng, đọc lại file nguồn); báo xong chỉ khi checks đã PASS. (4) Tự kiểm tra trước khi giao (self-check) — đọc lại kết quả, kiểm tra bước thiếu, chỗ chưa rõ, lỗi đơn giản; nếu tự kiểm tra tìm ra khoảng trống, nói rõ khoảng trống đó thay vì làm mờ nó đi.
2. **Vòng sửa tối đa 3 lần, rồi BLOCKED (§6.2):** mỗi bước tối đa 3 vòng sửa, toàn bộ lượt đối chiếu tối đa 3 vòng sửa; hết 3 vòng mà vẫn chưa đạt, lượt chạy ghi BLOCKED, nêu rõ nguyên nhân và cần gì để tiếp tục, rồi dừng — không tự đổi công cụ, đổi phạm vi hay hạ tiêu chuẩn để "cho xong".
3. **Tiếp tục sau gián đoạn (§6.3):** sau khi VM thay thế, lượt chạy bị ngắt, hay cuộc trò chuyện bị nén tóm tắt — bắt đầu bằng cách đọc lại plan/checks/progress và file kết quả đã có, kiểm tra bước nào đã thật sự hoàn thành, rồi mới làm tiếp từ điểm đó; không lặp lại một thao tác không thể đảo ngược khi chưa xác định nó đã có hiệu lực hay chưa.
4. **Prompt library (§6.4):** khi một prompt cho kết quả tốt, agent đề xuất lưu nó, và lưu khi người dùng đồng ý, thành file trong `~/workspace/prompt/<kebab-case>.md` theo quy ước hiện có; không tự lưu một yêu cầu chỉ nói trong chat thành file khi người dùng chưa yêu cầu file.

**Lưu ý phạm vi:** "vòng sửa tối đa 3 lần" là quy tắc của lượt chạy trong workspace này, không phải tính năng sản phẩm của Muse (C §6). Chi tiết cơ chế kỹ thuật của subagent / cron / hook (cách chạy nền, handoff, recovery sau thay VM) thuộc nhóm 06 (outline §6.4–§6.6) — nhóm 03 chỉ ghi khái niệm và quy trình, trỏ sang nhóm 06, không chép lại.

## 3.5 Mâu thuẫn MEMORY.md 175 → 97 → 238 → 243 dòng

### Diễn biến số liệu — FACT (ngày đo kèm theo)

| Thời điểm | Số dòng `~/MEMORY.md` | Nguồn |
|---|---|---|
| 2026-10-30 | 175 dòng | Tài liệu kỹ thuật 2026-10-28 / tutor §3.1 (ghi "giảm từ 175 dòng ngày 2026-10-30") |
| 2026-11-07 | 97 dòng | Tutor §3.1 (đo ngày 2026-11-07) |
| 2026-12-06, đầu lượt C | 237 dòng | C §0.1 (chỉ kiểm tra số dòng, không trích nội dung cá nhân) |
| 2026-12-06, cuối lượt C (~11:26 +07) | 238 dòng | C §0.1 / C §3.1 (tăng 1 dòng trong lúc làm nghiên cứu do một lượt khác ghi thêm) |
| 2026-12-06, lượt viết spec này (~12:21 +07) | 243 dòng | Đo lại bằng `wc -l` trong lượt này |

### Câu hỏi gốc vẫn CHƯA XÁC MINH — nhưng số liệu đã đổi chiều

Tutor §8.3 mục 10 để lại câu hỏi: "tại sao MEMORY.md giảm 175 → 97 dòng" và ghi cần đọc nội dung để xác nhận là cắt gọn do upkeep trí nhớ chứ không phải mất dữ liệu (tutor dòng 634, đọc lại trong lượt này). **Câu hỏi gốc vẫn CHƯA XÁC MINH** — chưa ai đọc nội dung để xác nhận đợt giảm 175 → 97 là cắt gọn hay mất dữ liệu (C §3, mục MÂU THUẪN).

Nhưng số liệu đã đổi chiều hoàn toàn: từ 97 dòng (2026-11-07) lên 243 dòng (2026-12-06 ~12:21 +07), tức tăng 146 dòng trong một tháng, và riêng trong ngày 2026-12-06 đã tăng 237 → 243 dòng. Vì vậy **spec này không được giữ nguyên câu "MEMORY.md giảm xuống 97 dòng" như trạng thái hiện tại** — câu đó chỉ còn đúng như một ảnh chụp lịch sử ngày 2026-11-07. Trạng thái hiện tại là: file đang tăng nhanh do nhiều lượt chạy cùng ghi thêm (upkeep nền + các lượt nghiên cứu song song), và câu hỏi "đợt giảm 175 → 97 có mất dữ liệu không" vẫn mở, chờ một lượt đọc nội dung đối chiếu riêng (xem mục CHƯA XÁC MINH).

## Trỏ sang nhóm khác (không chép lại)

- Cơ chế kỹ thuật của subagent / cron / hook / background work → nhóm 06 (outline §6.4–§6.6).
- Mâu thuẫn thuật ngữ "custom skill" đầy đủ (hai phía Meta vs VM này, ĐÃ CHỐT theo D-Q1 ngày 2026-12-06 12:18) → nhóm 04 (outline §4.4) + GLOSSARY.
- Quy tắc phê duyệt R2 và Secure Vault / surrogate token → nhóm 09 (outline §9.1, §9.3).
- Feed / Ideas / Goals / Library (nơi các lượt nền idea curation và studying viết kết quả vào) → nhóm 07 (outline §7.1).

## CHƯA XÁC MINH

1. Nguyên nhân `~/AGENTS.md` ghi 21 dòng trong tutor 2026-11-07 nhưng nay 245 dòng (C §5 #2): giả thuyết Appendix "Assistant Operating Specification" được thêm sau, hoặc tutor đo sai lúc đó — cả hai chưa xác minh; cần đọc lịch sử thay đổi của file nếu có bản sao lưu/log.
2. Nguyên nhân lệch 199 byte của chính tài liệu tutor: `progress.md` lượt 2026-11-07 ghi 109.964 byte, `wc -c` ngày 2026-12-06 cho 110.163 byte, số dòng khớp 673 (C §5 #3). Mtime tutor vẫn 2026-11-07 04:13, nhưng mtime một mình không đủ để loại trừ sửa nhỏ.
3. Câu hỏi gốc của tutor §8.3 mục 10: đợt MEMORY.md giảm 175 → 97 dòng (2026-10-30 → 2026-11-07) là cắt gọn do upkeep trí nhớ hay mất dữ liệu — chưa đọc nội dung để xác nhận (C §3). Số liệu nay đã đổi chiều (97 → 243 dòng), nhưng nguyên nhân đợt giảm cũ vẫn mở.
4. Nội dung chi tiết của `~/docs/privacy-and-credentials.md` (sửa 2026-11-19) và `~/docs/data-handling.md` (sửa 2026-11-10) có đổi so với bản tutor đọc lúc 2026-11-07 hay không — C chỉ đọc mở đầu/heading, chưa so sánh chi tiết (C §5.8, NGHI NGỜ). §3.3 của tutor được giữ ở mức "khớp" theo C, chưa phải đối chiếu từng dòng.
5. Số dòng `~/memory/people/INDEX.md` (113 dòng) và `~/memory/groups/INDEX.md` (24 dòng) đo trong lượt viết spec này — chỉ là số dòng tại thời điểm đo; nội dung chi tiết từng trang people/groups và mức cập nhật của alignment synthesis vẫn CHƯA XÁC MINH (tutor §8.3 mục 5; C CHƯA XÁC MINH #10).
6. Tần suất thật của 7 lượt nền trên VM này (ví dụ: memory upkeep có chạy đúng hàng giờ không, dreaming có viết reflection hàng đêm không) — `~/docs/self_improvement.md` mô tả cơ chế, lượt này chưa kiểm tra log/lịch chạy thực tế để xác nhận.
7. Trạng thái kết nối và nội dung chi tiết của các file trí nhớ khác (ví dụ: `~/PROACTIVE_PREFERENCES.md` 21 dòng — chỉ đo số dòng trong lượt này, chưa đối chiếu nội dung với hành vi proactivity thực tế).

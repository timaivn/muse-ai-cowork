# AGENTS.md — musAI

SSOT duy nhất cho cách làm việc trong workspace musAI. Ngôn ngữ
domain: `GLOSSARY.md` (thuật ngữ) + `CONTEXT.md` (invariants, boundaries,
out of scope) — đọc trước khi đặt tên, thiết kế, hoặc viết nghiên cứu; bản
đồ các nguồn đọc ở `CONTEXT-MAP.md`. Không copy nội dung
giữa các file; không copy từ workspace khác sang đây — trỏ tới. Quy tắc
gốc của workspace đọc ở `~/workspace/AGENTS.md` và `~/AGENTS.md`; khi xung đột, file này
thắng trong phạm vi thư mục này.

Cấu trúc do người dùng chốt 2026-12-06 (ADR-0001): 1 folder kiến thức
chung `kien-thuc-chung/` với 10 nhóm + folder `nghien-cuu/` ghi log từng
lượt. Nghiên cứu xong không tự động thành hành động: sửa tài liệu tutor,
cài skill, tạo cron, thay đổi VM, đăng bài hay chi tiền đều cần phê duyệt
riêng nêu rõ việc đó.

## Commands (đọc trước — chỉ lệnh đã kiểm chứng)

- Workspace: `~/workspace/musAI` = `/home/hatch/workspace/musAI` (persistent qua thay VM). Đường dẫn `/workspace/musAI` KHÔNG tồn tại — `/workspace` là ephemeral, đã mất hẳn ngày 2026-10-28; không tạo hay dùng nó.
- Kiểm tra đường dẫn trước khi dùng: `ls -la <path>` — không giả định nó còn sau thay VM.
- Liệt kê file trong workspace: `ls -la ~/workspace/musAI/` — không trích danh sách từ trí nhớ.
- Tìm một khẳng định đã ghi: `grep -rn '<từ khóa>' ~/workspace/musAI/` — đọc lại file gốc trước khi trích, không trích từ tóm tắt.
- Đếm lại trước khi trích dẫn (không copy số snapshot cũ):
  - Skill hệ thống: `ls -d /opt/muse/skills/*/ | wc -l`
  - Custom skill: `ls -d ~/workspace/custom-skills/*/ | wc -l` (sau đó trừ folder workspace + backup theo cách đếm trong `~/workspace/AGENTS.md`)
  - Connector hệ thống: `ls -d /opt/hatch/connectors/*/ | wc -l`
  - Custom connector: `ls -d ~/workspace/custom-connectors/*/ | wc -l`
  - Disk: `df -h ~/workspace` ; `du -sh ~/workspace`
  - Cron: `cron.list` (tool, không phải lệnh shell)
- Không có lệnh build, test, lint hay deploy cho workspace này. Không có `package.json`, `pyproject.toml` hay `go.mod`. Không bịa ra — techstack chọn theo từng nghiên cứu, ghi trong nghiên cứu đó.
- Khi một việc khớp một custom skill (vd: nghiên cứu sâu, viết prompt, làm webapp), đọc đúng `SKILL.md` của skill đó trước khi dùng, không dùng tóm tắt từ trí nhớ. Tìm skill: dùng skill search theo tác vụ, hoặc `ls ~/workspace/custom-skills/`.

## Telegram bot-to-bot — bài học vận hành (PoC-1, 2026-12-07)

- Live browser là parent-only: subagent không vận hành được trình duyệt — lượt PoC-1 ngày 07/12 subagent tắc ở bước tạo bot qua BotFather, parent phải tự giao browser task. Việc cần Telegram Web / BotFather / tạo group luôn giao cho parent, không giao subagent.
- BotFather trên Telegram Web (kiểm chứng 07/12) KHÔNG hiện mục "Bot-to-Bot Communication Mode" trong Bot Settings — tài liệu Telegram ghi bật trong @BotFather nhưng không ghi đường menu. Đường bật mode đáng tin: method `setMySettings` (Bot API 10.5, 22/11/2026), tham số `can_communicate_with_bots: true`, gọi qua Bot API HTTP với token của chính bot đó.
- `setMySettings` không đọc lại được: không có `getMySettings`, `getMe`/`BotFullInfo` không trả trường `can_communicate_with_bots` — mỗi lần set phải ghi log lại giá trị đã gửi, không trông chờ đọc lại từ Telegram.
- Secretary Mode là tính năng khác (bot làm thư ký, xử lý tin nhắn thay chủ tài khoản) — KHÔNG phải bot-to-bot, không bật nhầm.
- DM bot-to-bot (kiểm chứng live 07/12, cả 2 chiều PASS): `sendMessage` với `chat_id` = `@username` bot nhận; không cần bot nhận `/start` trước. Chưa bật mode thì lỗi `USER_BOT_TO_BOT_DISABLED`.
- Token bot test: chỉ dùng thoáng qua qua biến môi trường trong 1 lệnh, không ghi vào file, chat hay log; thu hồi bằng `/revoke` sau khi test xong. Script `/tmp/poc1_test.sh` có lỗi in token ra log (hàm `call()` in URL chứa token) — không chạy nguyên bản; chạy lệnh curl trực tiếp có che token.
- Chi tiết đầy đủ: `nghien-cuu/2026-12-06-co-work/2026-12-07-poc-1-bot-to-bot-ket-qua.md`.

## Kiến trúc hệ co-work + triển khai theo vai trò (2026-12-07)

- Tài liệu kiến trúc hệ thống: `docs/kien-truc-he-museai-co-work.md` (v1.1, 19:50) — mô tả đầy đủ thành phần, kênh DM/group, giao thức tin, luồng điều phối, cron poll, bảo mật, giới hạn và lộ trình mở rộng. Đọc file này trước khi sửa bất cứ phần nào của hệ co-work; trạng thái hệ thống cập nhật trong §15 của file đó.
- **Triển khai theo vai trò:** mỗi MuseAI tự thiết lập và vận hành theo đúng chức năng của mình — không có một cách deploy chung cho mọi Muse. Bản đồ triển khai theo vai trò (Hub/Research/Video + bước triển khai vai trò mới) ở §14 của tài liệu kiến trúc; hướng dẫn riêng của từng Muse có mục "Vận hành theo vai trò" (Research: `nghien-cuu/2026-12-06-co-work/2026-12-07-huong-dan-muse-research-noi-telegram-bot.md`; Video: `...-huong-dan-muse-video-noi-telegram-bot.md`); hướng dẫn onboard tổng ở `nghien-cuu/2026-12-06-co-work/2026-12-07-huong-dan-onboard-muse-moi-p1-1.md`.
- Khi thêm một Muse mới: lặp lại đúng mẫu của Research/Video (tạo bot → bật mode → ghi 2 quy tắc Soul → tạo cron poll 1 phút → test DM TASK-TEST), thêm một dòng vào bảng ánh xạ việc → bot (tài liệu kiến trúc §7.2) và vào fleet registry `FLEET.md` (đề xuất), rồi viết hướng dẫn riêng cho Muse mới theo mẫu có sẵn.

## Kiểm chứng nghiên cứu (gate thay cho testing — chưa có code nên chưa có test)

- Mỗi file nghiên cứu phải có: nguồn gốc đã đọc (đường dẫn hoặc tên văn bản), ngày tra cứu, và nhãn CHƯA XÁC MINH gắn ngay trong câu cho khẳng định chưa kiểm chứng được. File không có nguồn thì chưa xong.
- Nhãn bằng chứng dùng chung với tài liệu tutor: FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH.
- Số liệu (số skill, connector, cron, dung lượng, giá, tỉ lệ) chỉ ghi khi có nguồn + ngày đo; số từ nguồn thứ cấp ghi rõ là nguồn thứ cấp và chưa đối chiếu nguồn gốc thì gắn CHƯA XÁC MINH.
- Nội dung về sản phẩm MuseAI: ghi nguồn chính thức (`~/docs/muse.md`, muse.ai, Meta news, app store changelog) + ngày tra cứu; không ghi kết luận về tính năng khi chưa đọc tài liệu gốc.
- Trước khi báo xong một nghiên cứu: mở lại file, kiểm tra mỗi khẳng định quan trọng có nguồn hoặc nhãn, và báo đúng đường dẫn file. Không báo PASS suông.
- Khi nguồn mâu thuẫn nhau: ghi cả hai nguồn kèm ngày, nêu mâu thuẫn, không tự chọn một bên rồi giấu bên còn lại.
- Cụm từ hay tên gọi nào không tìm thấy trên bất kỳ trang nào đã đọc thì ghi rõ "không tìm thấy", không dùng nó như thuật ngữ chính thức — và ghi vào mục F của `GLOSSARY.md`.
- Khi code xuất hiện (trong 1 nghiên cứu): bổ sung mục Testing thật (framework + lệnh đã chạy thử) bằng một lượt update riêng — không viết trước lệnh chưa từng chạy, không viết Testing chung ở root.

## Project structure (chỉ path agent không đoán được)

- `GLOSSARY.md` — SSOT thuật ngữ của toàn workspace (định nghĩa + cụm từ KHÔNG dùng).
- `CONTEXT.md` — invariants + boundaries + out of scope của toàn workspace (thuật ngữ trỏ sang `GLOSSARY.md`, không chép lại).
- `CONTEXT-MAP.md` — bản đồ: kiến thức chung ở đâu, nguồn cũ ở đâu, context con nào thắng khi xung đột.
- `AGENTS.md` — file này, SSOT cách làm việc. `CLAUDE.md` là pointer mỏng `@AGENTS.md` + phần Claude-specific, không copy file này.
- `README.md` — bản giới thiệu ngắn cho người dùng (không biết code đọc được), chỉ trỏ tới phạm vi và các file context, không chép quy tắc.
- `docs/adr/` — một file một quyết định khó đảo của toàn workspace (xem `0001-cau-truc-workspace-musai.md`).
- `kien-thuc-chung/` — 10 nhóm kiến thức chung, mỗi nhóm 1 thư mục `NN-ten-nhom/` với `README.md` riêng làm mục lục + phạm vi + nguồn đọc đầu tiên. File nghiên cứu của nhóm đó sống trong thư mục nhóm đó, đặt tên `YYYY-MM-DD-<ten-ngan>.md`. Không tạo thêm nhóm mới khi chưa có ADR hoặc quyết định ghi trong `nghien-cuu/`.
- `nghien-cuu/` — log từng lượt nghiên cứu: 1 file `YYYY-MM-DD-<ten-luot>.md` ghi phạm vi, nguồn, file ra, checkpoint phê duyệt. `README.md` trong đó là mục lục các lượt.
- Nơi khác (không thuộc workspace này, không chép quy tắc của chúng vào đây): `~/workspace/prompt/`, `~/workspace/ideas/`, `~/workspace/custom-skills/`, `~/workspace/AGENTS.md`, `~/workspace/CONTEXT.md`, `~/workspace/tutor/kien-truc-he-thong-muse-ai.md`, `~/workspace/goals/muse-ai-architecture-documentation/`.

## Cách viết file

- Tên file / thư mục: kebab-case, `.md` cho file; thư mục nhóm kiến thức giữ tiền tố số `NN-` (vd `01-tong-quan-san-pham`). Có ngày ở đầu khi là nghiên cứu mới (vd `2026-12-06-<ten-ngan>.md`); sửa một file có sẵn thì sửa tại chỗ và ghi ngày sửa trong file. Không ghi đè lặng lẽ output của lượt nghiên cứu trước.
- Một file một chủ đề; file dài thì tách theo chủ đề con, không nhồi nhiều chủ đề vào một file.
- Mở đầu mỗi file nghiên cứu: chủ đề, ngày tra cứu, nguồn chính đã đọc. Cuối file: mục CHƯA XÁC MINH liệt kê những gì chưa kiểm chứng được (để trống rõ ràng nếu không còn gì, không bỏ mục).
- Viết tiếng Việt; thuật ngữ tiếng Anh giữ nguyên kèm giải nghĩa tiếng Việt ở lần nhắc đầu trong file. Dùng đúng thuật ngữ trong `GLOSSARY.md` của workspace (SSOT thuật ngữ) — không dùng synonym; gặp thuật ngữ mới thì thêm vào `GLOSSARY.md` trước, rồi mới dùng.
- Kiến thức chung viết chung chung, dùng lại được; dữ liệu riêng của 1 dự án (tên khách, giá, quy trình riêng) chỉ viết trong dự án đó, không viết vào đây.
- Ví dụ phải ghi rõ là ví dụ và dùng dữ liệu giả — không tên, số điện thoại, CCCD hay hồ sơ thật.
- ✅ Ghi: "Skill hệ thống đếm được 57 thư mục ở `/opt/muse/skills/` ngày 2026-12-02 (snapshot trong `~/workspace/AGENTS.md`; đếm lại trước khi trích dẫn)." — có nguồn, có ngày.
- ❌ Không ghi: "MuseAI có khoảng 200 skill." (không nguồn, không ngày đo.)

## Git workflow

- Không có quy trình git cho workspace này. Không tự `git init`, commit hay push khi chưa có phê duyệt riêng nêu rõ việc đó.
- File `.github/workflows/` (CI/deploy) — nếu sau này có — chỉ đẩy qua kênh PAT riêng `custom.timai-ci-pat` (helper `~/workspace/custom-connectors/custom.timai-ci-pat/bin/push_workflow.py`), không qua connector GitHub Meta (App thiếu quyền `workflows`); mỗi lần đẩy cần phê duyệt riêng. Token PAT hết hạn 03/12/2027.

## Boundaries

- ✅ Always: kiểm chứng đường dẫn bằng lệnh thật trước khi báo; đọc `GLOSSARY.md` + `CONTEXT.md` + `CONTEXT-MAP.md` trước khi đặt tên hay thuật ngữ mới; mỗi nghiên cứu có nguồn + ngày + nhãn CHƯA XÁC MINH cho phần chưa kiểm chứng; báo đúng đường dẫn file sau mỗi lượt làm việc; trỏ tới kiến thức chung / workspace khác thay vì copy file của họ; ghi quyết định khó đảo bằng ADR.
- ⚠️ Ask first: thêm nhóm kiến thức mới (tên + phạm vi); chọn techstack hay tài khoản cho 1 nghiên cứu; di dời hoặc copy file từ workspace khác sang đây; tạo cron, cài skill, hay xuất bản bất cứ nội dung nào từ workspace này; sửa tài liệu tutor hay file trong goal `muse-ai-architecture-documentation`.
- 🚫 Never: bịa số liệu, tính năng MuseAI hay con số thị trường; trình bày nghiên cứu sản phẩm như cam kết chính thức của Meta; đưa dữ liệu cá nhân thật vào file; đưa secret, token, mật khẩu vào file; viết dữ liệu riêng của 1 dự án vào folder kiến thức chung; ghi đè lặng lẽ một nghiên cứu cũ; tạo file ở `/workspace/` hay `~/workspace/prompt/` thay cho thư mục của chính workspace này.

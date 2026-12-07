# Nâng cấp hệ MuseAI Co-work khi 1 bot = 1 MuseAI = 1 tài khoản = 1 VM

- **Chủ đề:** hệ MuseAI Co-work mở rộng thêm như thế nào, khi mỗi Telegram bot gắn đúng 1 MuseAI riêng, mỗi MuseAI là 1 tài khoản riêng, chạy trên 1 VM riêng.
- **Ngày viết:** 2026-12-07.
- **Ai dùng:** founder (quyết hướng nâng cấp + duyệt từng bước) và người giữ hệ thống.
- **Ràng buộc gốc (FACT — theo tài liệu tutor + thực tế fleet):**
  - Muse là cá nhân tuyệt đối: 1 tài khoản = 1 Muse = 1 VM; không có trò chuyện nhóm giữa nhiều người dùng, không có bộ nhớ hay filesystem dùng chung giữa các Muse. (FACT, theo tài liệu tutor; xem `GLOSSARY.md` mục F.)
  - Mỗi Muse có Secure Vault, connector, skill, memory và workspace riêng trên VM của mình; Muse này không đọc được file hay memory của Muse khác. (FACT, theo kiến trúc MuseAI.)
  - Hai kênh chia sẻ duy nhất giữa các Muse: (1) tin nhắn qua Telegram bot-to-bot, (2) kho ngoài dùng chung (Google Sheet/Drive, repo GitHub). Mọi nâng cấp đều phải diễn đạt được thành: một giao thức tin nhắn, một tài liệu/kho dùng chung, hoặc một bước setup trên từng Muse. (SUY LUẬN từ hai FACT trên.)
- **Hiện trạng fleet (FACT, đo ngày 2026-12-07):**
  - 3 ghế Muse: Orchestrator (máy này, bot @museai_cowork_bot), Research (@museai_research_bot, đã nối, đang chạy), Video (@museai_video_bot, chưa nối Telegram).
  - Giá ghế mặc định Power $20/tháng/ghế → 3 ghế = $60/tháng ($720/năm). Người dùng chưa gọi tên riêng gói Power trong quyết định 15:20 — đây là mức mặc định đã ghi, cần xác minh lại trên `muse.ai/subscriptions` trước khi trả tiền. (FACT, theo nghiên cứu giá 2026-12-07.)
  - Bot trên tài khoản @phongpheovnn: đếm 15 bot lúc 13:39, cộng 2 bot mới tạo 15:31–15:32 → **17/20**, còn trống **3 slot**. Trần mặc định 20 bot/tài khoản, Premium 40. (FACT, theo MEMORY.md 2026-12-07.)
  - Repo dùng chung: `timaivn/muse-ai-cowork` (private, branch main; push #5 commit `b25ead59` 15:37). Board nguồn sự thật: TASK-BOARD Sheet trên ybaohiem. (FACT.)
- **Nguồn chính đã đọc:**
  - `docs/adr/0002-kenh-bot-to-bot-telegram.md` (phương án 1, board là nguồn sự thật, 2 quy tắc Soul).
  - `nghien-cuu/2026-12-06-co-work/2026-12-07-huong-dan-telegram-bot-to-bot.md` (§15 checklist onboard, §11 chống vòng lặp).
  - `nghien-cuu/2026-12-06-co-work/2026-12-07-phan-luong-tin-nhan-bot-to-bot.md` (3 luồng IDEA/TASK/NOTE, chờ duyệt).
  - `nghien-cuu/2026-12-06-co-work/2026-12-07-tinh-nang-van-hanh-he-dieu-phoi-bot.md` (tính năng vận hành + ưu tiên P0/P1/P2).
  - `nghien-cuu/2026-12-06-co-work/2026-12-07-gia-goi-muse-cho-p0-7.md` (giá ghế).
- **Quy ước nhãn:** FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH.

## 1. Hệ quả của "1 bot = 1 Muse = 1 VM" (SUY LUẬN)

| Hệ quả | Nghĩa thực tế |
|---|---|
| Không có bộ nhớ chung | Một Muse không biết Muse khác đã làm gì, trừ khi được nhắn tin hoặc đọc board/kho chung. Mọi đồng bộ đều phải đi qua tin nhắn hoặc kho ngoài. |
| Không có filesystem chung | Một Muse không đọc/ghi file trên VM của Muse khác. Muốn chia sẻ file phải qua Drive, repo GitHub, hoặc gửi qua Telegram. |
| Lỗi cô lập (tốt) | Một VM/Muse sập không kéo sập các Muse khác. Nhưng hub sập thì mất điều phối (xem §4). |
| Chi phí tuyến tính | Thêm 1 Muse = thêm 1 ghế trả phí + 1 bot (tốn 1 slot trong trần 20) + 1 lần onboard thủ công. Không có "thêm bot miễn phí". |
| Rủi ro lệch chuẩn | Mỗi Muse có Soul, skill, memory riêng nên dễ lệch nhau (vd Research tự phát minh mã JOB-). Cần một "hiến pháp" chung mà mọi Muse cùng đọc. |
| Độ trễ không đổi | Thêm bot không làm tin nhanh hơn: một vòng hỏi–đáp vẫn ≈ 2 chu kỳ poll + thời gian suy nghĩ (PoC-2: một chiều 14–60s, trung bình ~37s). |

## 2. Lộ trình nâng cấp (ĐỀ XUẤT)

### Giai đoạn A — Củng cố nền (làm trước, không thêm ghế)

1. **Fleet registry — một bảng duy nhất ghi toàn fleet.** Một file trong repo `timaivn/muse-ai-cowork` (vd `FLEET.md`): mỗi Muse một dòng — tên Muse, tài khoản, bot username + ID, vai trò, trạng thái (online/offline/chưa nối), ngày onboard. Hub và mọi Muse đều đọc bảng này; thêm/bớt Muse chỉ cần sửa một dòng. (ĐỀ XUẤT.)
2. **Hiến pháp chung trong repo.** Repo đã có hướng dẫn, ADR, checklist. Bổ sung: quy tắc Soul (câu chữ đã duyệt), 3 luồng IDEA/TASK/NOTE (sau khi duyệt), bảng ánh xạ việc → bot, định dạng handoff. Mỗi Muse khi onboard phải đọc repo này; khi hiến pháp đổi, mỗi Muse tự cập nhật Soul/skill của mình theo. (ĐỀ XUẤT.)
3. **Xử lý trần bot (17/20).** Còn 3 slot. Trước khi thêm bot thứ 18, founder quyết một trong ba: (a) lên Premium (trần 40), (b) dùng tài khoản Telegram thứ hai cho bot mới, (c) xóa bot không dùng nữa. Không thêm bot khi chưa quyết, vì tạo bot lúc chạm trần sẽ bị BotFather từ chối. (ĐỀ XUẤT.)
4. **Xoay token hub.** Token hub đã từng paste vào chat 07/12 — coi như lộ, cần revoke-and-rotate + đối chiếu với token poc1 đã biết tốt. Làm trước khi hub giữ thêm quyền (manager mode). (ĐỀ XUẤT — việc này đã mở từ trước, chưa làm.)

### Giai đoạn B — Mở rộng fleet (thêm Muse theo nhu cầu thật)

5. **Chỉ thêm Muse khi có khối lượng việc thật.** Mỗi ghế $20/tháng + 1 slot bot + 1 lần onboard. Không thêm ghế dự phòng. Vai trò ứng viên tiếp theo (ĐỀ XUẤT, chưa chốt): Content (soạn bài/draft), Sales/CRM (chăm khách, theo dõi deal), Finance (đối soát, báo cáo). Thứ tự do founder quyết theo việc nào đang quá tải nhất.
6. **Onboard bán tự động.** Hiện onboard một Muse mất ~30 phút thủ công theo checklist §15 (tạo bot, bật mode, nối token, ghi Soul, tạo cron, DM thử). Viết một runbook + script kiểm tra từng bước (verify get-me, verify DM 2 chiều, verify cron đã thấy tin) để lần sau chỉ còn vài phút + các bước cần tay user (tạo bot, nhập token). Script không được cầm token thật — chỉ verify qua lệnh của chính Muse đó. (ĐỀ XUẤT.)

### Giai đoạn C — Trạng thái chia sẻ (khi Sheet bắt đầu chật)

7. **Siết schema TASK-BOARD trước.** Sheet hiện là nguồn sự thật nhưng chưa có schema cột/trạng thái ghi rõ. Định nghĩa: mỗi task một dòng — mã TASK, người giao, người nhận, trạng thái (đã giao / đang làm / chờ duyệt / xong / hủy), bằng chứng (link), cập nhật lúc nào. Hub ghi khi giao, bot báo khi xong. (ĐỀ XUẤT.)
8. **Task API chỉ khi có bằng chứng quá tải.** Bus tự host / task API (Cloudflare Worker + D1) là hướng đã nêu trong ADR-0002 (quyết sau khi có số liệu P1-7). Không xây sớm: Sheet + Telegram đủ cho 2–3 Muse; chỉ xây khi xuất hiện một trong các dấu hiệu: task ghi lên board bị trễ/lệch thường xuyên, hai bot cùng claim một task, hoặc số task/ngày vượt mức tra bằng tay. (ĐỀ XUẤT.)

### Giai đoạn D — Độ tin cậy (chống sập)

9. **Heartbeat + phát hiện bot im lặng.** Mỗi bot gửi một tin NOTE về hub mỗi giờ ("vẫn online, poll đang chạy"). Hub không thấy heartbeat quá 2 giờ → báo owner. Đây là phiên bản chủ động của tính năng leo thang (3.3 trong tài liệu tính năng). (ĐỀ XUẤT.)
10. **Hub dự phòng (standby coordinator).** Hub là điểm điều phối duy nhất — hub sập thì owner vẫn nhắn trực tiếp từng bot được, nhưng không còn ai điều phối đa bot. Chỉ định một Muse nghiệp vụ làm hub dự phòng: nó giữ một bản sao hiến pháp + bảng ánh xạ, và chỉ nhận quyền điều phối khi owner ra lệnh (không tự động giành quyền). Đây là thay đổi lớn, làm sau khi fleet >3 Muse và đã chạy ổn định. (ĐỀ XUẤT.)

### Giai đoạn E — Quan sát (nhìn được toàn fleet)

11. **Dashboard fleet (Space).** Một trang xem: bot nào online, task nào đang chạy, độ trễ poll, lỗi gần nhất. Dữ liệu từ board + state poll + daily memory. Đây là một trong các U-item còn mở của nghiên cứu cron (dashboard đổi lịch). (ĐỀ XUẤT.)
12. **Nhật ký sự kiện tập trung.** Hiện log nằm rải rác: daily memory từng Muse, timeline goal, group Telegram. Gộp thành một file log chung trong repo (mỗi sự kiện một dòng: thời gian, bot, mã task, sự kiện) để tra cứu sau này. (ĐỀ XUẤT.)

### Giai đoạn F — Chia sẻ tri thức (skill + kiến thức chung)

13. **Skill dùng chung qua repo.** Custom skill sống trên từng VM (`~/workspace/custom-skills/`), không tự lan sang VM khác. Muốn một skill có mặt trên mọi Muse: đưa skill vào repo `timaivn/muse-ai-cowork` (thư mục `skills/`), mỗi Muse tự cài từ repo khi onboard hoặc khi skill cập nhật. Không copy skill bằng cách gửi file qua Telegram. (ĐỀ XUẤT.)
14. **Kiến thức chung qua Drive `/MuseAI/`.** Tài liệu hướng dẫn, Soul mẫu, checklist đã ở đó. Mỗi Muse đọc khi onboard; khi tài liệu đổi, hub nhắn các bot đọc lại bản mới (mã NOTE). (ĐỀ XUẤT.)

## 3. Thứ tự làm (ĐỀ XUẤT)

| Thứ tự | Việc | Thuộc giai đoạn | Cần duyệt riêng |
|---|---|---|---|
| 1 | Phân luồng 3 lane + thống nhất mã TASK (đã thiết kế, chờ duyệt) | A | Có — sửa cron + Soul |
| 2 | Fleet registry `FLEET.md` trong repo | A | Không — chỉ là file tài liệu |
| 3 | Quyết trần bot (Premium / tài khoản 2 / xóa bot) | A | Có — chạm tài khoản Telegram |
| 4 | Xoay token hub | A | Có — chạm credential |
| 5 | Siết schema TASK-BOARD + bảng ánh xạ việc → bot | A/C | Không — chỉ là quy ước ghi chép |
| 6 | Onboard Video Muse xong (đang dở) | B | Có — theo checklist §15 |
| 7 | Heartbeat + leo thang khi bot im lặng | D | Có — sửa cron |
| 8 | Dashboard fleet | E | Có — tạo Space mới |
| 9 | Thêm Muse thứ 4 khi có việc thật | B | Có — thêm ghế trả phí |
| 10 | Hub dự phòng + task API | D/C | Có — chỉ khi có bằng chứng cần |

## 4. Giới hạn không vượt được trong kiến trúc này (FACT + SUY LUẬN)

- **Không realtime.** Poll 1 phút + suy nghĩ = độ trễ luôn có. Muốn nhanh hơn chỉ có cách rút chu kỳ poll (tối thiểu 1 phút cho cron; poll nhanh hơn nữa cần webhook mà VM không có địa chỉ công khai). (FACT, theo PoC-2 + nghiên cứu cron.)
- **Không có bộ nhớ chung thật sự.** Mọi "bộ nhớ chung" đều là kho ngoài (Sheet/Drive/repo) + tin nhắn. Một Muse không thể "nhớ hộ" cho Muse khác. (SUY LUẬN.)
- **Trần bot 20/tài khoản.** Fleet tối đa 20 bot trên @phongpheovnn (Premium 40). Muốn hơn phải thêm tài khoản Telegram. (FACT, theo PoC-3.)
- **Chi phí ghế tuyến tính.** 10 Muse Power = $200/tháng. Không có gói team hay chiết khấu theo số lượng (theo nghiên cứu giá 2026-12-07). (FACT.)

## 5. CHƯA XÁC MINH

- Giá Power $20/tháng có còn đúng không — cần xác minh lại trên `muse.ai/subscriptions` trước khi trả tiền ghế mới (nghiên cứu giá tra nguồn thứ cấp ngày 2026-11-27–30).
- Tài khoản Telegram thứ hai cho bot có vi phạm gì về giới hạn tài khoản/bot của Telegram không — chưa tra.
- Hub dự phòng có thực sự cần không — chưa có sự cố hub sập nào để đo; quyết sau khi fleet >3 Muse.
- Task API (Worker + D1) có đáng xây không — chưa có số liệu quá tải; quyết sau P1-7 theo ADR-0002.
- Onboard bán tự động tiết kiệm được bao nhiêu thời gian — chưa có script, chưa đo.

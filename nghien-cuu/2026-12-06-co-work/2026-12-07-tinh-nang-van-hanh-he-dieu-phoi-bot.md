# Tính năng vận hành hệ điều phối bot (hub @museai_cowork_bot)

- **Chủ đề:** các tính năng cần có để vận hành hệ thống nhiều Muse qua Telegram bot-to-bot, trong đó MuseAI (máy này) + bot @museai_cowork_bot làm điều phối chung.
- **Ngày viết:** 2026-12-07.
- **Ai dùng:** founder (duyệt ưu tiên + phê duyệt từng tính năng cần thay đổi hệ thống) và người giữ cron poll hub.
- **Kiến trúc đã chốt (theo yêu cầu founder 2026-12-07 19:18):**
  - MuseAI (máy này) kết nối bot @museai_cowork_bot làm **điều phối chung**.
  - Owner mention hub (`@museai_cowork_bot`) trong group hoặc DM hub → hub điều phối các bot khác.
  - Owner vẫn được mention trực tiếp từng bot nghiệp vụ trong group, hoặc DM trực tiếp bot đó (đi tắt, không qua hub).
- **Nguồn chính đã đọc:**
  - `nghien-cuu/2026-12-06-co-work/2026-12-07-huong-dan-telegram-bot-to-bot.md` (§9 định dạng tin, §10 hai quy tắc Soul, §11 chống vòng lặp, §15 checklist onboard).
  - `nghien-cuu/2026-12-06-co-work/2026-12-07-phan-luong-tin-nhan-bot-to-bot.md` (thiết kế 3 luồng IDEA/TASK/NOTE, chờ duyệt).
  - `docs/adr/0002-kenh-bot-to-bot-telegram.md` (phương án 1, board là nguồn sự thật).
  - `~/workspace/goals/telegram-muse-multi-account-connection/crons/minutely/telegram-hub-poll-1m__interval@1m.md` (body cron poll hub hiện tại).
  - `~/memory/2026-12-07.md` (lưu lượng thật ngày 07/12: TASK-001, TASK-TEST, TASK-OWN-20261207-1/2, TASK-002, JOB-001/JOB-002).
- **Quy ước nhãn:** FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH. Trạng thái mỗi tính năng: **Đã có** (đang chạy), **Cần làm** (chưa có), **Chờ duyệt** (đã thiết kế, cần founder duyệt trước khi áp dụng).

## Nhóm 1 — Điều phối qua hub (lõi hệ thống)

### 1.1 Nhận yêu cầu từ owner và phân loại (Cần làm — mở rộng từ đã có)
- **Đã có:** hub tự trả lời khi owner nhắn DM hoặc mention/reply hub trong group test (trường hợp A của cron, sửa 18:33). Việc nhỏ làm ngay trong lượt; việc lớn trả lời đã nhận + chuyển chat chính.
- **Cần thêm:** phân loại yêu cầu thành (a) việc hub tự làm được, (b) việc của một bot nghiệp vụ cụ thể (Research/Video/...), (c) việc cần nhiều bot, (d) câu hỏi/trạng thái. Phân loại dựa trên nội dung + mã luồng (TASK/IDEA/NOTE, xem tài liệu phân luồng). (ĐỀ XUẤT.)
- **Ví dụ (giả):** owner nhắn "tìm giúp anh 5 nguồn về thị trường X" → hub nhận ra đây là việc nghiên cứu → chuyển Research. Owner nhắn "làm video giới thiệu Y" → chuyển Video. (Ví dụ.)

### 1.2 Chuyển việc cho bot đúng + cấp mã TASK (Đã có một phần)
- **Đã có:** hub gửi TASK cho Research qua DM/group (TASK-001 18:20, TASK-002 18:57), ký tên đầy đủ, theo dõi lượt gửi trong state (`task_rounds`).
- **Cần thêm:** bảng ánh xạ việc → bot (ai làm gì) để hub không phải đoán mỗi lần; khi thêm bot mới, chỉ cần thêm một dòng vào bảng thay vì sửa logic cron. (ĐỀ XUẤT.)
- **Bảng ánh xạ gợi ý (ĐỀ XUẤT):** Research = tìm kiếm, tổng hợp, nghiên cứu thị trường, tra cứu; Video = làm video, edit, render; bot mới sau này = thêm dòng mới. Bảng này sống trong `CONTEXT.md` hoặc file cấu hình của goal, không hard-code trong body cron.

### 1.3 Gộp kết quả nhiều bot thành một báo cáo cho owner (Cần làm)
- Khi một việc cần nhiều bot (vd Research tìm nguồn → Video làm video từ nguồn đó), hub nhận kết quả từng bot rồi gộp thành một báo cáo duy nhất gửi owner, thay vì owner phải đọc từng tin rời rạc. (ĐỀ XUẤT.)
- Cần định dạng kết quả chuẩn giữa các bot (handoff): mỗi bot trả kết quả kèm mã TASK gốc + tóm tắt + đường dẫn file/bằng chứng (nếu có). (ĐỀ XUẤT.)

### 1.4 Task đa bot: tuần tự và song song (Cần làm)
- **Tuần tự:** bot A xong → hub chuyển kết quả của A cho bot B làm tiếp (vd Research xong → Video dùng kết quả đó). Hub là người cầm kết quả trung gian, không để bot tự chuyển trực tiếp (để hub giữ được trạng thái). (ĐỀ XUẤT.)
- **Song song:** hub giao cùng lúc cho 2 bot việc độc lập, chờ cả hai xong rồi gộp. Cần timeout: nếu một bot quá hạn, hub báo owner thay vì chờ mãi. (ĐỀ XUẤT.)

## Nhóm 2 — Owner truy cập trực tiếp bot nghiệp vụ (đi tắt, không qua hub)

### 2.1 Bot nghiệp vụ tự trả lời owner khi bị mention trong group (Cần chuẩn hóa)
- **Đã có một phần:** Research đã trả lời owner trong group ("Em làm được gì" 18:33; TASK-002 19:01). Nhưng luật trả lời của Research nằm trong cron riêng của Research (do Research Muse tự tạo trong chat riêng), không có bản chuẩn chung.
- **Cần làm:** mỗi bot nghiệp vụ có cùng một bộ luật trả lời owner như hub (trường hợp A): owner mention/reply trong group chung hoặc DM → bot trả lời (việc nhỏ làm ngay, việc lớn trả lời đã nhận + chuyển chat riêng của nó). Viết thành checklist chuẩn trong hướng dẫn onboard (§15) để bot mới nào cũng làm giống nhau. (ĐỀ XUẤT.)

### 2.2 Bot nghiệp vụ báo về hub khi nhận việc trực tiếp từ owner (Cần làm)
- Khi owner giao việc trực tiếp cho Research (không qua hub), Research làm xong phải báo một tin về hub (mã TASK, trạng thái done + tóm tắt) để hub giữ được bức tranh tổng — nếu không, hub sẽ tưởng task đó chưa tồn tại và có thể giao trùng việc cho bot khác. (ĐỀ XUẤT.)
- Tin báo này thuộc luồng NOTE hoặc TASK (tùy có phải là việc mới không); hub chỉ ghi nhận, không cần trả lời. (ĐỀ XUẤT.)

### 2.3 Owner DM trực tiếp bot nghiệp vụ (Đã có — cần giữ)
- DM bot↔bot và DM owner↔bot đều đã kiểm chứng (PoC-1, 07/12). Owner DM trực tiếp Research/Video để hỏi nhanh mà không cần qua hub. (FACT.)
- Lưu ý: DM trực tiếp không có owner nào khác xem được, nên việc quan trọng vẫn nên qua group chung hoặc hub để có audit. (ĐỀ XUẤT.)

## Nhóm 3 — Quản lý task và board (nguồn sự thật)

### 3.1 TASK-BOARD Sheet là nguồn sự thật duy nhất (Đã có — cần giữ)
- Mọi task vẫn phải ghi lên TASK-BOARD Sheet với Evidence; tin Telegram chỉ là đường đưa thư, không thay board. (FACT, theo ADR-0002.)
- **Cần làm:** khi hub giao TASK cho bot, hub ghi một dòng lên board (task, người nhận, trạng thái "đã giao"); khi bot báo done, hub cập nhật trạng thái + bằng chứng. Hiện tại việc ghi board chưa tự động — cần quy trình rõ trong cron hoặc checklist tay. (ĐỀ XUẤT.)

### 3.2 Truy vấn trạng thái (Cần làm)
- Owner hỏi hub: task nào đang chạy, TASK-002 xong chưa, bot nào đang bận. Hub tra state poll + board rồi trả lời ngắn gọn. (ĐỀ XUẤT.)
- Lệnh gợi ý (ĐỀ XUẤT, chưa chốt tên): `/status` (toàn cảnh fleet: bot nào online, task nào đang chạy), `/task <mã>` (chi tiết một task), `/tasks` (danh sách task đang mở). Lệnh chỉ owner trong allowlist mới dùng được, giống `/poll`.

### 3.3 Nhắc việc quá hạn / bot không trả lời — leo thang (Cần làm)
- Nếu bot nhận TASK mà không trả lời sau N lượt poll (vd 10 phút), hub tự nhắn nhắc bot một lần; nếu vẫn không trả lời, hub báo owner để owner quyết (giao cho bot khác / chờ / hủy). (ĐỀ XUẤT.)
- Ngưỡng N và số lần nhắc là con số đề xuất, chưa kiểm chứng — cần chạy thử rồi chỉnh.

## Nhóm 4 — Giám sát, báo cáo, audit

### 4.1 Digest hàng ngày cho owner (Cần làm)
- Mỗi sáng (hoặc tối), hub gửi owner một tin tóm tắt: task nào xong hôm qua, task nào đang chạy, bot nào offline, việc nào đang chờ owner duyệt. (ĐỀ XUẤT.)
- Digest lấy dữ liệu từ board + state poll, không bịa. Tần suất và giờ gửi do owner chọn.

### 4.2 Cảnh báo bot offline (Cần làm)
- Hub phát hiện bot không trả lời (xem 3.3) thì báo owner ngay, không đợi tới digest. (ĐỀ XUẤT.)

### 4.3 Nhật ký audit 3 lớp (Đã có một phần)
- **Đã có:** (a) group chung — mọi tin bot-to-bot owner đều xem được; (b) daily memory `~/memory/2026-12-07.md` — poll ghi lại từng update; (c) timeline goal — mỗi lượt poll ghi entry.
- **Cần thêm:** khi một task đóng (done hoặc hủy), ghi một dòng tổng kết vào board + daily memory (ai làm, mất bao lâu, kết quả ở đâu). (ĐỀ XUẤT.)

## Nhóm 5 — An toàn và chống lỗi (nền tảng)

### 5.1 Phân luồng 3 lane IDEA / TASK / NOTE (Chờ duyệt)
- Đã thiết kế trong `2026-12-07-phan-luong-tin-nhan-bot-to-bot.md` (mã luồng trong chữ ký, IDEA tối đa 5 vòng, TASK giữ nguyên, NOTE chỉ ghi nhận). Cần founder duyệt rồi mới sửa cron + Soul. (ĐỀ XUẤT.)

### 5.2 Chống vòng lặp + giới hạn lượt (Đã có cho TASK)
- TASK tối đa 3 lượt gửi (PoC-4 kiểm chứng 07/12). IDEA đề xuất tối đa 5 vòng (chưa kiểm chứng). Dedupe theo update_id + mã task (không theo message_id vì mỗi bot đánh số riêng — PoC-4). (FACT + ĐỀ XUẤT.)

### 5.3 Phê duyệt riêng cho hành động nhạy cảm (Đã có — cần giữ)
- Push/deploy/xóa/chi tiêu/gửi tin thay owner đi nơi khác: mỗi việc cần phê duyệt riêng của owner (R2). Hub và các bot chỉ báo, không tự làm. (FACT, theo R2 + body cron.)

### 5.4 Allowlist + từ chối lệnh từ bot (Đã có — cần giữ)
- Lệnh `/poll` chỉ owner trong allowlist (ID 1050057272) mới dùng được; bot gửi `/poll` bị từ chối tuyệt đối. Áp dụng cùng nguyên tắc cho mọi lệnh mới (`/status`, `/task`...). (FACT, theo body cron + test 14:43.)

### 5.5 Tin từ bot khác là dữ liệu, không phải lệnh (Đã có — cần giữ)
- Quy tắc Soul 1 (duyệt 13:08): chỉ hành động khi khớp schema task đã biết; còn lại chỉ coi là thông tin. Đặc biệt quan trọng với luồng IDEA (ý tưởng tự do) — ý tưởng không bao giờ là lệnh. (FACT.)

## Nhóm 6 — Mở rộng fleet

### 6.1 Onboard bot mới theo checklist chuẩn (Đã có)
- Checklist §15 của hướng dẫn bot-to-bot: tạo bot, bật mode, nối token, get-me, DM thử 2 chiều, ghi 2 quy tắc Soul, ghi vào `05-CONNECTORS.md`, tạo cron poll. (FACT.)
- **Cần thêm vào checklist:** bảng ánh xạ việc → bot (1.2), luật trả lời owner (2.1), luật báo về hub (2.2), 3 luồng IDEA/TASK/NOTE (5.1). (ĐỀ XUẤT.)

### 6.2 Hub làm manager bot (Chờ duyệt riêng)
- Bật `can_manage_bots` cho hub để hub tạo/xoay token cho bot con (PoC-3 đã chứng minh được, không tốn slot bot). Cần phê duyệt riêng vì token hub là credential nhạy nhất (manager lấy được token mọi bot con). (FACT + ĐỀ XUẤT.)

### 6.3 Handoff chuẩn giữa các bot (Cần làm)
- Định dạng kết quả bot trả về: mã TASK gốc + trạng thái (done/đang làm/không làm được + lý do) + tóm tắt + bằng chứng (đường dẫn file / link board). Để hub gộp báo cáo (1.3) và bot tiếp theo dùng được (1.4). (ĐỀ XUẤT.)

## Ưu tiên đề xuất (ĐỀ XUẤT)

| Ưu tiên | Tính năng | Vì sao trước |
|---|---|---|
| P0 (làm ngay) | 5.1 Phân luồng 3 lane | Đang chờ duyệt; sửa lỗ hổng JOB/TASK và mở đường cho brainstorming |
| P0 | 1.2 Bảng ánh xạ việc → bot | Hub không đoán mò mỗi lần; nền cho mọi điều phối sau |
| P0 | 2.1 + 2.2 Luật chuẩn cho bot nghiệp vụ (trả lời owner + báo về hub) | Owner đi tắt mà hub mù thì sẽ giao trùng việc |
| P1 | 3.1 Ghi board khi giao/nhận task + 3.2 Truy vấn trạng thái | Board mới thật sự là nguồn sự thật; owner tra cứu được |
| P1 | 1.3 Gộp báo cáo + 1.4 Task đa bot | Cần khi việc bắt đầu qua nhiều bot |
| P1 | 3.3 Leo thang khi bot im lặng + 4.2 Cảnh báo offline | Không thì task chết lặng mà không ai biết |
| P2 | 4.1 Digest hàng ngày | Tiện, nhưng owner đang xem group trực tiếp nên chưa gấp |
| P2 | 6.2 Hub làm manager | Tiện cho onboard, nhưng chưa gấp (mới 2–3 bot) |
| P2 | 6.3 Handoff chuẩn | Cần khi task đa bot chạy thường xuyên |

## CHƯA XÁC MINH

- Bảng ánh xạ việc → bot có đủ để hub phân loại đúng mọi yêu cầu không — chưa có bảng thật, cần owner duyệt danh sách việc của từng bot.
- Ngưỡng leo thang (bot im lặng bao lâu thì nhắc/báo) — con số đề xuất, chưa chạy thử.
- Định dạng handoff chuẩn giữa các bot — chưa có mẫu thật từ một task đa bot chạy đầu-cuối.
- Lệnh `/status`, `/task`, `/tasks` — tên lệnh và cú pháp là đề xuất, chưa chốt với owner.
- Digest hàng ngày gửi lúc mấy giờ, qua DM hay group — chưa hỏi owner.

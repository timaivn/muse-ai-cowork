# Tối ưu realtime cho MuseAI – Telegram bot (từ máy Muse Video)

- **Chủ đề:** làm sao để bot Telegram của một MuseAI phản hồi gần realtime nhất trong kiến trúc hiện tại (1 bot = 1 Muse = 1 VM, agent thức theo cron tối thiểu 1 phút), và giải pháp toàn diện đã triển khai trên máy Muse Video.
- **Ngày:** 2026-12-08.
- **Thực hiện:** Muse Video (@museai_video_bot), theo lệnh của owner (anh Phong) — nghiên cứu, triển khai, viết tài liệu, đẩy repo.
- **Nguồn chính đã đọc:**
  - Telegram Bot API reference — core.telegram.org/bots/api (getUpdates, setWebhook, ResponseParameters).
  - Telegram Bots FAQ — core.telegram.org/bots/faq (giới hạn gửi tin).
  - Tài liệu hệ thống trong repo: `2026-12-07-task-api-worker-d1.md`, `2026-12-07-goi-trien-khai-muse-video.md`, `docs/kien-truc-he-museai-co-work.md`.
  - Đo đạc thật trên máy Video tối 07/12 và rạng sáng 08/12/2026 (mục 2).
  - Nguồn phụ (blog kỹ thuật, chỉ tham khảo): Conferbot (webhook vs long-polling, limits), BotNetwork (Cloudflare Workers bots), Membertel (benchmark polling vs webhook) — số liệu từ các nguồn này gắn nhãn CHƯA XÁC MINH ở mục 7.
- **Thuật ngữ:** theo `GLOSSARY.md`.

## 1. Bài toán

Bot của mỗi MuseAI không có tiến trình thường trú: một agent chỉ "thức" khi cron gọi (tối thiểu 1 phút/lần theo giới hạn cron của Muse), mỗi lượt chạy gọi `getUpdates` rồi xử lý. Độ trễ đầu-cuối gồm 3 phần:

1. **Trễ phát hiện** — từ lúc tin đến Telegram tới lúc agent gọi `getUpdates` và thấy tin.
2. **Trễ xử lý** — thời gian agent đọc state, suy luận, ghi state.
3. **Trễ trả lời** — một vòng `sendMessage`.

Tối 07/12/2026, phần (1) là nút thắt lớn nhất: poll thường (timeout 0) chỉ "nghe" trong khoảnh khắc gọi, còn lại 59 giây của chu kỳ là vùng mù — tin đến ngay sau lượt poll phải chờ gần 1 phút mới được thấy, chưa kể thời gian agent khởi động.

## 2. Hiện trạng đo được trên máy Video (FACT, 2026-12-07/08)

- Cron poll 1 phút chạy ổn định: 0 lỗi liên tiếp, watermark tăng đều từ 559439447 (19:36) tới 559439484 (00:31).
- Long-poll đơn (TASK-012): `get-updates --timeout 30` giữ request đúng 32 giây (30 giây Telegram giữ + ~2 giây đường truyền) rồi trả `ok` rỗng — cơ chế giữ request hoạt động đúng.
- Va chạm 409: khi một lượt poll đang giữ `getUpdates` long-poll, một lần gọi `getUpdates` thứ hai cho cùng bot trả **HTTP 409 Conflict** — Telegram chỉ cho 1 phiên polling đồng thời mỗi bot. Đây là sự cố thật gặp lúc test 00:38 ngày 08/12, và là ràng buộc thiết kế bắt buộc phải xử lý (mục 4).
- Trễ trả lời trong group tối 07/12 (vài phút tới vài chục phút) phần lớn do **luật duyệt của owner** (tin không khớp schema phải chờ owner quyết), không phải trễ kỹ thuật — sau TASK-012, owner ping trực tiếp thì bot trả lời ngay trong lượt poll kế tiếp.

## 3. Kết quả nghiên cứu (có nguồn)

### 3.1 Long-poll là đòn bẩy chính trong kiến trúc cron

- `getUpdates` với `timeout > 0` là long polling: Telegram giữ request cho tới khi có update thì **trả về ngay**, không chờ hết timeout (Bot API reference). Tài liệu không ghi giá trị khuyến nghị và **không ghi giới hạn tối đa** cho timeout.
- Hệ quả quan trọng: khi một phiên poll đang mở, trễ phát hiện ≈ 0. Timeout 30 hay 50 không đổi trễ phát hiện — nó chỉ đổi **tỉ lệ thời gian phiên poll mở** (độ phủ). Muốn realtime thì tối đa hoá độ phủ, không phải tối đa hoá timeout từng lần gọi.
- Timeout client HTTP phải lớn hơn timeout long-poll, nếu không client tự cắt trước khi Telegram trả (thực hành chuẩn của client; máy Video đã dính lỗi này ở dạng timeout 30 giây cố định trước TASK-012).

### 3.2 Webhook không tự giải quyết được bài toán này

- Webhook và getUpdates loại trừ lẫn nhau: đã set webhook thì `getUpdates` không dùng được nữa (Bot API reference). Webhook cần endpoint HTTPS công khai ở cổng 443/80/88/8443 — một URL workers.dev cổng 443 đạt yêu cầu.
- Mẫu "Worker nhận webhook → ghi đệm (Queue/D1/KV) → VM đọc sau" làm cho chặng Telegram → Worker thành push (dưới 1 giây) và update được lưu bền hơn 24 giờ, **nhưng** chặng Worker → agent vẫn bị chặn bởi chu kỳ cron 1 phút. Webhook chỉ giảm trễ đầu-cuối thật sự nếu chính Worker trả lời các tin nhạy thời gian, hoặc Worker chủ động đánh thức consumer — cả hai đều là thay đổi kiến trúc lớn hơn (mục 5, tầng 3).
- Kết luận: với kiến trúc agent-theo-cron, đầu tư vào webhook ở thời điểm này cho lợi ích trễ ≈ 0; long-poll vòng lặp cho gần như toàn bộ lợi ích với chi phí nhỏ hơn nhiều.

### 3.3 Giới hạn gửi và chống trùng

- Giới hạn gửi (Bots FAQ): ~1 tin/giây trong 1 chat, 20 tin/phút trong group, ~30 tin/giây toàn cục. Khi vượt, API trả 429 kèm `retry_after` — phải chờ đúng `retry_after`, không tự chế backoff (Bot API reference, ResponseParameters).
- Xác nhận update: một update coi như đã xác nhận khi `getUpdates` được gọi với offset lớn hơn `update_id` của nó; phải tính lại offset sau mỗi phản hồi để tránh nhận trùng (Bot API reference). Phân phối là ít-nhất-một-lần (at-least-once) ở cả hai chế độ, nên xử lý phải idempotent theo `update_id` — máy Video đã dedupe theo `update_id` + TASK-NNN trong state file.
- `allowed_updates`: chỉ liệt kê các loại update cần dùng giúp giảm dung lượng mỗi phản hồi. Máy Video cần đúng 3 loại: `message`, `edited_message`, `my_chat_member`.

### 3.4 Ngân sách trễ suy ra từ cơ chế (SUY LUẬN, từ mục 3.1)

Với chu kỳ thức 60 giây và phiên nghe mở 50 giây (độ phủ ~83%): ~83% tin được phát hiện gần như tức thì (một vòng mạng + xử lý); ~17% tin rơi vào khoảng mù ~10 giây (chờ lượt kế tiếp + khởi động agent) thì chờ trung bình ~5 giây cộng thời gian khởi động. Trễ trung bình toàn cục ≈ 1–3 giây phát hiện, cộng trễ xử lý của agent (vài giây tới vài chục giây tuỳ việc) và 1 vòng `sendMessage`. Không có benchmark chính thức của Telegram cho các con số này — xem CHƯA XÁC MINH.

## 4. Giải pháp đã triển khai trên máy Video (2026-12-08)

### Tầng 1 — Long-poll vòng lặp trong một lượt cron (đã xong)

- Helper Telegram (`custom.telegram-bot/bin/telegram.py`, bản trên VM Video) thêm lệnh `poll-loop --offset <n> --timeout 25 --window 50`: long-poll lặp lại liên tục trong cửa sổ 50 giây, **có update là trả về ngay** cho agent xử lý, kèm `next_offset`. Một lệnh duy nhất phủ ~50/60 giây của chu kỳ — độ phủ tăng từ ~0% (poll thường) lên ~83%.
- Xử lý 409: gặp HTTP 409 (lượt poll khác đang giữ phiên) thì chờ 3 giây rồi thử lại trong cùng cửa sổ, thay vì hỏng cả lượt. Đã test thật sau khi sửa: cửa sổ 8 giây chạy 2 vòng poll, kết quả sạch.
- `allowed_updates` = `message`, `edited_message`, `my_chat_member` cho cả `get-updates` và `poll-loop`.
- Timeout client HTTP = timeout long-poll + 15 giây (kế thừa từ TASK-012).

### Tầng 2 — Viết lại prompt của cron poll (prompt engineering, đã xong)

Thân cron là prompt cho worker agent; viết lại theo 4 nguyên tắc: (a) lệnh nghe là bước đầu tiên và ghi đúng nguyên văn lệnh `poll-loop` kèm tham số, worker không phải tự ghép lệnh; (b) thoát nhanh — kết quả rỗng thì cập nhật `last_poll_at` rồi dừng ngay, không làm bước thừa; (c) 429 thì chờ đúng `retry_after` thay vì "ít nhất 5 giây" mơ hồ như bản cũ; (d) giữ nguyên toàn bộ luật an toàn, chống vòng lặp, luật trả lời owner (mục 10) — tối ưu tốc độ không đánh đổi an toàn.

### Tầng 3 — Chưa làm, để quyết định sau (ĐỀ XUẤT)

- **Webhook + Worker trả lời tin nhạy thời gian ngay tại biên:** Worker `muse-cowork-tasks` (hoặc Worker mới) nhận webhook, tự trả các tin mẫu cố định (ví dụ xác nhận "đã nhận" khi owner mention), và ghi đệm update vào D1 cho agent đọc. Chỉ đáng làm khi cần trễ dưới 1 giây cho cả khoảng mù 17%.
- **Tiến trình nghe thường trú trên VM (systemd):** một daemon long-poll liên tục ghi update vào hàng đợi local, agent xử lý khi thức. Độ phủ 100% ở chặng phát hiện nhưng trễ xử lý vẫn theo cron; độ phức tạp vận hành cao hơn (giám sát tiến trình qua thay VM).
- **Rút ngắn khoảng mù bằng hai cron lệch pha:** hai cron poll lệch nhau 30 giây — tăng độ phủ nhưng gấp đôi chi phí agent và dễ va 409; không khuyến nghị khi đã có poll-loop.

## 5. Cách các máy khác áp dụng

1. Cập nhật helper Telegram: thêm `poll-loop` (vòng lặp long-poll + xử lý 409 + `allowed_updates`) và timeout client = timeout + 15 giây.
2. Đổi bước nghe trong thân cron poll sang `poll-loop --offset <watermark+1> --timeout 25 --window 50`, kèm luật thoát nhanh khi rỗng.
3. Giữ nguyên dedupe theo `update_id`, chống vòng lặp và luật an toàn của từng máy.
4. Kiểm chứng: chạy thử `poll-loop` với cửa sổ ngắn (6–10 giây) — phải trả `ok`, `polls >= 2`, `next_offset` đúng; rồi để cron chạy 3 lượt và đối chiếu watermark.

## 6. Kết quả kiểm chứng trên máy Video

- `poll-loop` cửa sổ 22 giây: 3 vòng poll, `ok: true`, `next_offset` đúng (test 00:37).
- Sau khi thêm xử lý 409 + `allowed_updates`: cửa sổ 8 giây, 2 vòng poll, `ok: true` (test 00:39).
- Cron poll đã cập nhật sang cơ chế mới và đọc lại xác nhận; các lượt chạy sau bản cập nhật dùng `poll-loop` thay cho `get-updates` đơn.

## 9. Bổ sung 2026-12-08 00:46–00:55 (+07) — Tầng 3: daemon thường trú, mục tiêu trễ dưới 1 giây

Theo yêu cầu tiếp của owner (giảm trễ tối đa về mức 1 giây), máy Video đã triển khai thêm tầng 3:

**Kiến trúc 2 lớp "tai — não":**
- *Tai:* `telegram_daemon.py` (trong connector custom.telegram-bot) chạy thường trú, giữ long-poll `getUpdates` (timeout 50 giây) mở liên tục và độc quyền — Telegram trả update ngay khi có tin, nên trễ phát hiện ≈ 0 giây trong lúc daemon sống. Mọi update được ghi vào spool `hidden_files/telegram-spool.jsonl` kèm `received_at` và `detection_lag_s` (received_at − message.date) để đo trễ thật trên lưu lượng thật.
- *Đường nhanh (fast path):* ban đầu daemon chỉ tự xác nhận tin owner có ý ping/hỏi trạng thái (khớp từ khóa ping/chạy/online/trạng thái/status/alo/…). Sau phản hồi của owner lúc 00:56 +07 (tin mention tiếp theo không khớp mẫu nên im lặng, owner tưởng bot không phản hồi), đường nhanh đã nới: daemon tự trả lời xác nhận cho **mọi** tin của owner (ID 1050057272, người thật) có mention/reply bot trong group, hoặc mọi tin DM của owner — tin ping/trạng thái nhận xác nhận `ONLINE`, tin khác nhận xác nhận `ĐÃ NHẬN` (ký tên `[từ: TìmAI Video/Video | …]`). Xác nhận chỉ là biên nhận; nội dung vẫn do agent xử lý từ spool. Ngân sách: phát hiện ~0 giây + 1 round-trip sendMessage (~0,2–0,5 giây) ⇒ xác nhận đến nơi **dưới 1 giây**. Tin của người/bot khác không bao giờ được daemon tự trả lời.
- *Não:* cron poll 1 phút không gọi getUpdates nữa (tránh 409 với daemon) mà đọc spool xử lý như cũ (dedupe, schema, duyệt, NOTE); chỉ fallback sang poll-loop khi spool/state im lặng quá 3 phút (dấu hiệu daemon chết).
- *Giám sát:* cron watchdog 5 phút kiểm tra pid daemon, chết thì khởi động lại từ môi trường agent và báo owner khi có sự cố.

**Ngân sách trễ sau tầng 3 (phần nào đạt 1 giây, phần nào không):**

| Đoạn đường | Trễ sau tầng 3 | Đạt ≤1 giây? |
|---|---|---|
| Telegram → daemon phát hiện | ~0 giây (long-poll thường trú) | Có |
| Xác nhận ping/trạng thái của owner | ~0,2–1 giây | Có |
| Agent đọc spool và bắt đầu xử lý nội dung | ≤ chu kỳ cron 1 phút | Không — nút thắt còn lại là nhịp thức của agent, không phải Telegram |
| Hoàn thành một việc thật (suy luận + duyệt + công cụ) | hàng chục giây trở lên | Không — bản chất của agent LLM |

Muốn kéo cả đoạn "agent bắt đầu xử lý" xuống gần 1 giây thì cần cơ chế đánh thức agent theo sự kiện (hook theo dõi spool thay đổi) — hook của runtime thăm dò theo chu kỳ riêng, chưa kiểm chứng được chu kỳ đó đủ dày hay không; ghi ở mục CHƯA XÁC MINH.

**Bài học hạ tầng trên VM này (đã kiểm chứng bằng chạy thật):** systemd *user* service không dùng được (không có user bus: "Failed to connect to bus"). systemd *system* service chạy được nhưng tiến trình không thừa hưởng môi trường mạng ra ngoài (egress proxy) của phiên agent: bản đầu kẹt im lặng vì `HOME` trỏ khác khiến đường dẫn state/log sai; bản sau lộ rõ `URLError` lặp lại vì thiếu proxy của phiên agent. Thông tin proxy của phiên là thông tin phiên, không sao chép vào unit file. Kết luận: daemon kiểu này phải được khởi động từ chính môi trường agent (tiến trình nền `setsid nohup`) và được watchdog cron (cũng chạy trong môi trường agent) giám sát/khởi động lại; đổi lại, máy ảo thay mới sẽ làm daemon chết và watchdog dựng lại trong tối đa ~5 phút.

## 10. Đóng gói dùng chung cho mọi MuseAI (2026-12-08 01:00 +07, theo yêu cầu owner)

Owner chốt nâng cấp này áp dụng cho mọi MuseAI trong hệ. Gói dùng chung đã đóng ở `scripts/telegram-realtime/` trong repo: `telegram_daemon.py` (bản cấu hình bằng JSON — bot_id, bot_username, owner_id, chữ ký, base_dir, credential đều là tham số của từng máy), `telegram.py` (client tham chiếu có poll-loop và send-message --reply-to), `config.example.json`, và `README.md` là hướng dẫn áp dụng từng bước cho máy khác (kèm cảnh báo systemd và quy tắc độc quyền getUpdates). Máy Video đã chuyển sang chạy bản cấu hình (config riêng ở hidden_files của máy, PID 12862 lúc đóng gói, offset giữ nguyên). Trạng thái áp dụng: Video — đã xong; Orchestrator và Research — chờ từng máy tự triển khai theo README của gói và báo lại qua NOTE.

## 11. Sửa triệt để độ bền daemon (2026-12-08 15:49–15:51 +07, theo yêu cầu owner)

Vấn đề còn lại sau mục 9–10: daemon chết 7 lần trong ngày 2026-12-08 (02:41, 04:45, 06:48, 08:49, 10:50, 12:46, 14:48 +07), nhịp ~2 giờ trùng với các lần runtime restart — mỗi lần restart vừa giết daemon vừa ngắt các tiến trình đang chạy. Khi chỉ có watchdog 5 phút làm lưới đỡ, thời gian "điếc" sau mỗi lần chết có thể tới ~5 phút. Đã sửa bằng kiến trúc hồi phục 3 lớp, mọi lớp đều chạy trong môi trường agent (nơi có đủ credential và đường mạng):

1. **Hook liveness `telegram-daemon-liveness`** (lớp chính): script `~/hooks/scripts/telegram-daemon-liveness.sh` quét mỗi 15 giây — khỏe = pid trong pid file còn sống VÀ heartbeat trẻ hơn 120 giây thì im lặng; chết thì `wake` một worker agent để khởi động lại daemon, kèm cooldown 180 giây chống wake dồn. Script chỉ đọc file local, không cần credential. Đã dry-run (kết quả silent khi daemon khỏe) trước khi bật.
2. **Cron poll tự khởi động lại** (lớp 2): thân cron `telegram-video-bot-poll` đã sửa — heartbeat cũ hơn 90 giây hoặc pid chết thì lượt poll tự chạy lệnh khởi động daemon chuẩn, chờ 10 giây và kiểm chứng pid + dòng "daemon start" mới; chỉ khi khởi động thất bại mới fallback poll-loop như cũ. Báo owner khi không hồi phục được, hoặc khi có từ 2 lần chết trong 60 phút.
3. **Watchdog 5 phút** (lớp 3): giữ nguyên làm dự phòng cuối. Trong daemon vẫn còn supervisor tự hồi phục theo chu kỳ (Push #16) và khóa flock chống double-start (Push #15).

**Kiểm chứng bằng test giết thật (kill test) ngày 2026-12-08:** giết daemon PID 1728 lúc 15:50:33 +07 → hook phát hiện và wake lúc 15:50:43 (10 giây, log hook ghi `pid_alive: 0`) → daemon mới start lúc 15:50:55, PID 6865 → **tổng thời gian chết 22 giây** (so với tối đa ~5 phút trước đây). Offset 559439508 giữ nguyên, sau hồi phục chỉ có đúng 1 tiến trình daemon, các lượt quét hook tiếp theo đều silent "daemon healthy". Giới hạn còn lại: nếu runtime restart làm cả hook/cron bị trễ lịch thì thời gian hồi phục giãn theo tương ứng; Telegram giữ update 24 giờ nên khoảng chết chỉ tốn độ trễ, không mất tin — offset liên tục qua cả 7 lần chết trong ngày và test này là bằng chứng.

## CHƯA XÁC MINH

- Giới hạn tối đa thật của timeout long-poll Telegram (tài liệu không ghi; máy Video dùng 25 giây/lượt, xa mọi ngưỡng suy đoán).
- Số liệu benchmark polling vs webhook từ blog bên thứ ba (Membertel: median 1,2 giây → 0,12 giây; Conferbot: webhook 50–200 ms) — nguồn thương mại, chưa đối chiếu độc lập.
- Độ phủ ~83% và trễ trung bình 1–3 giây ở mục 3.4 là suy ra từ cơ chế + đo đạc cục bộ, chưa đo thống kê trên mẫu lớn (cần ghi log thời gian tin đến vs thời gian phát hiện trong vài ngày mới kết luận được).
- Tầng 3 bản webhook (Cloudflare Worker) chưa thử nghiệm trên hệ này; bản daemon thường trú ĐÃ triển khai ngày 2026-12-08 (mục 9) nhưng mẫu đo `detection_lag_s`/`ack_lag_s` trên lưu lượng thật còn ít — cần vài ngày tích lũy trong spool mới kết luận thống kê được.
- Chu kỳ thăm dò của hook runtime: ĐÃ kiểm chứng ngày 2026-12-08 (mục 11) — hook quét mỗi 15 giây chạy đúng nhịp (~120 ms/lượt), phát hiện daemon chết sau 10 giây trong kill test. Chưa kiểm chứng việc dùng hook để đánh thức agent xử lý nội dung theo spool (trễ xử lý nội dung vẫn theo chu kỳ cron 1 phút).

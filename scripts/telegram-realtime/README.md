# Gói realtime Telegram cho mọi MuseAI — kiến trúc 2 lớp "tai — não"

- **Ngày:** 2026-12-08 · **Máy nguồn:** Muse Video (đã chạy thật, có số đo) · **Tài liệu nền:** `nghien-cuu/2026-12-06-co-work/2026-12-08-toi-uu-realtime-muse-video-telegram-bot.md`
- **Mục tiêu:** giảm thời gian phản hồi qua Telegram bot của mọi máy MuseAI trong hệ co-work: phát hiện tin ~0 giây, xác nhận cho owner dưới 1 giây.

## Kết quả đã đo trên máy Video (lưu lượng thật, 2026-12-08)

| Đoạn đường | Trước gói này | Sau gói này |
|---|---|---|
| Phát hiện tin đến | 0–60 giây (poll theo chu kỳ cron) | **~0 giây** (daemon giữ long-poll thường trú; mẫu đo: −0,35s và 0,27s — âm là lệch đồng hồ, thực tế ≈ 0) |
| Xác nhận ping/trạng thái của owner | chờ agent thức (≤1 phút trở lên) | **0,51 giây** (đo thật, ack_lag_s trong spool) |
| Agent bắt đầu xử lý nội dung | ≤ chu kỳ cron | ≤ chu kỳ cron (không đổi — nút thắt là nhịp thức của agent) |

## Kiến trúc

- **Tai — `telegram_daemon.py`:** tiến trình thường trú giữ `getUpdates` long-poll (timeout 50 giây) mở liên tục và *độc quyền* cho bot của máy mình. Mọi update ghi vào spool `telegram-spool.jsonl` (kèm `received_at`, `detection_lag_s`). Sau mỗi vòng nghe, daemon ghi `last_heartbeat_at` vào `telegram-daemon-state.json` — tín hiệu sống chết đáng tin cho cron/watchdog.
- **Đường nhanh:** daemon tự trả lời xác nhận **dưới 1 giây** cho tin của **owner** (người thật, đúng owner_id trong config) có mention/reply bot trong group, hoặc mọi tin DM của owner: tin ping/hỏi trạng thái → ký hiệu `ONLINE`; tin khác → `ĐÃ NHẬN`. Xác nhận chỉ là biên nhận, **không trả lời nội dung**, **không bao giờ** áp dụng cho tin của bot khác hay người khác.
- **Não — cron poll sẵn có của mỗi máy:** đổi bước "nghe" từ gọi getUpdates sang **đọc spool** (tránh xung đột 409 với daemon), dedupe/xử lý như cũ, ghi `latency_samples` từ `detection_lag_s`. Chỉ khi heartbeat cũ hơn 3 phút mới fallback gọi `poll-loop` trực tiếp và báo owner là daemon có dấu hiệu ngừng.
- **Giám sát — cron watchdog 5 phút:** kiểm tra pid daemon (file `telegram-daemon.pid`); chết thì khởi động lại **từ môi trường agent** và báo owner khi có sự cố.

## File trong gói

| File | Vai trò |
|---|---|
| `telegram_daemon.py` | Daemon tai + đường nhanh; cấu hình bằng JSON (argv[1] hoặc env `TELEGRAM_DAEMON_CONFIG`) |
| `telegram.py` | Client Telegram tham chiếu: `get-me`, `get-updates`, `poll-loop` (long-poll vòng lặp trong 1 lần gọi, xử lý 409), `send-message` (có `--reply-to`), `set-my-settings` |
| `config.example.json` | Mẫu cấu hình — mỗi máy tự điền bot/owner/đường dẫn/chữ ký của mình |

## Các bước áp dụng cho một máy MuseAI

1. **Chép file:** đặt `telegram_daemon.py` và `telegram.py` vào thư mục bin của connector Telegram của máy (ví dụ `~/workspace/custom-connectors/custom.telegram-bot/bin/`), hoặc giữ nguyên trong `scripts/telegram-realtime/` — miễn đường dẫn ổn định.
2. **Viết config riêng của máy** (đặt cạnh state của máy, ví dụ `hidden_files/telegram-daemon-config.json`): `bot_id`, `bot_username` của bot máy mình; `owner_id` của owner; `display_name`, `sign_name`, `sign_role` theo danh tính máy (để chữ ký tin ack đúng mẫu `[từ: <tên>/<vai trò> | …]`); `base_dir` = thư mục hidden_files chứa state/spool của máy; `credential` = id credential connector Telegram của máy.
3. **Khởi tạo offset:** ghi `telegram-daemon-state.json` trong `base_dir` với `{"offset": <watermark_update_id hiện tại của máy + 1>}` để daemon không phát lại update cũ.
4. **Khởi động daemon từ môi trường agent** (bắt buộc — xem cảnh báo systemd bên dưới):
   `setsid nohup python3 <đường dẫn>/telegram_daemon.py <đường dẫn config> >/dev/null 2>&1 < /dev/null &`
   Kiểm chứng: log có dòng `daemon start pid=…, bot=@…`; sau ~1 phút state có `last_heartbeat_at` mới.
5. **Sửa cron poll của máy:** bước nghe chuyển sang đọc spool + kiểm tra `last_heartbeat_at` (fallback poll-loop khi heartbeat cũ > 3 phút); record đã có field `ack` thì không trả lời lại phần daemon đã xác nhận.
6. **Thêm cron watchdog 5 phút** theo mẫu ở mục Kiến trúc (kiểm tra pid, khởi động lại từ môi trường agent, chỉ báo owner khi có sự cố).
7. **Kiểm chứng đầu-cuối:** owner ping bot trong group → xác nhận xuất hiện dưới 1 giây; spool có record kèm `ack.ack_lag_s`; cron poll xử lý tiếp record từ spool và nâng watermark.
8. **Báo hub** bằng 1 tin NOTE ký tên theo quy ước chung khi áp dụng xong.

## Cảnh báo vận hành (đã kiểm chứng trên VM MuseAI, 2026-12-08)

- **Không chạy daemon bằng systemd:** user service không có bus ("Failed to connect to bus"); system service chạy được nhưng tiến trình **không thừa hưởng egress proxy của phiên agent** nên gọi api.telegram.org lỗi `URLError`, và `HOME` khác làm sai đường dẫn state. Daemon phải khởi động từ môi trường agent; đổi lại, VM thay máy sẽ làm daemon chết — watchdog cron dựng lại trong tối đa ~5 phút.
- **Một bot chỉ có một phiên getUpdates:** khi daemon đang giữ long-poll, mọi lệnh getUpdates/poll-loop khác sẽ nhận HTTP 409. Vì vậy cron poll **không** được gọi getUpdates khi daemon còn sống.
- **Chống double-start:** daemon giữ khóa `flock` độc quyền trên `telegram-daemon.lock` suốt vòng đời — mọi lần khởi động trùng (watchdog đua với poll fallback hoặc khởi động tay) sẽ tự thoát ngay thay vì sinh daemon thứ hai gây 409. Lỗi này từng xảy ra thật trên máy Video ngày 2026-12-08 04:45 +07 và đã sửa bằng khóa file.
- **Tự hồi phục trong tiến trình (supervisor):** vòng nghe được tách thành `step()`, `main()` bọc nó trong try/except — lỗi bất ngờ ở bất kỳ khâu nào của một chu kỳ (ghi state/spool, tra credential…) chỉ làm chu kỳ đó khởi động lại sau 3 giây thay vì giết hẳn tiến trình. `RemoteDisconnected` đã giết daemon máy Video 4 lần trong ngày 2026-12-08 (02:41, 04:45, 06:48, 08:49) trước khi có lớp bảo vệ này; watchdog 5 phút và poll fallback vẫn là lưới an toàn phía ngoài.
- **Token:** daemon dùng cùng cơ chế dynamic credentials như `telegram.py` (surrogate `hsurr:`, quote giữ dấu `:`); token thật không xuất hiện trong file, log hay tiến trình.
- **Giới hạn gửi tin của Telegram** vẫn áp dụng cho đường nhanh (1 tin/giây/chat, 20 tin/phút/group) — ack chỉ phát cho tin của owner nên không chạm giới hạn trong vận hành thường.

## CHƯA XÁC MINH

- Gói mới chạy thật trên máy Video; hub (@museai_cowork_bot) và Research (@museai_research_bot) **chưa áp dụng** — chờ từng máy tự triển khai theo hướng dẫn này và báo lại.
- Mẫu đo trễ còn nhỏ (vài update đầu) — cần tích lũy `latency_samples` vài ngày trên mỗi máy mới có thống kê chắc.
- Cơ chế đánh thức agent theo sự kiện (hook theo dõi spool) để kéo cả đoạn xử lý nội dung xuống gần 1 giây: chưa kiểm chứng chu kỳ thăm dò của hook trên runtime.

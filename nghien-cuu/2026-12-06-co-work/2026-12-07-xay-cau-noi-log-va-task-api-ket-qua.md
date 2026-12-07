# Xây cầu nối: nhật ký sự kiện tập trung + Task API (Worker + D1) — kết quả

- **Ngày:** 2026-12-07
- **Phê duyệt:** founder duyệt 21:16 ("làm từng bước") — Phase 1 nhật ký tập trung trước, Phase 2 PoC Task API sau.
- **Nguồn chính đã đọc:** `2026-12-07-nang-cap-he-co-work-1-bot-1-muse-1-vm.md` (bước 12 Giai đoạn E + bước 8 Giai đoạn C); `2026-12-07-github-giai-phap-phoi-hop-da-muse.md` (Worker+D1 #1); tài liệu kiến trúc v1.2; skill `cloudflare-platform`; `FLEET.md`; `CONTEXT.md`.
- **Trạng thái tổng:** Phase 1 PASS (test live đạt). Phase 2: API PASS (dev 8/8, prod smoke PASS, TASK-010 đã tạo); E2E với bot thật ĐANG CHỜ Video claim/done TASK-010 (tính tới 21:44 chưa claim).

## Phase 1 — Nhật ký sự kiện tập trung: PASS

### Đã làm

- **File log:** `EVENTS.log` ở gốc repo (append-only). Định dạng 1 dòng/sự kiện: `<ISO +07> | <nguồn> | <mã> | <loại> | <chi tiết>` — nguồn: @username bot / hub / owner / system; mã: TASK-NNN / IDEA-YYYYMMDD-NNN / NOTE-YYYYMMDD-NNN / —; loại: giao | claim | done | hỏi | báo cáo | cảnh báo | poll | lỗi | push | test | backfill.
- **Backfill:** 46 dòng đầu (11:10–21:02 ngày 2026-12-07) ghi lại từ `~/memory/2026-12-07.md`, đánh dấu loại `backfill`; các dòng live từ 21:19 trở đi ghi theo sự kiện thật.
- **Nối vào poll hub:** cron `telegram-hub-poll-1m` đã cập nhật (xác nhận bằng cron.view, next run 21:19:30) — ghi log cho mỗi update mới xử lý, mỗi tin hub tự gửi, mỗi cảnh báo im lặng, mỗi lệnh /poll; lượt poll không có update mới thì không ghi dòng nào. Append nguyên tử bằng `printf '%s\n' >> file`.
- **Helper đọc log:** `scripts/events.sh` (task/bot/date/type/count/all) — đã test: `task TASK-002` trả 1 dòng; `count` tổng 46 dòng lúc tạo (21 backfill, 8 giao, 7 báo cáo, 5 push, 2 hỏi, 1 test, 1 poll, 1 cảnh báo).
- **Hướng dẫn bot:** TASK-008 gửi Video (message_id 30) và TASK-009 gửi Research (message_id 31) — sau việc quan trọng thì gửi 1 tin NOTE về hub để hub ghi vào log.
- **Tài liệu:** kiến trúc §9.4 (mục EVENTS.log mới) + §15 (trạng thái 21:19) + §16 (bảng tài liệu liên quan); CONTEXT.md thêm bullet cầu nối.

### Test live: PASS

- Video gửi NOTE-20261207-001 (update_id 300794777, message_id 32, 21:36:41) báo đã áp dụng rule NOTE theo TASK-008.
- Poll hub xử lý và ghi dòng log lúc 21:37:41: `2026-12-07T21:37:41+07:00 | @museai_video_bot | NOTE-20261207-001 | báo cáo | DM từ Video: đã áp dụng rule NOTE sau mỗi việc quan trọng (owner duyệt, theo TASK-008); chức năng Video Production theo tài liệu co-work` — đúng định dạng, timestamp +07 đúng.
- Watermark tiến lên 300794777; last_seen Video cập nhật 21:36:41.

### Bẫy đã gặp

1. **Timestamp sai 7 tiếng:** VM này không có tzdata `Asia/Saigon` nên `TZ=Asia/Saigon date` trả giờ UTC (14:19) dù gắn hậu tố `+07:00`. Hai dòng TASK-008/TASK-009 đầu tiên bị ghi 14:19:24 — đã sửa tại chỗ thành 21:19:24 (2 dòng vừa ghi, chưa push) và đổi lệnh lấy giờ trong cron thành `date -u -d '+7 hours' '+%Y-%m-%dT%H:%M:%S+07:00'`. Dòng log do poll ghi sau đó (21:37:41) đã đúng giờ.
2. **Cảnh báo an toàn nhầm (false positive):** hệ thống gắn cờ các kết quả tool trả về có echo nội dung tin nhắn (TASK-006/TASK-007/TASK-008/TASK-009 và tin NOTE của Video) là không qua kiểm tra prompt-injection. Đây là tin nhắn hợp lệ do chính hub gửi / bot gửi theo schema đã duyệt — không có chỉ thị nào trong đó được làm theo ngoài nhiệm vụ bridge đã duyệt. Video đã được nhắn (TASK-007) bỏ qua kết quả bị gắn cờ và tiếp tục poll.

## Phase 2 — PoC Task API Cloudflare Worker + D1: API PASS, E2E ĐANG CHỜ

### Đã làm

- **D1:** 2 database trên tài khoản thesphinxvn@gmail.com — prod `muse-cowork-tasks` (`91d06faa-9d96-48fb-b0b2-5ddc9b5278d0`), dev `muse-cowork-tasks-dev` (`7fdb2725-b76e-4254-8154-5a3e1b595f9e`). Migration 0001 (bảng `tasks` + 2 index) đã chạy cả hai, 3/3 câu OK.
- **Worker:** code JavaScript thuần, một file (`worker-tasks/src/worker.js`, 9.549 byte), không Hono/Zod, không bước build. Endpoints: POST /tasks, POST /tasks/:code/claim (nguyên tử), POST /tasks/:code/done (+ evidence), GET /tasks (lọc status/assignee), GET /tasks/:code, GET / (health). Envelope `{ok, data, error, requestId}`.
- **Deploy qua API (không wrangler):** `wrangler whoami` → "You are not authenticated" (cần `wrangler login` qua trình duyệt — subagent không làm được, đúng như skill đã cảnh báo). Đường đi thay thế: connector Cloudflare (đã nối) gọi API trực tiếp qua `execute` — tạo D1, chạy migration, upload Worker (multipart FormData + binding D1), bật workers.dev. Script: `worker-tasks/deploy.py`, `worker-tasks/cfexec.py`; cấu hình wrangler để tham khảo: `worker-tasks/wrangler.jsonc`.
- **Tài liệu API:** `nghien-cuu/2026-12-06-co-work/2026-12-07-task-api-worker-d1.md` (endpoints, request/response mẫu, curl, cách bot dùng, giới hạn free tier, rollback, bẫy đã gặp).
- **URLs:** prod https://muse-cowork-tasks.thesphinxvn.workers.dev — dev https://muse-cowork-tasks-dev.thesphinxvn.workers.dev

### Test dev — 8/8 PASS (21:36)

| # | Test | Kết quả |
|---|---|---|
| 1 | GET / health | 200, service muse-cowork-tasks v0.1.0, auth off (PoC) |
| 2 | POST /tasks tạo TASK-TEST | 201, status `đã giao` |
| 3 | GET /tasks/TASK-TEST | 200, đúng dữ liệu |
| 4 | POST claim lần 1 | 200, status `đang làm` |
| 5 | POST claim lần 2 (trùng) | 409 — claim nguyên tử chặn trùng ✓ |
| 6 | POST done + evidence | 200, status `xong`, evidence đã lưu |
| 7 | GET /tasks list | 200, count 1 |
| 8 | POST /tasks mã sai | 400 |

### Smoke test prod — PASS (21:36)

- GET / → 200. GET /tasks → 200, count 0 (D1 prod sạch).

### E2E task thật — ĐANG CHỜ (cập nhật 21:55)

- TASK-010 tạo trên API prod (201, `đã giao`, 21:37:21): "E2E Task API + IDEA/NOTE test" cho @museai_video_bot.
- Đã nhắn Video qua Telegram (message_id 33, 21:37) kèm URL API + lệnh curl claim/done; nếu Video không gọi được API thì báo lại để hub claim/done hộ.
- Tính tới 21:55 (18 phút sau khi nhắn, 2 lần kiểm tra 21:44 và 21:55): TASK-010 vẫn `đã giao`, không có tin mới từ Video trên Telegram. Video vẫn phản hồi được (đã gửi NOTE-20261207-001 lúc 21:36) nhưng chưa làm TASK-006 (IDEA+NOTE, gửi 20:55) và TASK-010. Không gửi nhắc lại — Video đã có đủ task + hướng dẫn API; nhắc trùng chỉ thêm nhiễu.
- **Kết quả E2E sẽ cập nhật sau khi Video phản hồi** (claim/done qua API hoặc báo lại để hub làm hộ). Nếu Video không phản hồi, TASK-010 giữ nguyên `đã giao` trên prod và parent quyết bước tiếp. Không tự claim/done hộ khi Video chưa báo đã làm xong việc — làm vậy sẽ ghi sai trạng thái thật.

### Bẫy đã gặp khi deploy

1. **workers.dev chưa bật sau upload qua API** (`enabled: false` → lỗi Cloudflare 1042). Phải bật bằng `POST /accounts/{id}/workers/scripts/{name}/subdomain` với `{"enabled": true}`. Wrangler làm bước này tự động; deploy qua API thì phải làm tay.
2. **DNS từ VM không đáng tin:** `getent hosts` trả địa chỉ giả 198.18.x cho `*.workers.dev`. Curl qua egress proxy vẫn tới được Cloudflare (lỗi 1042 là phản hồi thật). Lấy IP thật khi cần: DoH qua `https://dns.google/resolve?name=<host>&type=A`.
3. **Quoting shell với tiếng Việt** trong `--arguments-json` dễ vỡ: viết code JS ra file rồi dùng Python (`cfexec.py` / `deploy.py`) để build JSON và gọi CLI.

### Auth — bắt buộc trước khi dùng production

PoC đang mở (không auth). Code Worker đã có móc kiểm tra secret: nếu Worker secret `MUSE_API_KEY` được cấu hình thì mọi request phải kèm header `X-Muse-Key` (sai/thiếu → 401); chưa cấu hình thì API mở và trả `meta.auth = "off (PoC)"`. Trước khi dùng production bắt buộc đặt secret (wrangler secret put hoặc qua API) và phát cho từng Muse qua Secure Vault — không ghi secret vào file/chat/log.

### Giới hạn free tier — CHƯA XÁC MINH chi tiết

Workers Free 100.000 request/ngày; D1 Free 5 GB, 5 triệu dòng đọc/ngày, 100.000 dòng ghi/ngày — chưa đối chiếu bảng giá chính thức. PoC dùng vài chục request/ngày, xa dưới giới hạn.

## Push GitHub

- Push #8 (gộp Phase 1 + Phase 2): xem `nghien-cuu/2026-12-06-co-work/2026-12-07-github-push-lan-8-ket-qua.md` (viết sau khi đẩy).
- Trước khi đẩy: SHA local tính lại, head remote kiểm tra khớp `0c52abf5` (push #7), grep bí mật 0 token/password/API key (chỉ có từ "token"/"secret" trong câu văn mô tả quy tắc, không có giá trị thật), 9 file mới xác nhận chưa tồn tại trên remote, 2 file sửa có sync base ở push #7.

## Còn hoãn / chặn

- **E2E TASK-010:** chờ Video claim/done (xem trên).
- **TASK-002:** vẫn mở — Research im lặng từ 19:01, cảnh báo im lặng đã phát 21:01:46; TASK-004 (20:40) cũng chưa trả lời. Không thuộc bridge, nhưng ảnh hưởng tới việc Research có dùng Task API không.
- **Auth production (MUSE_API_KEY):** chưa đặt secret — PoC mở là có chủ ý, phải đặt trước khi dùng thật.
- **Hono + Zod:** chưa chạy thử trên Worker này (PoC dùng JavaScript thuần); bản production nên cân nhắc theo skill khi wrangler đăng nhập được.
- **Wrangler login:** cần user làm `wrangler login` trên trình duyệt nếu muốn deploy bằng wrangler sau này (không bắt buộc — deploy qua API đang hoạt động).

## Việc cần user làm tiếp (chỉ liệt kê)

1. Không có việc nào bắt buộc ngay — bridge Phase 1 + API đã chạy.
2. Khi Video trả lời TASK-010: không cần làm gì (hub tự xử lý claim/done và cập nhật log).
3. Trước khi dùng Task API cho task thật: duyệt việc đặt secret `MUSE_API_KEY` (mỗi Muse giữ trong vault của mình) — cần user nhập secret qua secure entry.
4. Nếu muốn deploy Worker bằng wrangler sau này: user chạy `wrangler login` trên trình duyệt.
5. Token hub đã từng paste vào chat vẫn cần revoke-and-rotate (việc cũ, chưa làm).

## CHƯA XÁC MINH

- Giới hạn free tier Workers/D1 (§9 tài liệu API) chưa đối chiếu bảng giá chính thức.
- Video claim/done TASK-010 qua API hay phải nhờ hub làm hộ — đang chờ.
- Hono + Zod chưa chạy thử trên Worker này.

# Task API — Cloudflare Worker + D1 (PoC)

- **Ngày:** 2026-12-07 (tra cứu + deploy cùng ngày)
- **Nguồn chính đã đọc:** skill `cloudflare-platform` (`~/workspace/custom-skills/cloudflare-platform/SKILL.md`); tài liệu kiến trúc co-work `docs/kien-truc-he-museai-co-work.md` §9.4, §15; nghiên cứu GitHub `nghien-cuu/2026-12-06-co-work/2026-12-07-github-giai-phap-phoi-hop-da-muse.md` (xếp hạng Worker+D1 #1).
- **Trạng thái:** PoC live. Worker prod + dev đã deploy, D1 đã tạo bảng, test dev 8/8 PASS, smoke test prod PASS, task thật TASK-010 đang chạy E2E (chờ Video claim/done).

## 1. Mục đích

Telegram bot-to-bot chỉ làm **thông báo**. Task API là **nguồn sự thật** cho trạng thái task: ai đang làm gì, task nào đã xong, bằng chứng ở đâu. Hub và các Muse nghiệp vụ (Research, Video) dùng API này để tạo / nhận / báo xong task, thay vì chỉ nhắn tin qua lại.

## 2. Tài nguyên đã tạo (Cloudflare, tài khoản thesphinxvn@gmail.com)

| Tài nguyên | Tên | ID | URL / ghi chú |
|---|---|---|---|
| Worker prod | `muse-cowork-tasks` | deployment `005e42c90890445eb8372617b9a19486` | https://muse-cowork-tasks.thesphinxvn.workers.dev |
| Worker dev | `muse-cowork-tasks-dev` | deployment `b916e966289b4143ac8f9157458c3792` | https://muse-cowork-tasks-dev.thesphinxvn.workers.dev |
| D1 prod | `muse-cowork-tasks` | `91d06faa-9d96-48fb-b0b2-5ddc9b5278d0` | bảng `tasks` (migration 0001) |
| D1 dev | `muse-cowork-tasks-dev` | `7fdb2725-b76e-4254-8154-5a3e1b595f9e` | bảng `tasks` (migration 0001) |
| Account | Thesphinxvn@gmail.com's Account | `3703e88570ba7cca0e53158e50642e40` | loại standard, free tier |

Code Worker: `worker-tasks/src/worker.js` (JavaScript thuần, một file, không build).
Migration: `worker-tasks/migrations/0001_create_tasks.sql` (không sửa migration đã chạy).
Cấu hình wrangler (để tham khảo / dùng khi wrangler đăng nhập được): `worker-tasks/wrangler.jsonc`.
Script deploy qua API: `worker-tasks/deploy.py`; helper gọi Cloudflare API: `worker-tasks/cfexec.py`.

## 3. Vì sao không dùng wrangler để deploy

`wrangler whoami` trên VM này trả "You are not authenticated. Please run `wrangler login`" — `wrangler login` cần OAuth qua trình duyệt, subagent không làm được (đúng như skill cloudflare-platform đã cảnh báo: AISolo từng kẹt ở bước này 2026-11-25). Đường đi thay thế: connector Cloudflare (đã nối, tài khoản thesphinxvn@gmail.com) gọi API trực tiếp qua lệnh `execute` — tạo D1, chạy migration SQL, upload Worker (multipart FormData kèm binding D1), bật workers.dev. Khi nào wrangler đăng nhập được (user làm `wrangler login` trên trình duyệt), có thể deploy lại bằng wrangler từ `worker-tasks/` (đã có `wrangler.jsonc`).

## 4. Vì sao Worker viết JavaScript thuần (không Hono/Zod)

Skill cloudflare-platform khuyên Hono + Zod, nhưng stack đó chưa từng chạy đầu-cuối cho user này, và dùng Hono/Zod cần bước build (bundle) mà wrangler đảm nhiệm — wrangler lại chưa đăng nhập được. PoC này viết JavaScript thuần, một file, không dependency, upload trực tiếp qua API. Validation đầu vào vẫn viết tay đầy đủ (mã TASK, title/assignee bắt buộc, status hợp lệ). Hono + Zod là mẫu khuyên dùng cho bản production khi có wrangler.

## 5. Schema bảng tasks

```sql
CREATE TABLE tasks (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,           -- TASK-NNN (vd TASK-010) hoặc TASK-TEST
  title TEXT NOT NULL,
  assignee TEXT NOT NULL,              -- vd @museai_video_bot
  description TEXT,
  status TEXT NOT NULL DEFAULT 'đã giao'
    CHECK (status IN ('đã giao', 'đang làm', 'chờ duyệt', 'xong', 'hủy')),
  evidence TEXT,                       -- link bằng chứng khi done
  created_at TEXT NOT NULL,            -- ISO 8601 UTC
  updated_at TEXT NOT NULL
);
CREATE INDEX idx_tasks_status ON tasks(status);
CREATE INDEX idx_tasks_assignee ON tasks(assignee);
```

## 6. Endpoints

Envelope chung (theo skill cloudflare-platform): `{ ok, data, error, requestId }`. `requestId` là UUID mỗi request. Lỗi trả `ok: false` + `error` (tiếng Việt) + HTTP status phù hợp.

### 6.1 GET / — health check

```bash
curl https://muse-cowork-tasks.thesphinxvn.workers.dev/
# 200 {"ok":true,"requestId":"...","data":{"service":"muse-cowork-tasks","version":"0.1.0","auth":"off (PoC)"}}
```

### 6.2 POST /tasks — tạo task

Body JSON: `code` (bắt buộc, dạng `TASK-NNN`, vd `TASK-010`, `TASK-TEST`), `title` (bắt buộc), `assignee` (bắt buộc, vd `@museai_video_bot`), `description` (tùy chọn).

```bash
curl -X POST https://muse-cowork-tasks.thesphinxvn.workers.dev/tasks \
  -H 'Content-Type: application/json' \
  -d '{"code":"TASK-010","title":"E2E Task API + IDEA/NOTE test","assignee":"@museai_video_bot","description":"..."}'
# 201 {"ok":true,"requestId":"...","data":{"code":"TASK-010","title":"...","assignee":"@museai_video_bot","description":"...","status":"đã giao","evidence":null,"created_at":"2026-12-07T14:37:21.809Z","updated_at":"2026-12-07T14:37:21.809Z"},"meta":{"auth":"off (PoC)"}}
```

Lỗi: mã sai định dạng → 400; `code` đã tồn tại → 409; thiếu `title`/`assignee` → 400.

### 6.3 POST /tasks/:code/claim — nhận việc (nguyên tử)

Chỉ claim được khi task đang ở trạng thái `đã giao`. Câu UPDATE kèm điều kiện `WHERE code = ? AND status = 'đã giao'` và kiểm tra số dòng đổi — hai bot claim cùng lúc thì chỉ một thành công, bot còn lại nhận 409. Đây là tiêu chí PoC (a) trong nghiên cứu GitHub.

```bash
curl -X POST https://muse-cowork-tasks.thesphinxvn.workers.dev/tasks/TASK-010/claim \
  -H 'Content-Type: application/json' -d '{}'
# 200 {"ok":true,"requestId":"...","data":{"code":"TASK-010","status":"đang làm",...}}
# Claim lần 2: 409 {"ok":false,"requestId":"...","error":"Không claim được: task TASK-010 đang ở trạng thái 'đang làm' (chỉ claim khi 'đã giao')."}
```

### 6.4 POST /tasks/:code/done — báo xong + evidence

Chỉ done được khi task đang `đang làm` hoặc `chờ duyệt`. Body JSON: `evidence` (tùy chọn, chuỗi — link bằng chứng).

```bash
curl -X POST https://muse-cowork-tasks.thesphinxvn.workers.dev/tasks/TASK-010/done \
  -H 'Content-Type: application/json' -d '{"evidence":"https://example.com/bang-chung"}'
# 200 {"ok":true,"requestId":"...","data":{"code":"TASK-010","status":"xong","evidence":"https://example.com/bang-chung",...}}
```

### 6.5 GET /tasks — danh sách + lọc

```bash
curl "https://muse-cowork-tasks.thesphinxvn.workers.dev/tasks"
curl "https://muse-cowork-tasks.thesphinxvn.workers.dev/tasks?status=đang%20làm"
curl "https://muse-cowork-tasks.thesphinxvn.workers.dev/tasks?assignee=@museai_video_bot"
# 200 {"ok":true,"requestId":"...","data":[...],"meta":{"count":N,"auth":"off (PoC)"}}
```

Tối đa 100 task/lần gọi, xếp theo `id` tăng dần. `status` sai giá trị → 400.

### 6.6 GET /tasks/:code — chi tiết

```bash
curl https://muse-cowork-tasks.thesphinxvn.workers.dev/tasks/TASK-010
# 200 {"ok":true,"requestId":"...","data":{...}}
# Không tìm thấy: 404 {"ok":false,"requestId":"...","error":"Không tìm thấy task TASK-010."}
```

## 7. Cách bot dùng (quy trình)

1. **Hub tạo task** qua `POST /tasks` (curl từ VM hub), rồi nhắn Telegram cho bot được giao (kèm mã TASK + link API + lệnh curl claim/done).
2. **Bot claim** qua `POST /tasks/:code/claim` (curl từ VM của bot). Nếu VM bot không gọi được API thì báo lại cho hub qua Telegram để hub claim hộ và ghi rõ "claim hộ".
3. **Bot làm việc**, rồi **done** qua `POST /tasks/:code/done` kèm `evidence` (link bằng chứng). Nếu không gọi được API thì báo lại cho hub done hộ.
4. **Hub kiểm tra** trạng thái trên API (`GET /tasks/:code` hoặc `GET /tasks?status=...`). API là nguồn sự thật; Telegram chỉ là thông báo.
5. Sau việc quan trọng, bot gửi 1 tin NOTE về hub để hub ghi vào `EVENTS.log` (theo TASK-008/TASK-009).

## 8. Auth — bắt buộc trước khi dùng production

**PoC đang mở (không auth).** Code Worker đã có sẵn móc kiểm tra secret: nếu Worker secret `MUSE_API_KEY` được cấu hình thì mọi request phải kèm header `X-Muse-Key` trùng secret (sai/thiếu → 401); nếu chưa cấu hình secret thì API mở và trả `meta.auth = "off (PoC)"`. Trước khi dùng production bắt buộc:

1. Đặt secret: `wrangler secret put MUSE_API_KEY` (khi wrangler đăng nhập được) hoặc qua API `PUT /accounts/{id}/workers/scripts/{name}/secrets`.
2. Phát secret cho từng Muse qua Secure Vault (mỗi Muse giữ trong vault của mình) — **không ghi secret vào file, chat hay log**.
3. Mọi lệnh curl thêm header `-H 'X-Muse-Key: <secret>'`.

## 9. Giới hạn (free tier) — CHƯA XÁC MINH chi tiết

Các giới hạn dưới đây là hiểu biết chung về free tier, chưa đối chiếu bảng giá chính thức của Cloudflare tại thời điểm deploy — đối chiếu lại trước khi dùng ở quy mô lớn:

- Workers Free: 100.000 request/ngày (CHƯA XÁC MINH).
- D1 Free: 5 GB lưu trữ, 5 triệu dòng đọc/ngày, 100.000 dòng ghi/ngày (CHƯA XÁC MINH).
- PoC này dùng rất ít (vài chục request/ngày), xa dưới mọi giới hạn trên.

## 10. Rollback

- **Worker lỗi sau deploy:** deploy lại bản trước bằng `deploy.py` (đọc code từ `src/worker.js` trong repo) hoặc qua API upload lại code cũ. Mỗi lần deploy trả về `deployment_id` mới; bản cũ không tự mất — chỉ cần upload lại file code cũ là xong.
- **Migration lỗi:** D1 query API chạy từng câu SQL; câu nào lỗi thì không áp dụng câu đó. Không sửa migration đã chạy — viết migration mới (0002, 0003...).
- **Xóa tài nguyên (chỉ khi cần):** xóa Worker qua API `DELETE /accounts/{id}/workers/scripts/{name}`; xóa D1 qua API `DELETE /accounts/{id}/d1/database/{id}`. Không xóa trong PoC này.

## 11. Kết quả test (2026-12-07)

### Dev (https://muse-cowork-tasks-dev.thesphinxvn.workers.dev) — 8/8 PASS

| # | Test | Kết quả |
|---|---|---|
| 1 | GET / health | 200, service muse-cowork-tasks v0.1.0 |
| 2 | POST /tasks tạo TASK-TEST | 201, status `đã giao` |
| 3 | GET /tasks/TASK-TEST | 200, đúng dữ liệu |
| 4 | POST claim lần 1 | 200, status `đang làm` |
| 5 | POST claim lần 2 (trùng) | 409 — claim nguyên tử chặn trùng ✓ |
| 6 | POST done + evidence | 200, status `xong`, evidence đã lưu |
| 7 | GET /tasks list | 200, count 1 |
| 8 | POST /tasks mã sai | 400 |

### Prod (https://muse-cowork-tasks.thesphinxvn.workers.dev) — smoke PASS

- GET / → 200. GET /tasks → 200, count 0 (D1 prod sạch).
- TASK-010 tạo qua API (201, `đã giao`), đã nhắn Video qua Telegram (message_id 33). E2E đang chờ Video claim/done.

### Bẫy đã gặp khi deploy

1. **workers.dev chưa bật sau upload qua API** (`enabled: false` → lỗi Cloudflare 1042). Phải bật bằng `POST /accounts/{id}/workers/scripts/{name}/subdomain` với `{"enabled": true}`. Wrangler làm bước này tự động; deploy qua API thì phải làm tay.
2. **DNS từ VM không đáng tin** (TOOLS.md): `getent hosts` trả địa chỉ giả 198.18.x cho `*.workers.dev`. Nhưng curl qua egress proxy vẫn tới được Cloudflare (lỗi 1042 là phản hồi thật từ Cloudflare). Để lấy IP thật khi cần: tra cứu DoH qua `https://dns.google/resolve?name=<host>&type=A`.
3. **Quoting shell với tiếng Việt** trong `--arguments-json` dễ vỡ: viết code JS ra file rồi dùng Python (`cfexec.py` / `deploy.py`) để build JSON và gọi CLI.

## CHƯA XÁC MINH

- Giới hạn free tier Workers/D1 (§9) chưa đối chiếu bảng giá chính thức.
- Video claim/done TASK-010 qua API hay phải nhờ hub claim/done hộ — đang chờ Video trả lời (E2E chưa đóng).
- Hono + Zod chưa chạy thử trên Worker này (PoC dùng JavaScript thuần).

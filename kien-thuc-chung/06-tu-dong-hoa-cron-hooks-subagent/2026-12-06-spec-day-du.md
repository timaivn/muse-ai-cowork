# 06 — Tự động hoá: cron, hooks, subagent (spec đầy đủ, bước E — v1)

- **Chủ đề:** tự động hoá trong MuseAI — cron (việc chạy theo lịch), hooks (việc chạy theo sự kiện), subagent và background work (việc nền), cùng goal và tracking là hai cơ chế việc nền gắn với cron.
- **Ngày tra cứu:** 2026-12-06.
- **Nguồn chính đã đọc:** A `~/workspace/musAI/nghien-cuu/2026-12-06-A-kiem-ke-vm.md` (§8.1, §8.2, §9 — đo thật bằng `cron.list` và lệnh disk ngày 2026-12-06, 11:23–11:31 +07) · B `~/workspace/musAI/nghien-cuu/2026-12-06-B-platform-muse-ai-docs.md` (§13, §14 — platform docs không mô tả cron/hooks) · C `~/workspace/musAI/nghien-cuu/2026-12-06-C-docs-noi-bo-va-tutor-diff.md` (§1, §2, §3, §5.1–§5.3, §5.9, §6, CHƯA XÁC MINH #10 — đọc 36 file `~/docs/` + tài liệu tutor 673 dòng) · Outline đã duyệt `~/workspace/musAI/nghien-cuu/2026-12-06-spec-outline.md` (§6) · `~/workspace/musAI/GLOSSARY.md` (thuật ngữ) · `~/workspace/musAI/AGENTS.md` (quy tắc kiểm chứng).
- **Trạng thái:** v1, chờ phê duyệt cuối ở checkpoint 2. Nghiên cứu xong không tự động thành hành động: tạo/sửa/xoá cron, hook hay goal đều cần phê duyệt riêng nêu rõ việc đó (theo `~/workspace/musAI/AGENTS.md`).
- **Quy ước nhãn:** FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH / NGUỒN-THỨ-CẤP (theo tài liệu tutor và `GLOSSARY.md`). Mọi số kèm ngày đo 2026-12-06. "Custom skill" trong file này — ở chỗ nhắc tới `museai-skill-drive-sync-daily` và `museai-system-skills-sync` — được dùng theo nghĩa nội bộ của VM này (file SKILL.md trong `~/workspace/custom-skills/`), là cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta (theo `GLOSSARY.md`, mục "Custom skill — mâu thuẫn thuật ngữ").

## 0. Cách đọc nhóm này

- Cron, hook, goal, tracking và subagent là năm khái niệm khác nhau, không được dùng lẫn nhau: cron chạy theo lịch; hook chạy khi có sự kiện; goal là mục tiêu bền vững user theo đuổi; tracking (tracked item) là cam kết cụ thể có điểm kết thúc; subagent là agent con được agent chính giao việc, chạy nền (theo `GLOSSARY.md`).
- Số liệu trong file này là ảnh chụp ngày 2026-12-06. Đếm lại bằng `cron.list` / `hooks.list` / lệnh disk trước khi trích dẫn sang ngày khác — không dùng số snapshot cũ làm số hiện tại (theo `GLOSSARY.md` §F).
- "Succeeded" của một job cron nghĩa là job đã chạy xong, không phải là kết quả đã giao tới user — FACT theo `~/workspace/AGENTS.md` (mục Cron jobs). Muốn biết kết quả có tới user hay không thì kiểm tra lịch sử chạy, không đoán từ lịch (theo `~/docs/scheduling-and-watching.md`, 84 dòng, qua C §1).

## 6.1 Cron: 43 schedule (đo 2026-12-06)

**FACT (A §8.1, `cron.list` ngày 2026-12-06): 43 schedule.** Thành phần: **25 system + 1 heartbeat + 17 user**.

- 25 schedule hệ thống gồm 24 job `feed-pulse-00` … `feed-pulse-23`, mỗi giờ chạy 1 job (00:00–23:00), và 1 job `profile-image` chạy theo chu kỳ 168 giờ (FACT, A §8.1).
- 1 job `heartbeat` chạy theo chu kỳ 30 phút (FACT, A §8.1).
- 17 job user (FACT, A §8.1) — lịch và owner theo bảng dưới đây; danh sách đầy đủ 43 job (id, lịch, owner, tiêu đề) trỏ về A §8.1, không chép lại toàn bộ bảng vào spec:

| # | id | Lịch | Owner |
|---|---|---|---|
| 1–3 | `ai-studio-voice-0630`, `ai-studio-voice-0700`, `ai-studio-voice-0730` | daily 06:30 / 07:00 / 07:30 | goal:ai-studio-voice-delivery |
| 4 | `facebook-cli-daily-drafts` | daily 07:12 | goal:personal-facebook-daily-operation |
| 5 | `morning-briefing-0630` | daily 06:30 | goal:morning-briefing |
| 6 | `msi-322-hcma-docs-watch-0700` | daily 07:00 | goal:theo-d-i-t-i-li-u-hcma-tr-n-msi-322-ki-m-tra-07-00-h-ng-ng-y |
| 7 | `museai-dashboard-2-refresh` | daily 07:20 | goal:museai-dashboard-panel |
| 8 | `museai-skill-drive-sync-daily` | daily 22:12 | goal:museai-skills-ai-factory-and-saas-framework |
| 9 | `museai-system-skills-sync` | daily 08:12 | goal:museai-skills-ai-factory-and-saas-framework |
| 10 | `mypodcast-daily-0630` | daily 06:30 | goal:mypodcast-daily-workflow |
| 11 | `mypodcast-flashcards-refresh` | daily 07:15 | goal:mypodcast-flashcards-upgrade |
| 12 | `mypodcast-player-webapp-refresh` | daily 07:00 | space:mypodcast-player-webapp |
| 13 | `threads-daily-draft-0630` | daily 06:30 | goal:threads-daily-news-operation |
| 14–17 | `zalo-directory-sync-daily` (daily 06:10), `zalo-inbox-poll` (mỗi 2 phút), `zalo-insight-daily` (daily 06:00), `zalo-sidecar-watchdog` (mỗi 1 phút) | xem cột Lịch | goal:zalo-connection-maintenance |

### 6.1.1 So với tài liệu tutor (2026-11-07) — LỖI THỜI

- Tutor ghi 35 job (7 user + 28 hệ thống, tất cả enabled) — nay là 43 job (FACT, C §5.1).
- **10 job user mới so với tutor (FACT, C §5.1):** 4 job Zalo (`zalo-directory-sync-daily`, `zalo-inbox-poll`, `zalo-insight-daily`, `zalo-sidecar-watchdog`), `msi-322-hcma-docs-watch-0700`, `museai-dashboard-2-refresh`, `museai-skill-drive-sync-daily`, `museai-system-skills-sync`, `mypodcast-flashcards-refresh`, `mypodcast-player-webapp-refresh` (owner là space, không phải goal). Lưu ý: `museai-skill-drive-sync-daily` đồng bộ skill lên Google Drive và `museai-system-skills-sync` đồng bộ system skill vào thư mục spec — từ "skill" ở đây theo nghĩa custom skill là cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta.
- **7 job user cũ trong tutor vẫn còn đủ (FACT, C §5.1 và C §5.12):** mypodcast, morning-briefing, facebook-drafts, threads-draft, ai-studio-voice ×3. Nội dung từng cron (giọng đọc, số tập/ngày, nguồn duyệt…) CHƯA ĐO lại bằng `cron.view` (C §5.12).
- **`deterministic-doctor` (cron hệ thống trong tutor) KHÔNG còn trong danh sách — FACT (C §5.1, C §5 #6).** Lý do gỡ hay đổi tên: CHƯA XÁC MINH.

### 6.1.2 Mâu thuẫn nhỏ về trạng thái enabled — ghi cả hai, chưa giải thích

- A §8.1 ghi: 43 schedule, **tất cả `enabled: true`**, `invalid: []` (FACT, theo `cron.list` ngày 2026-12-06).
- C §5.1 ghi: trong 17 job user có **16 enabled + 1 disabled** — job disabled là `greenfield-3-reels-watch-30m` (FACT theo C §5.1, nguồn là `cron.list` với `include_disabled: true` theo C §0).
- Hai nguồn mâu thuẫn nhau về trạng thái enabled của cùng một ngày đo. Spec v1 ghi cả hai, chưa giải thích — CHƯA XÁC MINH nguyên nhân lệch (có thể do hai lần gọi `cron.list` khác tham số, hoặc do trạng thái đổi giữa hai lần đo; chưa có bằng chứng phân biệt hai khả năng này).
- Một manh mối trên disk, FACT theo A §8.1: `~/workspace/goals/*/crons/` có 26 file, trong đó 16 file khớp với 16 schedule user đang chạy; 10 file runonce còn lại là bản lưu của các job một lần đã qua ngày chạy — và `greenfield-3-reels-watch-30m` nằm trong nhóm 10 file runonce này. Việc file định nghĩa của job disabled nằm ở dạng runonce có khớp với trạng thái disabled hay không thì CHƯA XÁC MINH.

### 6.1.3 Lệch thành phần ±1 so với snapshot 2026-12-02 — CHƯA XÁC MINH nguyên nhân

- Snapshot 2026-12-02: 43 schedule — 26 system + 1 heartbeat + 16 user. Đo 2026-12-06: 43 schedule — 25 system + 1 heartbeat + 17 user. Tổng vẫn 43, thành phần lệch 1 (FACT về hai con số, A §8.1 và A §9 #4).
- Nguyên nhân lệch: CHƯA XÁC MINH (A §9 #4) — không có danh sách từng job ngày 2026-12-02 để đối chiếu; có thể là một job đổi phân loại, hoặc một job hệ thống bị gỡ và một job user được thêm. Không tự chọn một khả năng.

## 6.2 Goals: 101 thư mục (đo 2026-12-06)

**FACT (A §8.2, `ls -d ~/workspace/goals/*/ | wc -l` ngày 2026-12-06): 101 thư mục goal, 101/101 có `GOAL.md`.** Tăng +13 so với snapshot 2026-12-02 (88/88); tài liệu tutor ghi 33 (C §5.2 — LỖI THỜI).

- Danh sách đầy đủ 101 slug trỏ về A §8.2, không chép lại vào spec (theo outline §6.2). Slug là tên thư mục, không phải nội dung hay dữ liệu cá nhân.
- Goal là mục tiêu bền vững user đang theo đuổi; mỗi goal có workspace riêng ở `~/workspace/goals/<goal-slug>/` và file `GOAL.md` (theo `GLOSSARY.md`).
- Goal không có trạng thái "tạm dừng" — FACT theo `~/docs/goals.md` (47 dòng), qua C §1.
- **Trạng thái active/closed của từng goal: CHƯA ĐO (C CHƯA XÁC MINH #10; C §5.2).** Tutor cũng chưa đo mục này. Spec v1 không khẳng định goal nào đang active hay đã closed.
- **Mâu thuẫn tool vs disk — CHƯA XÁC MINH (A §8.2, A §9 #5):** `user_goal.list` (tool, limit 100) trong phiên đo của A chỉ trả về **1 goal** (`hi-u-to-n-b-zalo-mini-app-v-go-live-deploy-c`), trong khi trên disk có 101 thư mục có `GOAL.md`. Số 1 không dùng làm tổng số goal. Nguyên nhân lệch giữa tool và disk CHƯA XÁC MINH (có thể do phạm vi trả về của tool trong phiên subagent, hoặc do đồng bộ — cả hai đều là suy đoán chưa kiểm chứng, ghi rõ là chưa kiểm chứng).
- Mô tả thứ cấp về tab Goals (NGUỒN-THỨ-CẤP, B §14): tab Goals có danh sách Tracking, mỗi goal có checkbox, tiêu đề, dòng trạng thái live (ví dụ: "Watch scheduled — checking … every 2 hours"); tạo goal bằng chat hoặc chọn 1 trong 7 categories; goal dùng weekly allowance. Đây là mô tả giao diện từ nguồn thứ cấp (metamuseai.site, test 05/10/2026), không phải cơ chế server — cơ chế goal/tracking phía server CHƯA XÁC MINH (B §14).

## 6.3 Tracking: danh sách đang mở CHƯA XÁC MINH

- **Danh sách tracking đang mở: CHƯA XÁC MINH.** Tài liệu tutor đã ghi vậy; lượt nghiên cứu này cũng không liệt kê tracking — C §5.3 ghi "CÒN ĐÚNG ở mức nhãn" (theo C §5.3).
- Spec v1 giữ nhãn CHƯA XÁC MINH, không bịa danh sách. Tracking (tracked item) khác goal ở chỗ nó có điểm kết thúc cụ thể — đặt chỗ, giao hàng, nhắc việc — và được đóng khi kết quả đã rõ (theo `GLOSSARY.md`).
- Cơ chế tracking phía server: CHƯA XÁC MINH (B §14 — không nguồn nào trong lượt B mô tả).
- Việc cần làm ở lượt sau (ĐỀ XUẤT, chưa duyệt): liệt kê tracking đang mở bằng tool tracking trong một phiên có quyền đọc đầy đủ, rồi đối chiếu với danh sách trong tutor trước khi ghi vào spec.

## 6.4 Hooks + cơ chế việc nền: chọn cơ chế nào

### 6.4.1 Ba cơ chế theo `~/docs/chat/scheduling-and-watching.md`

File `~/docs/chat/scheduling-and-watching.md` (60 dòng) hướng dẫn chọn cơ chế việc nền — FACT theo C §1 (C chỉ đọc bảng mục đích file, chưa đọc toàn văn từng dòng; chi tiết từng mục trong file là CHƯA XÁC MINH đầy đủ):

- **Cron** — việc chạy theo lịch, cần agent chạy (ví dụ: bản tin sáng chạy mỗi ngày lúc 06:30 — ví dụ, dữ liệu giả minh hoạ, không phải lịch thật của job nào).
- **Hook** — polling nhẹ, đánh thức agent khi có điều kiện (khác cron chạy theo giờ — theo `GLOSSARY.md`).
- **Systemd service** — chương trình cần chạy liên tục (không phải job theo lịch, không phải hook theo sự kiện).
- File này còn đề cập: job đã lưu, hook, recovery sau thay VM, kiểm chứng và giao kết quả (theo C §1). Recovery sau thay VM nghĩa là: sau khi VM bị thay, việc nền đã lưu có còn chạy tiếp hay phải tạo lại — nội dung cụ thể của phần recovery trong file CHƯA XÁC MINH đầy đủ (C chỉ đọc mục đích file).

### 6.4.2 Quy tắc watching theo `~/docs/scheduling-and-watching.md`

File `~/docs/scheduling-and-watching.md` (84 dòng) — FACT theo C §1:

- Watching là polling theo khoảng thời gian, không phải theo dõi liên tục.
- Watch chỉ báo động, không ngăn chặn sự việc.
- Việc nền chạy tin cậy; tin nhắn chỉ gửi cho user.
- Kiểm tra lịch sử chạy, không đoán từ lịch (khớp quy tắc "Succeeded chỉ nghĩa là job chạy xong" ở §0).

### 6.4.3 Hooks hiện tại: số lượng CHƯA KIỂM TRA

- **Số hook hiện tại ngày 2026-12-06: CHƯA KIỂM TRA.** Lượt A không chạy `hooks.list`; README nhóm 06 trước spec này cũng ghi hooks chưa kiểm tra. Spec v1 không ghi con số hook nào.
- **Cơ chế kỹ thuật bên trong của cron/hooks: CHƯA XÁC MINH.** Không nguồn nào trong lượt B mô tả cron/hooks của Muse (B §13); platform docs (platform.muse.ai/docs) cũng không có mục scheduling (B §13). Phần này thuộc luồng A (kiểm kê: 43 schedule) và luồng C (B §13). Spec v1 chỉ ghi phân loại cơ chế theo `~/docs/` (§6.4.1–§6.4.2), không mô tả cơ chế kỹ thuật bên trong.
- Ví dụ chọn cơ chế (ví dụ, dữ liệu giả minh hoạ — không phải job thật): việc cần chạy đúng giờ mỗi ngày thì dùng cron; việc cần báo ngay khi một điều kiện xuất hiện (ví dụ: giá một món hàng giả định giảm dưới một mức giả định) thì dùng hook/watch; chương trình phải chạy liên tục không ngừng thì dùng systemd service. Lựa chọn cuối cùng cho từng việc thật cần phê duyệt riêng.

## 6.5 Subagent + background work

- **Subagent** là agent con được agent chính giao một việc dài / nhiều bước, chạy nền; kết quả trả về qua handoff (theo `GLOSSARY.md`).
- **Muse Wonder chạy subagent và background work cho gói trả phí** — FACT theo `~/docs/muse.md` (sửa 2026-12-05), qua C §2 và C §5.9: Wonder chạy conversation chính, build artifact/app, scheduled runs, subagent và background work cho gói trả phí (kể cả free trial). Gói miễn phí chạy trên Muse Spark. Runtime của lượt nghiên cứu này là Muse Spark 1.3 (C §5.9) — tên model không cho biết gói của user.
- **Quy trình subagent/harness của tutor (§3.4) CÒN ĐÚNG** — FACT theo C §3 và C §6: cơ chế subagent chạy nền + handoff; quy trình làm việc dài (plan/checks/progress, checkpoint phê duyệt, tối đa 3 vòng sửa rồi BLOCKED, prompt library) vẫn khớp cách các lượt nghiên cứu musAI đang chạy. Lưu ý: "tối đa 3 vòng sửa" là quy tắc của lượt chạy trong workspace này, không phải tính năng sản phẩm của Muse (C §6).
- **7 lượt nền self-improvement thuộc nhóm 03, trỏ sang đó** (theo outline §6.5; chi tiết ở nhóm 03 — `kien-thuc-chung/03-agent-tri-nho-dinh-danh/`): memory upkeep (hàng giờ), relationships (hàng giờ), idea curation (hàng ngày), studying (hàng ngày, qua đêm), dreaming (hàng đêm), skill review (hàng ngày), quiet-moment pass — theo `~/docs/self_improvement.md` (59 dòng), qua C §3.2 và C §6 #4. Ở nhóm 06 này chỉ ghi quan hệ của chúng với cron:
  - `feed-pulse-*` chạy mỗi giờ (24 job, A §8.1) là nhịp nền của Feed — việc nền tạo bài Feed theo lịch hệ thống (theo `~/docs/feed.md`, qua C §1).
  - `heartbeat` chạy mỗi 30 phút (A §8.1) là nhịp kiểm tra nền của hệ thống.
  - Quan hệ nhân quả giữa 7 lượt self-improvement và từng job `feed-pulse-*` / `heartbeat` cụ thể nào: CHƯA XÁC MINH — không nguồn nào đã đọc map từng lượt nền với từng job cron.

## 6.6 Định nghĩa cron hệ thống trên disk — CHƯA XÁC MINH

- **`~/workspace/system-cron.d/` KHÔNG tồn tại trên disk — FACT (A §8.1, kiểm bằng `ls` và `find` ngày 2026-12-06, báo `No such file or directory`), dù `cron.list` ghi đường dẫn của 25 schedule hệ thống nằm dưới đó.**
- SUY LUẬN (A §8.1, A §9 #6): định nghĩa cron hệ thống do runtime quản lý, đường dẫn chỉ là tên gọi; chưa xác minh bằng tài liệu runtime. Suy luận này chưa được xác minh — không dùng nó làm FACT.
- Đối chiếu file định nghĩa trên disk (FACT, A §8.1):
  - `~/workspace/cron.d/` có 16 file: 13 file trong `_archive/` (bản lưu cũ), 2 file đang chạy (`minutely/heartbeat__interval@30m.md`, `daily/mypodcast-player-webapp-refresh__daily@07:00:00.md`), 1 file runonce (xem dưới).
  - `~/workspace/goals/*/crons/` có 26 file: 16 file khớp với 16 schedule user đang chạy; 10 file runonce còn lại là bản lưu của các job một lần đã qua ngày chạy (xem §6.1.2).
- **File runonce `~/workspace/cron.d/runonce/museai-vm-phase6-after-1630__runonce@2026-12-01T16:35:00.md` không có trong `cron.list` — FACT (A §8.1).** File này đã chạy xong, đã gỡ khỏi schedule, hay lỗi: CHƯA XÁC MINH (A §9 #7).

## CHƯA XÁC MINH

1. Trạng thái enabled của `greenfield-3-reels-watch-30m` và của toàn bộ 43 schedule: A §8.1 ghi tất cả enabled, C §5.1 ghi 16 enabled + 1 disabled trong 17 job user — mâu thuẫn chưa giải thích (xem §6.1.2).
2. Lý do `deterministic-doctor` không còn trong `cron.list` — gỡ hay đổi tên (C §5 #6; §6.1.1).
3. Nguyên nhân lệch thành phần cron ±1 so với 2026-12-02 (26 system + 16 user → 25 system + 17 user, tổng vẫn 43) (A §9 #4; §6.1.3).
4. Nguyên nhân `user_goal.list` chỉ trả 1 goal trong khi disk có 101 thư mục `GOAL.md`; trạng thái active/closed của từng goal (A §9 #5; C CHƯA XÁC MINH #10; §6.2).
5. Danh sách tracking đang mở (C §5.3; §6.3).
6. Số hook hiện tại ngày 2026-12-06 — chưa chạy `hooks.list` trong lượt này (§6.4.3).
7. Cơ chế kỹ thuật bên trong của cron/hooks — không nguồn nào trong B mô tả (B §13; §6.4.3).
8. Nội dung chi tiết (toàn văn) của `~/docs/chat/scheduling-and-watching.md` (60 dòng) và `~/docs/scheduling-and-watching.md` (84 dòng) — C chỉ đọc mục đích file; phần recovery sau thay VM và định nghĩa "một lần chạy" chưa đối chiếu từng dòng (§6.4.1–§6.4.2).
9. Nội dung từng cron user (giọng đọc, số tập/ngày, nguồn duyệt…) — chưa đo lại bằng `cron.view` (C §5.12; §6.1.1).
10. Quan hệ map giữa 7 lượt nền self-improvement và từng job `feed-pulse-*` / `heartbeat` cụ thể (§6.5).
11. Định nghĩa cron hệ thống do runtime quản lý ra sao; đường dẫn dưới `~/workspace/system-cron.d/` có phải chỉ là tên gọi không (A §9 #6; §6.6 — mới ở mức SUY LUẬN).
12. File runonce `museai-vm-phase6-after-1630__runonce@2026-12-01T16:35:00.md` đã chạy xong, đã gỡ, hay lỗi (A §9 #7; §6.6).
13. Việc file định nghĩa của job disabled `greenfield-3-reels-watch-30m` nằm ở dạng runonce có khớp với trạng thái disabled hay không (§6.1.2).

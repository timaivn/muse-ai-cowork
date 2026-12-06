# 02 — Kiến trúc VM + hạ tầng (spec đầy đủ, bước E — v1)

- **Chủ đề:** Kiến trúc VM + hạ tầng của MuseAI — Muse Secure VM và Sentinel, số đo hạ tầng của VM này, filesystem bền vững vs ephemeral, tools trên VM, browser Muse for Chrome (quy tắc R1), và giới hạn về hạ tầng mạng / thiết bị ngoài VM.
- **Ngày tra cứu:** 2026-12-06.
- **Trạng thái:** v1 — chờ phê duyệt cuối ở checkpoint 2 (theo outline đã duyệt ở checkpoint D).
- **Nguồn chính đã đọc:**
  - A `~/workspace/musAI/nghien-cuu/2026-12-06-A-kiem-ke-vm.md` (kiểm kê VM bằng lệnh thật, đo 11:23–11:31 +07 ngày 2026-12-06) — nguồn chính cho §2.2, §2.3, §2.4.
  - B `~/workspace/musAI/nghien-cuu/2026-12-06-B-platform-muse-ai-docs.md` (lượt 1 browser 11:24–12:09 +07; lượt 2 web search 12:10 +07) — nguồn chính cho §2.1 và §2.5.
  - C `~/workspace/musAI/nghien-cuu/2026-12-06-C-docs-noi-bo-va-tutor-diff.md` (đọc 36 file `~/docs/` + tài liệu tutor 673 dòng, ngày 2026-12-06) — nguồn chính cho §2.6 và đối chiếu lịch sử số đo.
  - E `~/workspace/musAI/nghien-cuu/2026-12-06-E-chrome-extension-timaivn.md` (nghiên cứu extension chặn platform.muse.ai, ngày 2026-12-06) — nguồn chính cho §2.5.
  - Tài liệu tutor `~/workspace/tutor/kien-truc-he-thong-muse-ai.md` (673 dòng, ngày 2026-11-07) — chỉ đối chiếu trực tiếp cho con số version trình duyệt ở §2.5 và sự cố bvpt03 ở §2.6.
  - `~/workspace/musAI/AGENTS.md`, `~/workspace/musAI/GLOSSARY.md` (thuật ngữ), outline `~/workspace/musAI/nghien-cuu/2026-12-06-spec-outline.md` §2 (đã duyệt).
- **Quy ước nhãn:** FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH / NGUỒN-THỨ-CẤP (theo `~/workspace/musAI/AGENTS.md` + GLOSSARY). Mọi con số kèm ngày đo. Số từ nguồn thứ cấp ghi rõ là nguồn thứ cấp.
- **Lưu ý về thuật ngữ "custom skill":** trong file này, mỗi lần dùng cụm "custom skill" đều hiểu theo nghĩa cơ chế nội bộ của VM này (file `SKILL.md` + `skill.yaml` trong `~/workspace/custom-skills/`, do user/Muse viết thêm để agent đọc và làm theo), không phải tính năng cài đặt chính thức của Meta — theo GLOSSARY (mâu thuẫn thuật ngữ "custom skill", ĐÃ CHỐT theo D-Q1 ngày 2026-12-06 12:18).

## 2.1 Muse Secure VM + Sentinel

**Muse Secure VM** (máy ảo bảo mật Muse) — theo GLOSSARY, đây là cách gọi của Meta cho VM Linux riêng của mỗi user trên cloud: có browser, file system, terminal và storage riêng; agent và credentials của connector sống trong đó, tách biệt với agent của user khác (NGUỒN-THỨ-CẤP — B §7, ngày 2026-12-06).

Cụ thể, mô tả thứ cấp về app (nhiều nguồn khớp nhau, không phải platform docs) ghi: mỗi user có một Muse Secure VM — máy tính Linux riêng trên cloud, có browser, file system, terminal và storage riêng; agent và credentials của connector sống trong đó, tách biệt với agent của user khác (NGUỒN-THỨ-CẤP — B §7, các nguồn: techsifted.com, myclaw.ai, aiagentslist.io, ngày 2026-12-06). **Chưa có nguồn chính thức trong `~/docs/` cho khẳng định này** — trong `~/docs/` không có file nào mô tả Muse Secure VM; platform docs cũng không đề cập VM (B §7).

**Sentinel** — theo GLOSSARY, là agent riêng chạy cùng VM nhưng tách biệt ở tầng hệ thống, phải duyệt mọi traffic ra internet của Muse ("không có gì được ra internet nếu Sentinel chưa duyệt"). Nguồn: bài ra mắt 2026-09-08, qua C §6 #1 (ngày 2026-12-06); tài liệu tutor không nhắc tới Sentinel ở đâu (C §6 #1). Mô tả thứ cấp trong B §7 khớp: Sentinel là agent riêng chạy cùng máy nhưng tách biệt ở tầng hệ thống, phải duyệt mọi traffic ra internet của Muse (NGUỒN-THỨ-CẤP — B §7, ngày 2026-12-06). Credentials nằm ngoài runtime của agent (surrogate token) — cùng nguồn thứ cấp B §7.

**Confidential VM** (VM mã hóa, Meta không đọc được dữ liệu VM) — được mô tả là chỉ đang thử nghiệm với nhóm nhỏ tester đáng tin cậy (NGUỒN-THỨ-CẤP, CHƯA XÁC MINH độc lập — B §7, ngày 2026-12-06). Không dùng khẳng định này như FACT.

Ý nghĩa bảo mật (ghi theo nguồn, không suy diễn thêm): sự tách biệt giữa các user ở tầng VM, và mọi traffic ra internet phải qua Sentinel duyệt — chi tiết cơ chế bên trong của Sentinel CHƯA XÁC MINH (không nguồn nào trong A/B/C/E mô tả cơ chế kỹ thuật của Sentinel; xem mục CHƯA XÁC MINH cuối file).

## 2.2 Số đo hạ tầng VM này (đo 2026-12-06)

FACT — đo bằng lệnh thật trong lượt A, ngày 2026-12-06 (A §0 + A §6, lệnh `df -h`, `free -h`, `du -sh`):

| Hạng mục | Số đo 2026-12-06 | Lệnh / nguồn |
|---|---|---|
| Disk (`/dev/mapper/rv`, mount `/home/hatch`) | 150G total, 55G used, 96G free (37%) | `df -h` (A §6) |
| `~/workspace` | 70G (`du -sh`, chạy 22 giây) | `du -sh ~/workspace` (A §6) |
| `~/workspace/tools` | 11G | `du -sh ~/workspace/tools` (A §6) |
| RAM | 7,7Gi total; 3,4Gi used; 602Mi free; 4,3Gi available; swap 1,0Gi (374Mi used) | `free -h` (A §6) |
| Overlay `/` | 7,5G total, 111M used, 7,4G free (2%) | `df -h` (A §6) |

RAM available dao động theo tải — đo lại trước khi render nặng (FACT, A §6: lúc đo 2026-12-02 available chỉ 2,1Gi; lúc đo 2026-12-06 là 4,3Gi).

Lịch sử số đo (FACT, đối chiếu 3 thời điểm — C §0.2 cho 2 thời điểm đầu, A §0/§6 cho thời điểm 2026-12-06):

| Hạng mục | 2026-11-07 (tutor) | 2026-12-02 (snapshot `~/workspace/AGENTS.md` ~07:15) | 2026-12-06 (lượt A) |
|---|---|---|---|
| Disk đã dùng (`/home/hatch`, 150G total) | 13G (trống 137G, 9%) | 51G (trống 99G, 34%) | 55G (trống 96G, 37%) |
| `~/workspace` (`du`) | 13G | 64G (66.647.442.748 byte) | 70G |

Nguyên nhân tăng disk 13G → 51G → 55G là CHƯA XÁC MINH (C CHƯA XÁC MINH #5, ngày 2026-12-06). Lưu ý về cách đo: `~/workspace` ngày 2026-12-06 trong lượt C chưa đo được (lệnh `du` dừng giữa chừng — C §0.2, C CHƯA XÁC MINH #5); số 70G lấy từ lượt A, đo được bằng `du -sh` chạy 22 giây (A §6). Tương tự, dung lượng `~/workspace/tools/` ngày 2026-12-06 trong lượt C cũng CHƯA ĐO (C §0.2); số 11G lấy từ lượt A (A §6).

## 2.3 Filesystem: bền vững vs ephemeral

FACT — đo ngày 2026-12-06 (A §6):

- `~/workspace` (`/home/hatch/workspace`) là bền vững, qua thay VM (A §6). Đây là nơi duy nhất giữ file làm việc, trí nhớ và file user tải lên một cách bền vững.
- `/tmp` là ephemeral (lúc đo có 7 mục — A §6). Không giữ bản duy nhất của bất cứ thứ gì ở `/tmp` (quy tắc R5 trong `~/AGENTS.md`: `/tmp` từng bị wipe giữa chừng ngày 2026-11-24).
- `/workspace` KHÔNG tồn tại — kiểm bằng `ls -d /workspace`, ngày 2026-12-06 (A §6). Không tạo hay dùng đường dẫn này. (Trong lượt C, `/workspace` cũng ghi là vẫn không tồn tại theo xác minh 2026-11-07, nhưng lượt C chưa đo lại ngày 2026-12-06 — C §2; số liệu ở đây lấy từ lượt A đã đo.)

Hệ quả thực hành (theo `~/workspace/musAI/AGENTS.md`): kiểm tra đường dẫn bằng lệnh thật (`ls -la <path>`) trước khi dùng, không giả định nó còn sau thay VM; workspace này sống ở `~/workspace/musAI` = `/home/hatch/workspace/musAI`.

## 2.4 Tools trên VM

### 2.4.1 `~/workspace/tools/bin/` — 16 mục (FACT, `ls -la` ngày 2026-12-06 — A §5.1)

Bảng dưới đây ghi đúng như A §5.1: version chỉ ghi khi đã đo bằng lệnh riêng từng tool (với `timeout 10s`); chỗ nào không chạy được binary thì ghi rõ, không bịa version.

| # | Mục | Loại | Version kiểm chứng 2026-12-06 |
|---|---|---|---|
| 1 | `apps-script-engine` | symlink → `~/workspace/tools/apps-script-engine/node_modules/.bin/apps-script-engine` | CHƯA CHẠY binary trong lượt này — tool không có `--help`/`--version`, chạy bare (kể cả kèm flag) sẽ scaffold ngay. Version 2.0.0 lấy từ file đã cài (`node_modules/apps-script-engine/package.json`); nguồn `~/TOOLS.md` cũng ghi 2.0.0, verify 2026-11-20 |
| 2 | `astryx` | wrapper shell → `@astryxdesign/cli` | 0.7.16 (`astryx --version`) |
| 3 | `clasp` | symlink → `~/workspace/tools/clasp/node_modules/.bin/clasp` | 3.4.1 (`clasp --version`) |
| 4 | `craft-anything-cli` | symlink → `~/.cargo/bin/craft-anything-cli` | 0.4.0 (`--version`) |
| 5 | `faster-whisper` | wrapper shell (Python) | `--version` trả `Python 3.12.3` — đó là version Python, không phải version của faster-whisper; version tool CHƯA XÁC MINH |
| 6 | `fb-cft` | script khôi phục wrapper Chrome cho `fb` | KHÔNG CHẠY trong lượt này (script chạm tới `/usr/bin/google-chrome`; không đo version bằng cách chạy nó) |
| 7 | `gcloud` | symlink → `~/workspace/tools/gcloud/google-cloud-sdk/bin/gcloud` | Google Cloud SDK 594.0.1 (`gcloud --version`) |
| 8 | `gitleaks` | symlink → `~/workspace/tools/gitleaks/gitleaks` | 8.30.1 (`--version`) |
| 9 | `go` | symlink → `~/workspace/tools/go/bin/go` | go1.27.4 linux/amd64 (`go version`; `--version` không hỗ trợ) |
| 10 | `gofmt` | symlink → `~/workspace/tools/go/bin/gofmt` | Chưa chạy version riêng (cùng bộ Go 1.27.4) |
| 11 | `ocr` | symlink → `../open-code-review/v1.14.6/opencodereview-linux-amd64` | v1.14.6 (9791d18c), build 2026-12-01T06:01:37Z (`ocr version`) |
| 12 | `openmontage` | wrapper shell (Python) | Như faster-whisper: `--version` trả `Python 3.12.3`, version tool CHƯA XÁC MINH |
| 13 | `piper` | wrapper shell → venv piper | `--version` in ra usage (không có version riêng); version CHƯA XÁC MINH |
| 14 | `sepay` | binary thật (14.278.816 byte) | 0.1.9 (8a9e400, 2026-11-17) (`sepay --version`) |
| 15 | `ts-connect.py` | script Python | Chưa kiểm chứng version |
| 16 | `yt-dlp` | binary (3.073.120 byte) | 2026.11.23 (`--version`) |

Số mục 12 trong `~/workspace/AGENTS.md` (snapshot 2026-12-02) nay là 16. Giải thích bằng thời gian sửa thư mục chỉ là SUY LUẬN (A §5.1): `gcloud` và `gitleaks` (02/12), `go` và `gofmt` (03/12) là 4 mục thêm vào — khớp +4; chưa có danh sách 12 mục ngày 02/12 để đối chiếu từng tên (A CHƯA XÁC MINH #8).

### 2.4.2 Tool đã biết khác (chỉ ghi khi kiểm chứng được — A §5.2)

| Tool | Vị trí | Version kiểm chứng 2026-12-06 |
|---|---|---|
| `zmp-cli` | `~/workspace/tools/zmp-cli/node_modules/.bin/zmp` (KHÔNG gọi `npx zmp`) | 4.0.7 (đọc từ `node_modules/zmp-cli/package.json`; `zmp --version` in banner, không lấy được số version từ output đó) |
| `fb` | `~/.local/bin/fb` | 0.1.5 (`fb --version`) |
| Connector CLI | `/opt/hatch/bin/` | 257 mục (chỉ đếm bằng `ls \| wc -l`; không liệt kê từng cái trong lượt này) |

### 2.4.3 Sự cố trong lúc đo version — ghi rõ, không giấu (FACT, A §5.1)

Lần chạy version đầu tiên dùng vòng lặp chạy `--version`/`version` cho MỌI mục trong `bin/` đã bị treo và phải kill. Vòng lặp đó đã kịp chạy `apps-script-engine --version`, và vì tool này scaffold ngay cả khi kèm flag nên nó đã tạo thư mục `~/apps-script-project` lúc 11:25 +07 ngày 2026-12-06. Thư mục này là scaffold do chính lượt đo này vô tình tạo ra, không phải dữ liệu của user — đã dọn bằng trash (recoverable, trash_id `20261206-042941-bedec0c2649e4196b462bcb69d4f4cdd`, hết hạn 2027-01-05) và đã kiểm chứng `~/apps-script-project` không còn tồn tại sau khi dọn. Các version trong bảng trên đều đo lại riêng từng tool với `timeout 10s`, trừ `apps-script-engine` và `fb-cft` (không chạy binary, ghi rõ ở trên). Nguyên nhân treo của vòng lặp đầu chưa xác minh được chắc chắn (khả năng cao là `apps-script-engine` chờ scaffold / `fb-cft` chạm Chrome) — A CHƯA XÁC MINH #9.

Bài học ghi lại từ sự cố này (SUY LUẬN từ A §5.1, chưa thành quy tắc chính thức): không chạy vòng lặp version mù cho cả thư mục `bin/`; đo từng tool riêng với timeout, và không bao giờ chạy bare `apps-script-engine` (kể cả kèm `--version`).

## 2.5 Browser: Muse for Chrome (quy tắc R1)

### 2.5.1 Quy tắc R1 (FACT — `~/AGENTS.md` R1, đọc lại trong A §6)

Muse for Chrome trước cho mọi việc cần browser, kể cả khi user nhắn từ mobile; không dùng cloud browser hay VM live browser trừ khi Chrome đó không có. Đây là quy tắc đã đọc, không phải kết quả đo bằng lệnh trong lượt A (A §6 ghi rõ như vậy).

### 2.5.2 Version trình duyệt + đăng nhập `fb` — CHƯA ĐO lại ngày 2026-12-06

Version Muse Browser, wrapper `/usr/bin/google-chrome`, đăng nhập `fb`: CHƯA ĐO lại ngày 2026-12-06 (C CHƯA XÁC MINH #6, ngày 2026-12-06). Số liệu gần nhất còn lại là từ tài liệu tutor, đo ngày 2026-11-07: trình duyệt hệ thống Muse Browser là 155.0.8059.91 (tăng bản vá nhỏ so với 155.0.8059.80 ngày 2026-10-30) — đối chiếu trực tiếp trong tài liệu tutor (dòng 454 và dòng 587). Cùng lần đo 2026-11-07 đó: `/usr/bin/google-chrome` hiện tồn tại (116 byte); binary `fb` vẫn 0.1.5; lệnh `fb-cft status` trả về "browser ok, tabs idle=0" và "not logged in to Facebook" (tài liệu tutor, dòng 587). Các số này đã hơn một tháng tuổi tính tới ngày 2026-12-06 — đếm/đo lại trước khi trích dẫn sang ngày khác.

### 2.5.3 Sự cố platform.muse.ai bị chặn (FACT — diễn biến ngày 2026-12-06, B lượt 1 + E)

Ngày 2026-12-06, trang `https://platform.muse.ai/docs` bị chặn trên Muse for Chrome (B lượt 1, 11:24–12:09 +07):

- 3 tab t1/t2/t3 đều chỉ hiện trang lỗi của Chrome, không hiện trang docs. Tiêu đề trang: "platform.muse.ai is blocked"; nội dung: "This page has been blocked by an extension" / "Try disabling your extensions"; mã lỗi ERR_BLOCKED_BY_CLIENT; URL hiện trong browser: `chrome-error://chromewebdata/`. Load lại (t1) và điều hướng lại (t2) đều cho kết quả chặn giống hệt. Không sidebar, không navigation, không nội dung docs nào từng hiện lên (B lượt 1).
- Đây là chặn bởi extension / chính sách của browser này, KHÔNG phải tường đăng nhập, paywall hay CAPTCHA (B lượt 1). Browser task đã không đăng nhập, không trả tiền, không đổi setting, không dùng proxy / reader / cache / mirror (B lượt 1).
- Cập nhật 11:46 +07 (ảnh chụp từ user): `chrome://policy` ghi "No policies set" ở cả 3 mục (Chrome Policies, Policy Precedence, Extension Install Policies) — loại trừ giả thuyết chặn bởi policy tổ chức (B lượt 1). Extension Muse version 2.1.30, mục Site access liệt kê 6 site (`https://agent.meta.ai/*`, `https://hatch.club/*`, `https://hatch.ecto1.ai/*`, `https://hatch.meta.ai/*`, `https://muse.ai/*`, `https://production.museai.com/*`) — KHÔNG có `platform.muse.ai` — và các toggle từng site trong ảnh đều đang tắt (B lượt 1; khớp E §2).
- Cập nhật 12:00 +07 — test Ẩn danh PASS (ảnh chụp từ user): user mở `platform.muse.ai/docs` trong cửa sổ Ẩn danh thì trang MỞ ĐƯỢC, hiển thị đầy đủ nội dung "Muse — Connector Guidelines" (B lượt 1). Kết luận tại thời điểm đó: đúng là một extension ở chế độ thường chặn trang này; không phải lỗi mạng/DNS, không phải policy (B lượt 1).
- 12:01–12:02 +07: task browser không với tới được cửa sổ Ẩn danh của user (tab thường vẫn bị chặn ở t4, t5; Ctrl+Shift+N không hiện cửa sổ mới; không chuyển được sang cửa sổ Ẩn danh) (B lượt 1).
- 12:09 +07: user đổi hướng — "tự dùng websearch tìm hiểu museAI docs" — đường browser đóng 12:09 theo quyết định user, chuyển sang web search (B lượt 1). Lượt 2 (web search, 12:10 +07) cũng không đọc trọn vẹn được trang nào của platform.muse.ai bằng `browser.open` (lỗi `control_plane_destination_blocked` lúc 12:10, không thử lại — B lượt 2).

### 2.5.4 Kết luận của nghiên cứu E: extension Muse KHÔNG PHẢI thủ phạm trực tiếp (SUY LUẬN, khả năng cao nhất — E §4)

Nghiên cứu E (ngày 2026-12-06) đọc bản public của extension Muse trên Chrome Web Store (mirror, crawl 2026-12-06 04:51 UTC) vì manifest thật trên máy user KHÔNG đọc được qua MuseLink (403 ở cả list và read đối với `~/.config/google-chrome` — E §0):

- FACT (E §2): version trên Store lúc tra cứu là 2.1.41, cập nhật 2026-12-05; bản user đang cài là 2.1.30 — cũ hơn Store 1 version. `host_permissions` khai báo ở cả hai bản đều là 6 site trên — KHÔNG có `platform.muse.ai`, ngay cả ở bản mới nhất 2.1.41. Vì vậy không có toggle nào để bật cho domain này, và không có cách nào trong giao diện Chrome để thêm nó vào danh sách "automatically allow" của extension Muse (E §4).
- FACT (E §3, nguồn công khai về cơ chế Chrome MV3): một DNR rule (declarativeNetRequest) chỉ có tác dụng khi extension có host permission bao phủ site đó — "Without it the rule is a silent no-op" (không có host permission thì rule chặn lặng lẽ không có tác dụng, trang vẫn load bình thường).
- SUY LUẬN (E §4, khả năng cao nhất): extension Muse KHÔNG PHẢI là thủ phạm chặn trực tiếp — vì để một DNR rule chặn được `platform.muse.ai`, extension phải có host permission bao phủ site đó, mà nó không có. Quyền "Block or redirect network requests" trong manifest chỉ là khả năng khai báo, không phải bằng chứng nó chặn domain này.
- Thủ phạm cụ thể là extension nào thì vẫn CHƯA XÁC MINH (E §4 + E CHƯA XÁC MINH): thủ phạm khả năng cao hơn là một extension khác trên Chrome của user (chặn quảng cáo / bảo mật / VPN / bảo mật doanh nghiệp) có filter rule khớp URL platform.muse.ai — nhưng danh sách extension đầy đủ của user chưa từng được xem, nên chưa xác định được. Banner trên cửa sổ Ẩn danh vẫn hiện `"Muse from Meta" started debugging this browser` mà trang vẫn mở được — củng cố kết luận extension Muse không phải thủ phạm chặn trực tiếp (B lượt 1, cập nhật 12:00).
- Điểm khác biệt cốt lõi với tiền lệ 2026-12-01 (E §4): lần đó domain agent.meta.ai ĐÃ CÓ trong danh sách, chỉ bị toggle tắt — bật toggle là xong. Lần này platform.muse.ai KHÔNG CÓ trong danh sách nên không có toggle để bật; cách sửa của lần trước không áp dụng được.

Các cách xử lý đã đề xuất trong E §5–§6 (tắt từng extension để tìm thủ phạm, bấm icon extension Muse trên tab docs, cập nhật lên 2.1.41, gửi phản hồi cho Meta, load unpacked bản sửa manifest, đọc docs bằng đường khác) là ĐỀ XUẤT, không phải hành động đã thực hiện — không cách nào trong số đó được thực hiện trong lượt E, và cách 5 (load unpacked) được E đánh giá là rủi ro cao, bắt buộc phê duyệt riêng nêu rõ cách này trước khi làm.

## 2.6 Hạ tầng mạng / thiết bị ngoài VM — THIẾU, ghi rõ giới hạn

Ngắn, ghi giới hạn (theo outline §2.6, đã duyệt): spec v1 chỉ ghi nhận sự thiếu này, KHÔNG viết chi tiết hạ tầng Tailscale / bvpt vì chưa có lượt nghiên cứu riêng trong phạm vi đã duyệt.

Những gì đã biết (FACT, nguồn có sẵn):

- Tài liệu tutor chỉ nhắc Tailscale ở mức connector nhóm 8; không mô tả node bvpt, ComfyUI, MiniMax (C §6 #8, ngày 2026-12-06).
- bvpt03 từng mất SSH buổi sáng 2026-11-06, reboot ~13:58, ComfyUI khởi động lại thủ công 14:31; ngày 2026-11-07 node phản hồi được trở lại (39 tools) — đối chiếu trực tiếp trong tài liệu tutor (dòng 652–655). ComfyUI 0.44.0 trên bvpt03, qua custom connector `custom.comfyui-bvpt03` (tài liệu tutor, dòng 505).
- Nghiên cứu A §4c / C-diff §2 là nơi trỏ về cho phần hạ tầng này (outline §2.6).

Trạng thái: CHƯA XÁC MINH (cần lượt nghiên cứu riêng nếu user muốn — outline §2.6). Không suy diễn thêm về cấu trúc tailnet, node bvpt, hay trạng thái hiện tại của bvpt03 / ComfyUI / MiniMax — trạng thái hiện tại của các node này ngày 2026-12-06 không nằm trong phạm vi đo của lượt A/B/C/E.

---

## CHƯA XÁC MINH (nhóm 02 — tổng hợp từ A/B/C/E, ngày 2026-12-06)

1. **Muse Secure VM / Sentinel / Confidential VM ở mức nguồn chính thức:** chưa có nguồn chính thức trong `~/docs/` cho Muse Secure VM; mô tả Secure VM + Sentinel chỉ có ở nguồn thứ cấp (B §7: techsifted, myclaw.ai, aiagentslist.io). Confidential VM chỉ đang thử nghiệm với nhóm nhỏ tester — CHƯA XÁC MINH độc lập (B §7). Cơ chế kỹ thuật bên trong của Sentinel (duyệt traffic ra sao, chặn/lọc theo quy tắc nào) CHƯA XÁC MINH — không nguồn nào trong A/B/C/E mô tả.
2. **Nguyên nhân tăng disk** 13G (2026-11-07) → 51G (2026-12-02) → 55G (2026-12-06) (C CHƯA XÁC MINH #5). Dung lượng `~/workspace/ideas/` ngày 2026-12-06 cũng chưa đo (cùng mục C #5).
3. **Version tool chưa đo được trong `~/workspace/tools/bin/`:** faster-whisper, openmontage, piper (trả version Python/usage, không phải version tool); apps-script-engine (không chạy binary vì scaffold ngay — version 2.0.0 chỉ lấy từ `package.json`); fb-cft (không chạy); gofmt và `ts-connect.py` (chưa chạy version riêng) (A §5.1, A CHƯA XÁC MINH #9).
4. **Sự cố vòng lặp đo version bị treo:** nguyên nhân chưa xác minh chắc chắn (khả năng cao là `apps-script-engine` chờ scaffold / `fb-cft` chạm Chrome) (A CHƯA XÁC MINH #9). Scaffold vô tình tạo đã dọn bằng trash (xem §2.4.3).
5. **Tools/bin 12 → 16 mục:** giải thích bằng mtime (gcloud, gitleaks 02/12; go, gofmt 03/12) chỉ là SUY LUẬN; chưa có danh sách 12 mục ngày 02/12 để đối chiếu từng tên (A CHƯA XÁC MINH #8).
6. **Version Muse Browser, wrapper `/usr/bin/google-chrome`, đăng nhập `fb` ngày 2026-12-06:** CHƯA ĐO lại (C CHƯA XÁC MINH #6). Số gần nhất là tutor đo 2026-11-07: Muse Browser 155.0.8059.91; `fb` 0.1.5, "not logged in to Facebook" (xem §2.5.2).
7. **Extension cụ thể nào đã chặn platform.muse.ai:** CHƯA XÁC MINH (E §4 + E CHƯA XÁC MINH). Danh sách extension đầy đủ trên Chrome của user chưa từng được xem; nội dung thật của `manifest.json` trên máy user chưa đọc được (403 qua MuseLink — E §0); file Preferences của profile Chrome thật có setting nào liên quan không cũng chưa đọc được (nằm trong thư mục bị 403 — E CHƯA XÁC MINH). Cơ chế chính xác khiến điều hướng tới platform.muse.ai sinh ERR_BLOCKED_BY_CLIENT trong tab do extension Muse quản lý cũng chưa được kiểm chứng bằng test Ẩn danh (giả thuyết yếu ở E §4).
8. **Meta có kế hoạch thêm platform.muse.ai vào `host_permissions` của extension Muse ở bản sau không; kênh gửi phản hồi / yêu cầu chính thức tới Meta là kênh nào:** CHƯA XÁC MINH (E CHƯA XÁC MINH).
9. **Hạ tầng mạng / thiết bị ngoài VM (Tailscale, node bvpt, ComfyUI, MiniMax):** CHƯA XÁC MINH — cần lượt nghiên cứu riêng nếu user muốn (outline §2.6; C §6 #8). Trạng thái hiện tại ngày 2026-12-06 của bvpt03 / ComfyUI / MiniMax không nằm trong phạm vi đo của lượt A/B/C/E.
10. **Số đo trong file này chỉ có giá trị tại ngày đo 2026-12-06:** đếm/đo lại trước khi trích dẫn sang ngày khác (quy tắc của `~/workspace/musAI/AGENTS.md` + GLOSSARY §F: không dùng số snapshot cũ như số hiện tại).

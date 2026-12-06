# Kiểm kê workspace `~/workspace/musAI/` — chuẩn bị push lên `timaivn/muse-ai-cowork`

- **Chủ đề:** kiểm kê toàn bộ file trong workspace musAI để push lên repo GitHub riêng tư `timaivn/muse-ai-cowork`.
- **Ngày kiểm kê:** 2026-12-06 22:40–22:45 +07 (đo bằng lệnh thật: `find`, `wc -l`, `wc -c`, `grep`).
- **Phạm vi:** CHỈ kiểm kê. Không tạo repo, không push, không sửa file nào khác, không liên hệ ai. Repo đang được tạo riêng qua trình duyệt (không thuộc lượt này).
- **Lưu ý đếm:** tổng 53 file đo được TRƯỚC khi viết file này; file kiểm kê này là file thứ 54 trong `nghien-cuu/2026-12-06-co-work/` (xem §1).

## 1. Tổng quan

| Chỉ số | Giá trị |
|---|---|
| Tổng số file (trước khi viết file này) | **53 file** |
| Tổng số dòng | **6.008 dòng** |
| Tổng dung lượng file | **906.485 byte (~0,86 MB)** |
| Định dạng | **100% Markdown (.md)** — không có ảnh, zip, binary hay file code nào |
| File ẩn / thư mục rỗng | 0 / 0 |
| Code (package.json, .js/.ts/.py/.json/.html/.css/.sh/.yaml) | **Không có** — workspace này chỉ chứa tài liệu |

| Nhóm | File | Dòng | Byte |
|---|---|---|---|
| Root (README/AGENTS/CONTEXT/CONTEXT-MAP/GLOSSARY/CLAUDE) | 6 | 324 | 38.879 |
| `docs/adr/` | 1 | 48 | 2.629 |
| `kien-thuc-chung/` (10 nhóm + README tổng) | 21 | 2.019 | 310.516 |
| `nghien-cuu/` (log A–E, outline, co-work) | 25 | 3.617 | 554.461 |
| **Tổng** | **53** | **6.008** | **906.485** |

## 2. Bảng liệt kê đầy đủ (đường dẫn tương đối từ `~/workspace/musAI/`)

### 2.1 Root — 6 file, 324 dòng, 38.879 byte

| File | Dòng | Byte |
|---|---|---|
| `AGENTS.md` | 76 | 9.851 |
| `CLAUDE.md` | 17 | 892 |
| `CONTEXT-MAP.md` | 45 | 3.558 |
| `CONTEXT.md` | 48 | 7.033 |
| `GLOSSARY.md` | 62 | 10.199 |
| `README.md` | 76 | 7.346 |

### 2.2 `docs/adr/` — 1 file, 48 dòng, 2.629 byte

| File | Dòng | Byte |
|---|---|---|
| `docs/adr/0001-cau-truc-workspace-musai.md` | 48 | 2.629 |

### 2.3 `kien-thuc-chung/` — 21 file, 2.019 dòng, 310.516 byte

Spec v1 (đã duyệt 2026-12-06 17:22 +07): 10 file `2026-12-06-spec-day-du.md`, tổng **1.549 dòng**.

| File | Dòng | Byte |
|---|---|---|
| `kien-thuc-chung/README.md` | 27 | 2.654 |
| `kien-thuc-chung/01-tong-quan-san-pham/2026-12-06-spec-day-du.md` | 151 | 24.610 |
| `kien-thuc-chung/01-tong-quan-san-pham/README.md` | 41 | 2.799 |
| `kien-thuc-chung/02-kien-truc-vm-ha-tang/2026-12-06-spec-day-du.md` | 160 | 24.880 |
| `kien-thuc-chung/02-kien-truc-vm-ha-tang/README.md` | 34 | 3.495 |
| `kien-thuc-chung/03-agent-tri-nho-dinh-danh/2026-12-06-spec-day-du.md` | 166 | 25.629 |
| `kien-thuc-chung/03-agent-tri-nho-dinh-danh/README.md` | 51 | 3.069 |
| `kien-thuc-chung/04-skills-playbook/2026-12-06-spec-day-du.md` | 164 | 27.309 |
| `kien-thuc-chung/04-skills-playbook/README.md` | 49 | 3.015 |
| `kien-thuc-chung/05-connectors-ket-noi-ngoai/2026-12-06-spec-day-du.md` | 187 | 40.332 |
| `kien-thuc-chung/05-connectors-ket-noi-ngoai/README.md` | 56 | 3.532 |
| `kien-thuc-chung/06-tu-dong-hoa-cron-hooks-subagent/2026-12-06-spec-day-du.md` | 134 | 19.465 |
| `kien-thuc-chung/06-tu-dong-hoa-cron-hooks-subagent/README.md` | 54 | 3.124 |
| `kien-thuc-chung/07-nghiep-vu-nguoi-dung-use-cases/2026-12-06-spec-day-du.md` | 151 | 18.495 |
| `kien-thuc-chung/07-nghiep-vu-nguoi-dung-use-cases/README.md` | 30 | 2.739 |
| `kien-thuc-chung/08-mo-hinh-kinh-doanh-saas/2026-12-06-spec-day-du.md` | 117 | 18.127 |
| `kien-thuc-chung/08-mo-hinh-kinh-doanh-saas/README.md` | 51 | 3.166 |
| `kien-thuc-chung/09-bao-mat-quyen-rieng-tu-phe-duyet/2026-12-06-spec-day-du.md` | 105 | 22.053 |
| `kien-thuc-chung/09-bao-mat-quyen-rieng-tu-phe-duyet/README.md` | 56 | 3.621 |
| `kien-thuc-chung/10-van-hanh-kiem-chung-chat-luong/2026-12-06-spec-day-du.md` | 214 | 55.687 |
| `kien-thuc-chung/10-van-hanh-kiem-chung-chat-luong/README.md` | 21 | 2.715 |

### 2.4 `nghien-cuu/` — 25 file, 3.617 dòng, 554.461 byte

**Log nghiên cứu A–E + outline (9 file):**

| File | Dòng | Byte |
|---|---|---|
| `nghien-cuu/README.md` | 20 | 1.057 |
| `nghien-cuu/2026-12-06-khoi-tao-workspace.md` | 16 | 1.760 |
| `nghien-cuu/2026-12-06-A-kiem-ke-vm.md` | 682 | 142.176 |
| `nghien-cuu/2026-12-06-B-platform-muse-ai-docs.md` | 221 | 40.476 |
| `nghien-cuu/2026-12-06-C-docs-noi-bo-va-tutor-diff.md` | 639 | 51.206 |
| `nghien-cuu/2026-12-06-D-muse-mail-mailbox.md` | 118 | 16.456 |
| `nghien-cuu/2026-12-06-E-chrome-extension-timaivn.md` | 101 | 17.339 |
| `nghien-cuu/2026-12-06-spec-outline.md` | 171 | 62.116 |
| `nghien-cuu/2026-12-06-spec-day-du.md` | 21 | 8.742 |

**Co-work (16 file, 1.628 dòng, 213.133 byte):**

| File | Dòng | Byte |
|---|---|---|
| `nghien-cuu/2026-12-06-co-work/README.md` | 48 | 6.184 |
| `nghien-cuu/2026-12-06-co-work/01-muse-app-ban-chat.md` | 124 | 11.215 |
| `nghien-cuu/2026-12-06-co-work/02-kien-truc-co-work.md` | 108 | 8.945 |
| `nghien-cuu/2026-12-06-co-work/03-telegram-va-kenh-ung-dung.md` | 55 | 5.611 |
| `nghien-cuu/2026-12-06-co-work/04-workspace-chung.md` | 96 | 8.990 |
| `nghien-cuu/2026-12-06-co-work/05-connector-va-skills.md` | 87 | 6.440 |
| `nghien-cuu/2026-12-06-co-work/06-bao-mat-phan-quyen.md` | 72 | 7.635 |
| `nghien-cuu/2026-12-06-co-work/07-lo-trinh-pilot.md` | 81 | 6.372 |
| `nghien-cuu/2026-12-06-co-work/2026-12-06-danh-gia-kien-truc-co-work.md` | 165 | 35.064 |
| `nghien-cuu/2026-12-06-co-work/2026-12-06-ke-hoach-trien-khai-co-work.md` | 216 | 36.904 |
| `nghien-cuu/2026-12-06-co-work/2026-12-06-p0-2-ket-qua-test.md` | 71 | 7.003 |
| `nghien-cuu/2026-12-06-co-work/2026-12-06-p0-3-p0-4-ket-qua.md` | 75 | 9.000 |
| `nghien-cuu/2026-12-06-co-work/2026-12-06-p0-5-ket-qua.md` | 66 | 7.268 |
| `nghien-cuu/2026-12-06-co-work/2026-12-06-p0-5-rebuild-ybaohiem-ket-qua.md` | 73 | 11.123 |
| `nghien-cuu/2026-12-06-co-work/2026-12-06-p0-6-ket-qua.md` | 246 | 41.199 |
| `nghien-cuu/2026-12-06-co-work/2026-12-06-p0-7-tong-hop-p0-1-p0-6.md` | 45 | 4.180 |

Lưu ý: 7 file `01-*.md` … `07-*.md` trong thư mục co-work là **tài liệu gốc do user cung cấp** (giải nén từ `Archive-250205d8.zip`, giữ nguyên tên file) — không sửa nội dung các file này.

## 3. Soát secret / PII (grep toàn workspace, 2026-12-06 22:40–22:45 +07)

### 3.1 Kết luận: KHÔNG có secret thật nào

| Mẫu soát | Kết quả |
|---|---|
| Private key (`BEGIN … PRIVATE KEY` / RSA / OPENSSH) | **0** |
| Bearer token / API key / password / client_secret có giá trị (`key: "…"`, `ghp_…`, `sk-…`, `hsurr:…`, `AKIA…`, `xox…`) | **0** — không có giá trị nào dạng này |
| Token gán giá trị (`token: "…"`) | **0** |
| Chuỗi base64/hex dài đáng ngờ (≥40 ký tự, chuỗi hex 64 ký tự, chuỗi trích dẫn ≥32 ký tự) | **0** — các chuỗi dài tìm được đều là đường dẫn file `~/workspace/…` hoặc URL công khai |
| Số điện thoại (dạng `0xxxxxxxxx`, `+84…`, dạng có khoảng trắng/gạch) | **0** |
| CCCD (12 chữ số liên tiếp) | **0** |

131 dòng chứa từ "token" và các dòng chứa từ "password"/"secret" đều là **nhắc tới khái niệm** (quy tắc R3 "không ghi secret vào file", Secure Vault, surrogate token, quota token, ngày hết hạn PAT, "Meta nói Muse không thấy password") — không dòng nào chứa giá trị thật. Không phát hiện giá trị nghi ngờ nào, nên không có mục "CÓ GIÁ TRỊ NGHI NGỜ".

### 3.2 Email — chỉ 3 địa chỉ, đều là của user hoặc đề xuất cho user

| Địa chỉ | Số lần | Ghi chú |
|---|---|---|
| Email Gmail chính của user (14 lần) | 14 | Xuất hiện trong các file kết quả P0-2/P0-5/P0-6/P0-7 + kế hoạch — là email tài khoản founder/Drive, bình thường |
| Email Gmail thứ hai của user (9 lần) | 9 | Tài khoản nhận rebuild board P0-5 (20:06), bình thường |
| Địa chỉ Muse Mail đề xuất (6 lần) | 6 | Địa chỉ `@muse.ai` user đã chọn (file D + spec); mailbox **chưa tạo** (bị chặn eligibility), chỉ là đề xuất đã duyệt — không phải mailbox đang hoạt động |

Không có email của người khác. Lưu ý cho repo: repo riêng tư thì giữ nguyên được; nếu sau này chuyển sang công khai thì cần cân nhắc gỡ/che 2 email Gmail của user.

### 3.3 Định danh không phải secret (ghi nhận để khỏi nhầm khi rà lại)

Các giá trị sau xuất hiện trong file nhưng **không phải secret** (định danh công khai hoặc nội bộ, không dùng để xác thực):

- ID file/thư mục Google Drive trong các link ở file kết quả P0-5 (kèm mã tài khoản Google `ouid` trong URL) — định danh file của user, không phải credential.
- ID extension Chrome công khai của Muse trên Store (file E).
- Mã trash (UUID) của thư mục scaffold vô tình tạo ngày 2026-12-06 (spec nhóm 02) — định danh thùng rác, không phải secret.
- Tên host Cloud Run công khai của connector Byadsco Meta Ads (file A).
- 2 dòng khớp giả do tên file cron `heartbeat__interval@30m.md` (file A dòng 656, spec nhóm 06 dòng 116) — không phải email.

## 4. Đề xuất cấu trúc repo

### 4.1 Mirror nguyên cây `~/workspace/musAI/` làm root repo

```
timaivn/muse-ai-cowork/            (repo riêng tư)
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── CONTEXT.md
├── CONTEXT-MAP.md
├── GLOSSARY.md
├── .gitignore                     (mới — xem §4.2)
├── docs/
│   └── adr/
│       └── 0001-cau-truc-workspace-musai.md
├── kien-thuc-chung/
│   ├── README.md
│   ├── 01-tong-quan-san-pham/ … 10-van-hanh-kiem-chung-chat-luong/
│   │   ├── README.md
│   │   └── 2026-12-06-spec-day-du.md
├── nghien-cuu/
│   ├── README.md
│   ├── 2026-12-06-khoi-tao-workspace.md
│   ├── 2026-12-06-A-kiem-ke-vm.md
│   ├── 2026-12-06-B-platform-muse-ai-docs.md
│   ├── 2026-12-06-C-docs-noi-bo-va-tutor-diff.md
│   ├── 2026-12-06-D-muse-mail-mailbox.md
│   ├── 2026-12-06-E-chrome-extension-timaivn.md
│   ├── 2026-12-06-spec-outline.md
│   ├── 2026-12-06-spec-day-du.md
│   └── 2026-12-06-co-work/
│       ├── README.md
│       ├── 01-muse-app-ban-chat.md … 07-lo-trinh-pilot.md
│       ├── 2026-12-06-danh-gia-kien-truc-co-work.md
│       ├── 2026-12-06-ke-hoach-trien-khai-co-work.md
│       ├── 2026-12-06-p0-2-ket-qua-test.md
│       ├── 2026-12-06-p0-3-p0-4-ket-qua.md
│       ├── 2026-12-06-p0-5-ket-qua.md
│       ├── 2026-12-06-p0-5-rebuild-ybaohiem-ket-qua.md
│       ├── 2026-12-06-p0-6-ket-qua.md
│       ├── 2026-12-06-p0-7-tong-hop-p0-1-p0-6.md
│       └── 2026-12-06-github-repo-inventory.md   (file này)
└── (không có thư mục code — xem §5)
```

Giữ nguyên tên file/thư mục (kebab-case, tiền tố ngày `2026-12-06-`, tiền tố số nhóm `NN-`) để đường dẫn trong các file (trỏ tới nhau bằng đường dẫn tương đối) không bị gãy.

### 4.2 File `.gitignore` đề xuất (CHỈ đề xuất nội dung — không tạo file trong lượt này)

```gitignore
# File tạm của hệ điều hành / editor
.DS_Store
Thumbs.db
*.swp
*~

# File tạm trong quá trình làm việc
*.tmp
*.bak
*.orig

# Không loại bất kỳ file .md nào — toàn bộ tài liệu đều đẩy lên repo
```

### 4.3 File không phải .md — không có

Kiểm tra `find . -type f ! -name '*.md'` → **0 file**. Không có ảnh, zip hay binary nào cần xử lý riêng. Nếu sau này thêm ảnh/screenshot vào workspace, xử lý theo từng loại lúc đó (ảnh nhỏ đẩy kèm, file lớn cân nhắc Git LFS hoặc Drive).

## 5. Lưu ý về nội dung đợt push này

- **Đợt này chỉ có tài liệu, không có code.** Workspace không có `package.json`, không có source code, không có script build/test. Repo `timaivn/muse-ai-cowork` đợt này là repo tài liệu (spec + kiến trúc + kế hoạch triển khai co-work + log nghiên cứu). Nếu sau này có code (vd: muse-bus Phase 2), đặt vào thư mục riêng (đề xuất `code/` hoặc repo riêng) thay vì trộn vào cây tài liệu hiện tại.
- **Spec v1 đã duyệt** (2026-12-06 17:22 +07) — 10 file spec trong `kien-thuc-chung/` là bản chốt, đẩy nguyên trạng.
- **Trạng thái Phase 0 trong các file kết quả P0-2…P0-7 là ảnh chụp thời điểm viết file:** P0-6 bảng posture đã duyệt nhưng user quyết hoãn áp (20:53, để nguyên permission); P0-7 gate đang chờ founder trả lời 3 quyết định (#3 mảng pilot, #4 ngân sách/số ghế, #6 ai là "IT"). Các file này đúng ở thời điểm ghi, không tự cập nhật.
- **Độ lệch số liệu đã biết:** spec v1 nhóm 05 ghi 15 custom connector, nhưng đếm live lúc 19:34 ngày 2026-12-06 là 16 (thêm `custom.tradingview`, nguồn gốc CHƯA XÁC MINH). Đẩy nguyên trạng theo bản duyệt; nếu muốn sửa số 15 → 16 thì sửa trong workspace trước rồi push, không sửa thẳng trên repo.
- **Số file đẩy:** 53 file đã kiểm kê + file kiểm kê này = **54 file** (file này nằm trong `nghien-cuu/2026-12-06-co-work/`).

## 6. CHƯA XÁC MINH

- File trong workspace vẫn "sống" (có thể có lượt cập nhật mới sau giờ kiểm kê 22:45) — trước khi push, chạy lại `find` + `wc` để đối chiếu số file/dung lượng, tránh đẩy bản cũ.
- Repo `timaivn/muse-ai-cowork` đang được tạo riêng qua trình duyệt — lượt này không kiểm chứng được repo đã tồn tại hay chưa, và quyền riêng tư (private) của repo cũng chưa được xác minh từ phía kiểm kê.
- Nguồn gốc và thời điểm `custom.tradingview` xuất hiện (thêm sau kiểm kê A buổi sáng) — đã ghi trong file P0-5, vẫn CHƯA XÁC MINH.
- Chưa kiểm chứng việc push qua connector GitHub có giới hạn nào với repo mới tạo qua trình duyệt hay không (repo `timaivn/muse-for-dashboard-stock-market` trước đây cũng tạo qua trình duyệt rồi push qua connector thành công — đó là tiền lệ, không phải bảo đảm cho repo này).

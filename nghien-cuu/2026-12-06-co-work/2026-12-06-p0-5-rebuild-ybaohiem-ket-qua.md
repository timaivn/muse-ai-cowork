# Kết quả P0-5 rebuild — Board `/MuseAI/` trên Drive ybaohiem@gmail.com

- **Chủ đề:** dựng lại board pilot `/MuseAI/` trên Google Drive tài khoản ybaohiem + file inventory connector + file hướng dẫn Soul (kế hoạch co-work, P0-5 — lượt rebuild).
- **Ngày làm:** 2026-12-06, lượt 1: 19:51–19:53 +07 (bị dừng giữa chừng) → lượt 2: 19:54–19:58 +07 (chạy tiếp).
- **Lịch sử 2 lượt (ghi rõ, không giấu):** user bảo rebuild sang Drive ybaohiem lúc 19:51; lượt 1 tạo xong cây thư mục (root + 5 folder con) thì user bấm nút "Để vậy, khi làm co-work thì đổi Drive về" lúc 19:53 (trái với lệnh rebuild) nên subagent lượt 1 bị dừng ngay; user chốt lại lúc 19:54 "Tiếp tục rebuild cho xong" → lượt 2 chỉ làm phần còn lại (Sheet TASK-BOARD + 2 file .md + verify + báo cáo), không tạo lại thư mục.
- **3 quyết định đã chốt (user, 2026-12-06 19:33 +07 — giữ nguyên từ P0-5 gốc):** (1) board = Google Sheets; (2) tài khoản sở hữu `/MuseAI/` = tài khoản owner cao nhất (tài khoản founder); (3) Soul text: user TỰ THAO TÁC — không soạn Soul text thay user.
- **Tài khoản thực hiện:** ybaohiem@gmail.com (đã xác minh ở Bước 0). Board gốc P0-5 vẫn nằm nguyên trên Drive doitactimai@gmail.com (folder id `19mZSvPztacloCacfKlzuQNYtgEY7hfit` + Sheet TASK-BOARD `1sBI-MPK9GeXLR3YwjywtDcTfKvmX1nlPxomdIDxTyhA`) — không chạm tới, không xóa. Không chia sẻ folder/file cho ai. Không tạo Google Docs (Docs chưa nối — P0-3). Không tạo cron/hook, không gửi mail, không push/deploy/chi tiêu, không chạm dữ liệu thật.

## Bước 0 — Xác minh tài khoản trước khi làm: ✅ PASS (lượt 2, 19:55 +07)

- `drive status` → connected; `sheets status` → connected.
- Đọc owner file trên Drive: các folder `/MuseAI/` đều có owner `ybaohiem@gmail.com` (displayName "TPhong Phạm", `me: true`) → đúng tài khoản cần rebuild.
- Liệt kê children của root `MuseAI` (`13-l3kz9Rb0EqLAXK6R1fIk0ZoUp11y4Z`): đủ 5 folder con đúng ID như bảng Bước 1, chưa có file `05-CONNECTORS.md` ở root → tiếp tục, không tạo lại thư mục.
- Kiểm tra `00-BOARD` và `03-SOUL`: đều trống (0 file) → tiếp tục, không tạo trùng, không ghi đè.

## Bước 1 — Cây thư mục Drive `/MuseAI/`: ✅ XONG (lượt 1, 19:51–19:53 +07)

- Folder gốc `/MuseAI/` — id `13-l3kz9Rb0EqLAXK6R1fIk0ZoUp11y4Z`, owner ybaohiem@gmail.com, riêng tư (không chia sẻ).
  - Link: https://drive.google.com/drive/folders/13-l3kz9Rb0EqLAXK6R1fIk0ZoUp11y4Z
- 5 folder con (đều riêng tư):

| Folder | ID | Link |
|---|---|---|
| 00-BOARD | 1fVK3qqLAVBJGAhLO9B-OQoQ6g5M4RQ5G | https://drive.google.com/drive/folders/1fVK3qqLAVBJGAhLO9B-OQoQ6g5M4RQ5G |
| 01-SPECS | 1CKVAb1nY0sUwhbjXk3XjJ0py89vTyHV- | https://drive.google.com/drive/folders/1CKVAb1nY0sUwhbjXk3XjJ0py89vTyHV- |
| 02-ARTIFACTS | 10PJru-tQ7UQr9EFxEps5ONNpFX9wNKeE | https://drive.google.com/drive/folders/10PJru-tQ7UQr9EFxEps5ONNpFX9wNKeE |
| 03-SOUL | 1dpWBpsEWW1gfppA8LxCjcWRIGT7kN_rv | https://drive.google.com/drive/folders/1dpWBpsEWW1gfppA8LxCjcWRIGT7kN_rv |
| 04-DECISIONS | 12B9to4fcr5PDWFcKtAzvzWn96IgwiL9_ | https://drive.google.com/drive/folders/12B9to4fcr5PDWFcKtAzvzWn96IgwiL9_ |

- Đã xác minh bằng list children của `/MuseAI/` lúc 19:55 +07: đủ 5 folder + file `05-CONNECTORS.md` (tạo ở Bước 3).

## Bước 2 — Sheet `TASK-BOARD` trong `00-BOARD/`: ✅ XONG, đã đối chiếu đọc lại (cấu hình 20:05 +07, sau khi Sheets đổi sang ybaohiem)

- **File Sheet đã tạo qua Drive** trong `00-BOARD`: tên `TASK-BOARD`, id `1yEj1YCZLg6x7YQRmd4qg_VIKtde2oCMllu3rnUUf8uU`, mimeType `application/vnd.google-apps.spreadsheet`, owner ybaohiem.
  - Link: https://docs.google.com/spreadsheets/d/1yEj1YCZLg6x7YQRmd4qg_VIKtde2oCMllu3rnUUf8uU/edit?usp=drivesdk
  - Đã xác minh bằng list children của `00-BOARD` lúc 19:57 +07: file có mặt, đúng tên, đúng folder.
- **Lịch sử chặn (lượt 2, 19:55–19:56 +07):** file đã tạo nhưng đang trống, không cấu hình được vì Sheets connector vẫn ở tài khoản cũ doitactimai — `sheets spreadsheets get` → **403 "The caller does not have permission"** (thử lại sau 50 giây vẫn 403). Đối chứng: Sheets đọc được TASK-BOARD gốc riêng tư của doitactimai và Sheet đã chia sẻ của ybaohiem → kết luận Sheets đăng nhập riêng, đổi Drive không đổi theo Sheets. User đổi Sheets sang ybaohiem lúc 20:03–20:04 +07 (ngắt kết nối cũ, nối lại bằng ybaohiem), sau đó cấu hình tiếp xong 20:05 +07.
- **Cấu hình đã làm (20:05 +07):** 1 `batchUpdate` — đổi tên tab mặc định `Trang tính1` thành `Board` + thêm tab `Archive` (sheetId 1465926699) và `Log` (sheetId 1507950948); 5 lần ghi values (`USER_ENTERED`): tiêu đề 11 cột Board (11 ô), dòng TASK-001 giả (11 ô), tiêu đề 11 cột Archive (11 ô), tiêu đề Log 4 cột (4 ô), 2 dòng Log (8 ô: quyết định P0-5 19:33 + quyết định rebuild 19:54).
- **Đối chiếu đọc lại (20:05 +07, khớp 100%):** `spreadsheets get` → đủ 3 tab Board/Archive/Log; `Board!A1:K2` → đúng 11 tiêu đề + đúng dòng TASK-001; `Archive!A1:K1` → đúng 11 tiêu đề; `Log!A1:D3` → đúng tiêu đề + đúng 2 dòng quyết định.

## Bước 3 — File `05-CONNECTORS.md` ở root `/MuseAI/`: ✅ XONG, đã đối chiếu đọc lại (lượt 2, 19:57 +07)

- File id `1BWbaJCiSuYC0i9tYmIMeA1Rmh-7udZ3X`, mimeType `text/markdown`, parents = folder `/MuseAI/`, owner ybaohiem@gmail.com, size 6715 byte.
  - Link: https://docs.google.com/document/d/1BWbaJCiSuYC0i9tYmIMeA1Rmh-7udZ3X/edit?usp=drivesdk
- Nội dung: inventory custom connector — **16 cái tên** (đếm lại trực tiếp thư mục `~/workspace/custom-connectors/` ngày 2026-12-06 → 16 thư mục, **khớp đúng 16 tên của P0-5 gốc, không khác tên nào**), mỗi dòng ghi key owner `founder (chưa xác nhận từng key owner)` + ngày review kế `CHƯA XÁC MINH — review lần đầu sau 6 tháng` + mục đích (theo spec v1 nhóm 05). Mở đầu file ghi rõ ngày tạo (bản tái tạo) + nguồn danh sách + cảnh báo không bao giờ ghi key/secret/token vào file. Trạng thái kết nối: CHƯA KIỂM TRA.
- **Bản tái tạo, không phải bản gốc:** file ghi rõ trong nội dung là bản tái tạo ngày 2026-12-06 (bản gốc P0-5 nằm trên Drive doitactimai, không truy cập được) — không byte-identical với bản gốc, nhưng cùng 16 tên, cùng cấu trúc thông tin.
- **Chênh lệch so với file kiểm kê A (ghi rõ, không giấu — giống P0-5 gốc):** file A (spec v1 nhóm 05, `kien-thuc-chung/05-connectors-ket-noi-ngoai/2026-12-06-spec-day-du.md`) ghi 15 tên; danh sách live đếm được 16 — thêm `custom.tradingview`, xuất hiện sau buổi sáng, nguồn gốc/thời điểm thêm vào CHƯA XÁC MINH (mục đích của `custom.tradingview` trong file này cũng ghi CHƯA XÁC MINH, không bịa).
- **Đối chiếu đọc lại:** download file từ Drive về (`files get` với `alt=media`) → md5 `105ea2977ff3440f399fd529db917ab2`, **khớp 100% với file staging local** (6715 byte) → nội dung trên Drive đúng như đã viết.
- **Không ghi secret/key/token nào** trong file. File staging local đã xóa sau khi upload xong (bản chính thức nằm trên Drive).

## Bước 4 — Folder `03-SOUL/`: ✅ CHỈ ĐẶT FILE HƯỚNG DẪN, KHÔNG VIẾT SOUL (lượt 2, 19:57 +07)

- **Không viết Soul text** (theo quyết định #3 — Soul do founder tự thao tác).
- File `HUONG-DAN-SOUL.md` đã upload vào `03-SOUL` — id `1Tl-_X23xSk1kmdAhzPB7Z8hIAkuez_uo`, mimeType `text/markdown`, owner ybaohiem@gmail.com, size 3298 byte.
  - Link: https://docs.google.com/document/d/1Tl-_X23xSk1kmdAhzPB7Z8hIAkuez_uo/edit?usp=drivesdk
- Nội dung file: Soul text do founder tự thao tác; mẫu Soul ở doc 05 §4 trong bộ tài liệu co-work (đưa nguyên văn mẫu TÊN / NHIỆM VỤ / BIÊN GIỚI / BÁO CÁO / ESCALATE / NGÔN NGỮ); chỉ founder được sửa folder 03-SOUL và 04-DECISIONS; đặt mỗi file Soul theo vai trò vào folder này; không đưa PII/secrets/số tài chính vào Soul/Memory; Soul chỉ sửa khi founder duyệt.
- **Bản tái tạo, không phải bản gốc:** file ghi rõ trong nội dung là bản tái tạo ngày 2026-12-06 (bản gốc P0-5 nằm trên Drive doitactimai).
- **Đối chiếu đọc lại:** download file từ Drive về → md5 `e76b3eb2f222630f37dd6af660ce1e06`, **khớp 100% với file staging local** (3298 byte).
- File staging local đã xóa sau khi upload xong (bản chính thức nằm trên Drive).

## KHÔNG làm trong lượt rebuild này

- Không tạo lại, không xóa, không sửa cây thư mục (đã có đủ từ lượt 1). Không chạm gì tới board gốc trên Drive doitactimai. Không chia sẻ folder/file cho ai (kể cả không chia sẻ Sheet mới cho doitactimai để lách lỗi 403). Không tạo Google Docs (Docs chưa nối — P0-3). Không tạo cron/hook, không gửi mail, không push/deploy/chi tiêu. Không ghi secret/key/token vào bất kỳ file nào. Không chạm dữ liệu thật — chỉ 1 dòng ví dụ giả TASK-001 (đã ghi vào Sheet 20:05 +07).

## CHƯA XÁC MINH / CÒN TREO

- **Bước 2 ĐÃ XONG 20:05 +07** — Sheet TASK-BOARD mới (`1yEj1YCZLg6x7YQRmd4qg_VIKtde2oCMllu3rnUUf8uU`) đã cấu hình đầy đủ (3 tab, tiêu đề, TASK-001, Log) sau khi user đổi Sheets sang ybaohiem. Board mới trên Drive ybaohiem giờ HOÀN TẤT.
- `custom.tradingview` xuất hiện sau file kiểm kê A buổi sáng 2026-12-06 — nguồn gốc và thời điểm thêm vào CHƯA XÁC MINH; đã liệt kê vào `05-CONNECTORS.md` với ghi chú này (giống P0-5 gốc).
- Soul text chưa có file nào trong `03-SOUL/` — chờ founder tự thao tác (quyết định #3).
- Trạng thái kết nối của 16 custom connector trong `05-CONNECTORS.md`: CHƯA KIỂM TRA — chỉ liệt kê tên, không khẳng định đã kết nối.
- Tiêu chí P0-5 "Soul text đã lưu trong 03-SOUL và Muse pilot đọc được" chưa đạt — vì Soul do founder tự làm (quyết định #3), phần này chờ founder.
- Board gốc trên Drive doitactimai vẫn tồn tại song song với board mới trên Drive ybaohiem (giờ đã đầy đủ: cây thư mục + Sheet TASK-BOARD đã cấu hình + 2 file .md tái tạo) — hai board sẽ lệch nhau khi một bên được cập nhật. Cần founder quyết: giữ cả hai, hay xóa/bỏ board gốc.
- Việc còn treo ngoài P0-5 (không thuộc bước này): xóa hay giữ Space test P0-2 (`p0-2-test-xoa-sau`); duyệt tắt opt-out "Help improve our AI models" trên tài khoản pilot (P0-4).

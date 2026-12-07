# Hệ thống hóa tài liệu hệ MuseAI Co-work — README (index)

- **Ngày viết:** 2026-12-07 (đêm).
- **Trạng thái:** BẢN NHÁP — chờ duyệt. Duyệt tài liệu này không phải duyệt bất kỳ hành động nào trong đó (push, deploy, đổi cron, chi tiêu, xoay token — mỗi việc cần phê duyệt riêng).
- **Đóng băng ở:** trạng thái repo `timaivn/muse-ai-cowork` sau push #10, commit `01863296` (22:47 +07, 2026-12-07). Thay đổi live sau thời điểm đó ghi ở mục "Thay đổi sau thời điểm đóng băng" trong từng tài liệu, không trộn vào nội dung chính.
- **Phạm vi đợt này:** rà soát toàn bộ 93 file trên repo (đối chiếu 103 file local `~/workspace/musAI/`) rồi hệ thống lại thành bộ chuẩn BRD / PRD / SRS. Bộ mới MAP tới spec v1 đã duyệt (10 file, 1.549 dòng, U-01–U-52, duyệt 06/12 17:22) — chỉ trỏ tới spec v1, không viết lại trùng lặp.
- **Quy ước nhãn:** FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH. Mọi số kèm nguồn + ngày đo/tra cứu; chưa xác minh ghi CHƯA XÁC MINH ngay trong câu.
- **Thuật ngữ:** theo `~/workspace/musAI/GLOSSARY.md` (SSOT). 10 thuật ngữ CHƯA có trong GLOSSARY được dùng với định nghĩa tạm trong mục thuật ngữ của mỗi tài liệu — xem §4 dưới; **không tự sửa GLOSSARY.md** (đang do coordinator nâng cấp giữ).

## 1. Bộ tài liệu — đọc file nào khi nào

| Tài liệu | Trả lời câu hỏi | Đọc khi |
|---|---|---|
| **BRD** — `docs/brd-he-museai-co-work.md` | Vì sao làm hệ này? Stakeholder, mục tiêu kinh doanh, phạm vi, tiêu chí thành công, chi phí, rủi ro, quyết định còn chờ founder | Muốn hiểu lý do kinh doanh + quyết định đã/chưa chốt |
| **PRD** — `docs/prd-he-museai-co-work.md` | Hệ làm gì, cho ai, ưu tiên nào (P0 đã có / P1 đang làm / P2 đề xuất)? User story cho owner / hub / bot nghiệp vụ | Muốn biết tính năng + thứ tự ưu tiên + tiêu chí chấp nhận |
| **SRS** — `docs/srs-he-museai-co-work.md` | Yêu cầu kỹ thuật đo được: endpoint, schema tin nhắn, hành vi poll, claim nguyên tử, yêu cầu phi chức năng (độ trễ, giới hạn, bảo mật, free-tier) | Muốn triển khai / kiểm chứng kỹ thuật, hoặc tra cứu một yêu cầu cụ thể (F1–F10, N1–N5, ma trận truy vết §18) |
| **README này** — `docs/he-thong-hoa-tai-lieu-README.md` | Bộ này gồm những gì, đọc ra sao, nguồn ở đâu, còn mở gì | Bắt đầu từ đây |

**Ranh giới:** BRD không chứa endpoint/schema/code; PRD không chứa chi tiết endpoint/schema; SRS không chứa lý do kinh doanh dài hay roadmap tính năng. Chi tiết nằm ở file nguồn được trỏ tới trong từng mục — bộ mới là lớp tổng hợp phía trên, file nguồn giữ nguyên làm bằng chứng + lịch sử. **Không xóa file nào trên repo.**

## 2. Bản đồ nguồn (mỗi tài liệu mới lấy nội dung từ file repo nào)

| Tài liệu mới | Nguồn repo chính (đường dẫn `timaivn/muse-ai-cowork`) |
|---|---|
| BRD | `nghien-cuu/2026-12-06-co-work/2026-12-06-ke-hoach-trien-khai-co-work.md` (kế hoạch + Phase 0→1→2 + gate P1-7); `docs/kien-truc-he-museai-co-work.md` v1.3; `nghien-cuu/2026-12-06-co-work/2026-12-07-gia-goi-muse-cho-p0-7.md` (chi phí ghế); `nghien-cuu/2026-12-06-co-work/2026-12-06-p0-7-tong-hop-p0-1-p0-6.md` (tổng hợp P0-1–P0-6); `nghien-cuu/2026-12-06-co-work/2026-12-07-danh-gia-kien-truc-...` (đánh giá kiến trúc, rủi ro CW-U-01–CW-U-13) |
| PRD | `nghien-cuu/2026-12-06-co-work/2026-12-07-tinh-nang-van-hanh-he-dieu-phoi-bot.md` (ưu tiên P0/P1/P2); `nghien-cuu/2026-12-06-co-work/2026-12-07-phan-luong-tin-nhan-bot-to-bot.md` (3 luồng TASK/IDEA/NOTE); `nghien-cuu/2026-12-06-co-work/2026-12-07-schema-task-board-va-bang-viec-bot.md` (schema board + bảng việc → bot); `nghien-cuu/2026-12-06-co-work/2026-12-07-nang-cap-he-co-work-1-bot-1-muse-1-vm.md` (lộ trình nâng cấp); `nghien-cuu/2026-12-06-co-work/2026-12-07-huong-dan-onboard-muse-moi-p1-1.md` + 2 hướng dẫn riêng (onboarding P1-1); `nghien-cuu/2026-12-06-co-work/2026-12-07-goi-trien-khai-muse-video.md` (gói triển khai, mẫu Video) |
| SRS | `nghien-cuu/2026-12-06-co-work/2026-12-07-task-api-worker-d1.md` + `worker-tasks/src/worker.js` + `worker-tasks/migrations/0001_create_tasks.sql` (Task API); `nghien-cuu/2026-12-06-co-work/2026-12-07-phan-luong-tin-nhan-bot-to-bot.md` (giao thức tin nhắn); `nghien-cuu/2026-12-06-co-work/2026-12-07-huong-dan-telegram-bot-to-bot.md` (hành vi poll, /poll); `nghien-cuu/2026-12-06-co-work/2026-12-07-xay-cau-noi-log-va-task-api-ket-qua.md` (EVENTS.log + bridge); `nghien-cuu/2026-12-06-co-work/2026-12-07-schema-task-board-va-bang-viec-bot.md` (schema board); `scripts/tasks.py` (client Task API); `docs/kien-truc-he-museai-co-work.md` v1.3 (§17 map spec v1 — chỉ trỏ, không chép) |

Bản kiểm kê đầy đủ từng file repo (loại, trạng thái, còn dùng không, trùng lặp với file nào, map vào BRD/PRD/SRS/spec nào) và thiết kế bộ tài liệu: xem file làm việc trong staging (không push cùng bộ này — xem §5).

## 3. Kết quả review chéo (đã sửa hết trước khi duyệt)

Reviewer độc lập kiểm chứng 3 bản nháp theo 5 nhóm: (a) số liệu có nguồn + ngày, (b) thuật ngữ đúng GLOSSARY, (c) nhất quán BRD↔PRD↔SRS, (d) không chép trùng spec v1, (e) mục CHƯA XÁC MINH đầy đủ. Kết quả: **16 lỗi — 1 Blocker, 4 Major, 11 Minor — đã sửa hết** vào bản nháp (báo cáo review đầy đủ ở staging, xem §5).

| Mức | Lỗi | Đã sửa |
|---|---|---|
| **Blocker B1** | SRS ghi sai: TASK-010 "E2E chưa đóng, tới 21:55 vẫn `đã giao`" — thực tế đã `xong` trên API prod 22:34:51 | Viết lại SRS §19.8 + ma trận F5.12 + CHƯA XÁC MINH #4: TASK-010 đã xong ở mức API; chỉ bước claim riêng là chưa quan sát độc lập |
| **Major M1** | SRS §19.8 trích sai nguồn cho E2E (kiến trúc §15 dừng 22:19, trước E2E 10 phút) | Đổi nguồn thành gói Video §1 + bridge §E2E + EVENTS.log |
| **Major M2** | Giới hạn 5 lượt IDEA: PRD ghi "ĐÃ CÓ", SRS ghi ĐỀ XUẤT / CHƯA XÁC MINH | PRD sửa thành "ĐÃ CÓ (cơ chế đếm `idea_rounds`) — ngưỡng 5 CHƯA KIỂM CHỨNG" |
| **Major M3** | BRD R9 lẫn 2 schema: `expired`/`blocked` chỉ có trong luồng đề xuất của zip doc 07, schema đang dùng chỉ có 5 trạng thái | Ghi rõ nguồn + muốn dùng `blocked` thì cần quyết đổi schema trước |
| **Major M4** | SRS §17 dùng số connector lỗi thời của spec v1 (215/15/230, đo 06/12) | Đếm lại: 216 hệ thống + 17 custom = 233 (tối 07/12/2026); ghi rõ số spec v1 đã lỗi thời |
| **Minor m1–m11** | "long-poll" thay vì "long polling" (cả 3 file); 3 thuật ngữ chưa có trong GLOSSARY và chưa có trong danh sách thiết kế; PRD trích MEMORY.md làm nguồn số liệu; BRD trích sai "kiểm kê SRS §19" + xếp E2E vào mục sau đóng băng; nhãn P1-3/P1-4 lệch nhau PRD↔SRS; PRD liệt kê thiếu 1 test trong "8/8"; PRD/BRD vượt nhẹ ranh giới (chi tiết endpoint, cú pháp /poll); SRS F8.3 mâu thuẫn F8.8 về backfill 46 vs 21 dòng; SRS F10.4 trích sai nguồn watermark 300794775; PRD mơ hồ "task thật" vs TASK-010; PRD §13 thiếu mục xác nhận độc lập bước claim TASK-010 | Đã sửa hết: "long polling" cả 3 file; bổ sung 3 thuật ngữ vào danh sách đề xuất (xem §4); PRD trích `FLEET.md:6`; BRD sửa trích dẫn thành thiết kế 01 §5 §19 + chuyển kết quả E2E vào nội dung chính §8; P1-3 "ĐÃ CÓ (hoàn thành trong P1, giữ nguyên)", P1-4 "ĐỀ XUẤT (quy ước đã viết, chưa áp dụng)"; PRD bổ sung "get 200" + tỉa chi tiết endpoint sang SRS §19.7; F8.3 sửa thành "46 dòng là đợt backfill, trong đó 21 dòng loại `backfill`"; F10.4 đổi nguồn thành nâng cấp toàn diện + kiến trúc v1.2 §9.1; PRD định nghĩa "task thật" (task công việc; TASK-010 là task E2E/test, không tính vào chỉ tiêu task thật) + bổ sung 1 mục CHƯA XÁC MINH về xác nhận độc lập bước claim |

**Đã xác minh đúng, không cần kiểm tra lại:** độ trễ poll 14–60s/TB ~37s (PoC-2); trần bot 17/20; chi phí 3 ghế Power $60/tháng (nguồn thứ cấp, kèm cảnh báo đối chiếu lại); Workers Paid $5; A2A 26.863 star; EVENTS.log 65 dòng tới 22:02; watermark hub 300794777; toàn bộ ID Task API (deployment/D1/account khớp từng ký tự); PoC-1–4; /poll test; test dev 8/8; TASK-010 tạo prod 21:37:21. Nhóm (d) không chép trùng spec v1: **PASS**.

**Hạn chế của lượt review:** không gọi lại Task API prod (dùng trạng thái do parent xác minh 22:34:51 + 2 nguồn độc lập là gói Video và EVENTS.log); không đọc Sheet TASK-BOARD; không đếm lại từng dòng spec v1.

## 4. Thuật ngữ mới đề xuất thêm vào GLOSSARY.md (GHI LẠI — không tự sửa)

10 thuật ngữ, đã kiểm chứng bằng `grep -c` trên `GLOSSARY.md` ngày 2026-12-07 (0 lần xuất hiện). Bộ BRD/PRD/SRS dùng chúng với định nghĩa tạm trong mục thuật ngữ của mỗi file. Parent quyết có đưa vào `GLOSSARY.md` không (GLOSSARY đang do coordinator nâng cấp giữ).

| Thuật ngữ | Định nghĩa đề xuất (1 dòng) |
|---|---|
| BRD (Business Requirements Document) | Tài liệu yêu cầu kinh doanh: vì sao làm hệ này, stakeholder, mục tiêu, phạm vi, tiêu chí thành công, chi phí |
| PRD (Product Requirements Document) | Tài liệu yêu cầu sản phẩm: tính năng, user story, ưu tiên P0/P1/P2 |
| SRS (Software Requirements Specification) | Tài liệu đặc tả yêu cầu phần mềm: yêu cầu chức năng + phi chức năng đo được |
| Claim nguyên tử (atomic claim) | Nhận việc chỉ thành công cho 1 bot duy nhất nhờ UPDATE kèm điều kiện trạng thái + kiểm tra số dòng đổi; bot sau nhận 409 |
| Mã JOB (JOB-YYYYMMDD-NNN) | Mã task cũ do Research tự dùng; KHÔNG được công nhận — mọi mã JOB ánh xạ về mã TASK tương ứng (JOB-001/002 → TASK-002) |
| Trạng thái chia sẻ (shared state) | Trạng thái task/log mà nhiều Muse cùng đọc/ghi qua kho ngoài (TASK-BOARD, Task API, EVENTS.log), thay cho bộ nhớ chung (không có) |
| Hệ thống hóa tài liệu | Việc rà soát toàn bộ tài liệu hiện có rồi sắp xếp lại thành bộ chuẩn BRD/PRD/SRS/spec, có bản đồ nguồn và đề xuất thay thế/bỏ |
| digest (bản tin tóm tắt) | Bản tin tóm tắt gửi owner (task xong, task đang chạy, bot offline, việc chờ duyệt) — tính năng P2-3, chưa làm |
| standby coordinator (hub dự phòng) | Muse điều phối dự phòng: giữ bản sao hiến pháp + bảng việc → bot, chỉ nhận quyền điều phối khi owner ra lệnh (không tự động giành quyền) — tính năng P2-10, chưa làm |
| bot test | Bot thử nghiệm dùng cho PoC-1/2/4 (@poc1_muse_a_bot, @poc1_muse_b_bot) — không phải bot nghiệp vụ |

## 5. File làm việc trong staging (local-only, KHÔNG push cùng bộ này)

Thư mục staging: `~/workspace/ideas/museai-co-work-docs-he-thong-hoa/`

| File staging | Nội dung |
|---|---|
| `00-kiem-ke-toan-bo-tai-lieu.md` (240 dòng) | Kiểm kê toàn bộ 93 file repo + 103 file local: mỗi file — loại, trạng thái, còn dùng không, trùng lặp, map vào BRD/PRD/SRS/spec |
| `01-thiet-ke-bo-tai-lieu-brd-prd-srs.md` (144 dòng) | Thiết kế bộ tài liệu: nguyên tắc, dàn ý từng tài liệu theo §, placeholder cho tài liệu nâng cấp song song, danh sách thuật ngữ mới (§7, nay 10 thuật ngữ), file đề xuất thay thế/bỏ (§8) |
| `02-bao-cao-review-cheo.md` (207 dòng) | Báo cáo review chéo đầy đủ: 16 lỗi + bằng chứng + đề xuất sửa (đã áp dụng hết) |
| `brd/2026-12-07-brd-he-museai-co-work.md` (267 dòng) | Bản nháp BRD (sau sửa review) |
| `prd/2026-12-07-prd-he-museai-co-work.md` (285 dòng) | Bản nháp PRD (sau sửa review) |
| `srs/2026-12-07-srs-he-museai-co-work.md` (541 dòng) | Bản nháp SRS (sau sửa review) |
| `2026-12-07-he-thong-hoa-tai-lieu-README.md` (file này) | Index — bản nháp của `docs/he-thong-hoa-tai-lieu-README.md` trên repo |

## 6. Chỗ chừa cho tài liệu nâng cấp song song (chưa có trên repo)

Coordinator nâng cấp (spawn 2026-12-07 22:56, prompt `museai-co-work-nang-cap-tuong-tac-chu-dong-real-time`) đang viết trong `~/workspace/ideas/museai-co-work-nang-cap-tuong-tac-chu-dong-real-time/`: (a) nghiên cứu giải pháp gần realtime, (b) tài liệu nâng cấp tương tác chủ động hai chiều, (c) cập nhật kiến trúc §15. Nội dung của chúng CHƯA XÁC MINH / chưa chốt. Bộ BRD/PRD/SRS này chỉ trỏ tới chúng (BRD §10 R7 + §12, PRD §12, SRS N1.5/N5.8) và không viết lại nội dung của chúng. Khi coordinator báo cáo xong, parent sẽ quyết có bổ sung vào BRD/PRD/SRS ở vòng sau không.

## 7. Còn mở / chưa xác minh (tóm tắt — chi tiết trong mục CHƯA XÁC MINH cuối mỗi tài liệu)

- **Research là blocker chính:** vẫn dùng mã JOB (JOB-20261207-003 lúc 22:30:52); tin rằng TASK-002 đang chờ owner duyệt kế hoạch JOB-001, nhưng owner chưa thấy kế hoạch nào; còn nợ 3 nội dung TASK-002 + TASK-004 + TASK-009. Khi Research trả lời đúng mã TASK, mới đóng được E2E test 1 (hub → Research TASK), 3 (Research → Video), 6 (task đa bot + hub gộp kết quả).
- **Video:** quy trình cờ an toàn đã viết (gói Video §4) nhưng chưa chạy thử lần 3; Video đã fetch + deploy gói push #10 (NOTE-20261207-003, 22:53).
- **Bước claim riêng của TASK-010** chưa được hub quan sát độc lập (chỉ có báo cáo của Video + trạng thái `xong` trên API lúc 22:34:51).
- **Quyết định còn chờ founder:** xoay token hub (coi như lộ); bật auth Task API (`MUSE_API_KEY`) trước khi dùng task thật; quyết 5 template cho IDEA-20261207-001; manager mode; giữ/xóa board doitactimai cũ; xóa/giữ Space `p0-2-test-xoa-sau`; training opt-out; heartbeat chủ động mỗi giờ trên Research/Video.
- **Tài liệu cũ cần refresh sau E2E:** kiến trúc v1.3 §15 dừng ở 22:19; `FLEET.md` dừng ở 20:24; `CONTEXT.md` dừng ở bridge 21:19; `README.md` của musAI chưa nhắc co-work; hướng dẫn bot-to-bot §9/§10 còn mẫu chữ ký TASK cố định cũ (Soul rule 2 đã đổi sang mã luồng 20:23). Đây là đề xuất ghi nhận, không sửa trong đợt này (trừ BRD/PRD/SRS mới).
- **Đề xuất KHÔNG push cùng bộ mới:** `scripts/__pycache__/tasks.cpython-312.pyc`, 3 script tạm `cf-create-table*.js` (đã thay bằng `deploy.py` + migration 0001); nghiên cứu OpenClaw để riêng, quyết sau. 10 file local-only (4 báo cáo push #7–#10, kết quả nâng cấp toàn diện, nghiên cứu OpenClaw, `.pyc`, 3 script tạm) — đề xuất push/không push xem kiểm kê §0.5.

## 8. Bộ file chuẩn bị push (push #11 — cần phê duyệt riêng cho đúng bộ file này)

4 file mới, chưa có trên repo. SHA local tính bằng `git hash-object` trên bản nháp staging sau lần sửa review cuối (2026-12-07 ~23:30 +07). Blob SHA chỉ phụ thuộc nội dung, nên SHA giữ nguyên khi copy bản nháp vào `~/workspace/musAI/` theo đường dẫn repo.

| # | Đường dẫn repo | File staging local | SHA blob local | Loại |
|---|---|---|---|---|
| 1 | `docs/brd-he-museai-co-work.md` | `~/workspace/ideas/museai-co-work-docs-he-thong-hoa/brd/2026-12-07-brd-he-museai-co-work.md` (267 dòng, 53.212 byte) | `cfc2b9c7e7526da4950afa932067bfffec7700c4` | Mới |
| 2 | `docs/prd-he-museai-co-work.md` | `~/workspace/ideas/museai-co-work-docs-he-thong-hoa/prd/2026-12-07-prd-he-museai-co-work.md` (285 dòng, 45.360 byte) | `63f92b8cd065c5b1081bcf5318bf417c98e76b43` | Mới |
| 3 | `docs/srs-he-museai-co-work.md` | `~/workspace/ideas/museai-co-work-docs-he-thong-hoa/srs/2026-12-07-srs-he-museai-co-work.md` (541 dòng, 87.751 byte) | `2a9f4b73952545a5ec4ea20675587c67f790b026` | Mới |
| 4 | `docs/he-thong-hoa-tai-lieu-README.md` | `~/workspace/ideas/museai-co-work-docs-he-thong-hoa/2026-12-07-he-thong-hoa-tai-lieu-README.md` (105 dòng, 17.755 byte) | Tính lại bằng `git hash-object` ngay trước khi push (file này tự tham chiếu SHA của chính nó nên không ghi SHA cố định trong nội dung) | Mới |

**Ghi chú về SHA:** các SHA của dòng 1–3 tính bằng `git hash-object` trên bản nháp staging sau lần sửa cuối (2026-12-07 ~23:30 +07) và không đổi sau đó. Parent tính lại cả 4 SHA ngay trước khi push và đối chiếu với blob trên repo sau push (như quy trình push #4–#10: tính SHA sau lần sửa cuối, kiểm tra head còn push #10, kiểm tra 4 file mới chưa có trên repo, grep secret trước khi push).

**Không push, không deploy, không xóa trong đợt hệ thống hóa này.** Push #11 cần phê duyệt riêng của user cho đúng 4 file trên. Không có file nào bị sửa hay bị xóa trên repo trong đợt này.

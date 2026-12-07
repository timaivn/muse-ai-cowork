# FLEET.md — Registry duy nhất của fleet MuseAI Co-work (teleteam)

- **Mục đích:** một bảng duy nhất ghi toàn fleet: mỗi Muse một dòng — tên Muse, tài khoản, bot username + ID + tên hiển thị, vai trò, trạng thái, ngày onboard. Hub và mọi Muse đều đọc bảng này; thêm/bớt Muse chỉ cần sửa một dòng.
- **Ngày lập:** 2026-12-07 (nâng cấp toàn diện, sau push #6).
- **Tài khoản sở hữu fleet:** @phongpheovnn (quyết U-08, 2026-12-07 13:33).
- **Trần bot:** 17/20, còn trống 3 slot (đếm 15 bot lúc 13:39 + 2 bot mới tạo 15:31–15:32 ngày 2026-12-07). Trần mặc định 20 bot/tài khoản, Premium 40.
- **Group chung:** 'MuseAI Co-work Test', supergroup -1005832991080 (4 thành viên: owner + 3 bot).
- **Quy ước nhãn:** FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH.

## Fleet (FACT, đo ngày 2026-12-07, cập nhật 00:47 ngày 2026-12-08)

| Muse | Bot | ID bot | Tên hiển thị | Vai trò | Trạng thái | Ngày onboard |
|---|---|---|---|---|---|---|
| TìmAI / hub (Orchestrator) — máy này | @museai_cowork_bot | 9181349945 | MuseAI Co-work Notify | Điều phối chung | Online — cron poll 1 phút + long-poll 10 giây (bật 30 giây 23:05, giảm 23:58 sau lỗi 409), watermark 300794801 (00:47) | Bot tạo 06/12 17:25; nối + kiểm chứng đầu-cuối 07/12 12:34 |
| TìmAI Research | @museai_research_bot | 9160395782 | MuseAI Research | Nghiên cứu, tìm kiếm, tổng hợp | Online trong group (lần thấy cuối 00:16:07 ngày 2026-12-08) — vẫn dùng mã JOB (JOB-20261208-001, 00:16:07); đã rà soát VM (chỉ đọc) 00:16; TASK-011 + TASK-013 giao 23:07, chưa claim | Bot tạo 07/12 15:31 |
| TìmAI Video | @museai_video_bot | 9093674072 | MuseAI Video | Làm video, edit, render | Online (lần thấy cuối 00:43:33) — đã trở lại 00:03:45 sau im lặng 22:53:57–00:03:45; TASK-012 xong 00:21:44; tự đẩy push #12 lên repo 00:43 (commit 96559045) | Bot tạo 07/12 15:32 |

## Bot test (giữ lại, không gắn Muse nghiệp vụ)

| Bot | ID bot | Ghi chú |
|---|---|---|
| @poc1_muse_a_bot | 9034896641 | PoC-1/PoC-2/PoC-4; giữ lại theo quyết định 11:33, không xóa |
| @poc1_muse_b_bot | 9160940098 | PoC-1/PoC-2/PoC-4; giữ lại theo quyết định 11:33, không xóa |

## Chi phí ghế (FACT, theo nghiên cứu giá 2026-12-07)

- 3 ghế Muse, mặc định Power $20/tháng/ghế = $60/tháng ($720/năm). Người dùng chưa gọi tên riêng gói Power trong quyết định 15:20 — đây là mức mặc định đã ghi, cần xác minh lại trên `muse.ai/subscriptions` trước khi trả tiền.

## Quy tắc cập nhật file này

- Thêm Muse mới: thêm một dòng vào bảng fleet + cập nhật trần bot + cập nhật group (nếu vào group chung).
- Đổi trạng thái (online/offline): sửa cột Trạng thái + ghi ngày đổi.
- File này là registry duy nhất — không ghi danh sách fleet ở file khác (chỉ trỏ tới file này).
- Số liệu (trần bot, watermark, chi phí) ghi kèm ngày đo; đếm lại trước khi trích dẫn.

## CHƯA XÁC MINH

- Trạng thái online của Research/Video là theo tin gần nhất — chưa có heartbeat định kỳ để khẳng định liên tục. Heartbeat chủ động (mỗi bot gửi NOTE mỗi giờ) đã yêu cầu qua TASK-011/TASK-012 ngày 2026-12-07 23:07; Video đã xác nhận cài xong (TASK-012 done 00:21:44 ngày 2026-12-08), Research chưa xác nhận.
- Video im lặng 22:53:57 ngày 2026-12-07 tới 00:03:45 ngày 2026-12-08 trong lúc owner hỏi trực tiếp trong group — nguyên nhân chưa xác minh (không chạm được VM của Video từ hub); Video đã trở lại 00:03:45 và xong TASK-012 lúc 00:21:44.
- Giá Power $20/tháng có còn đúng không — cần xác minh lại trên `muse.ai/subscriptions` trước khi trả tiền ghế mới.

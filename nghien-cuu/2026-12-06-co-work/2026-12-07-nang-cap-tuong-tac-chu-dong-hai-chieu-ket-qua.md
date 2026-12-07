# Log lượt nâng cấp tương tác chủ động 2 chiều + gần real-time — hệ MuseAI Co-work

- **Chủ đề:** nâng cấp hệ 3 Muse (hub + Research + Video) tương tác chủ động hai chiều trên Telegram, gần real-time, phân quyền rõ ràng.
- **Ngày tra cứu / chạy:** 2026-12-07, 23:00–23:18 +07.
- **Nguồn chính đã đọc:** prompt harness `~/workspace/prompt/museai-co-work-nang-cap-tuong-tac-chu-dong-real-time.md`; tài liệu kiến trúc `docs/kien-truc-he-museai-co-work.md` v1.3 (toàn bộ); `GLOSSARY.md`; `CONTEXT.md`; `FLEET.md`; thiết kế phân luồng; tính năng vận hành; lộ trình nâng cấp; kết quả cầu nối; tài liệu Task API; gói triển khai Video; body cron poll `telegram-hub-poll-1m` (qua `cron.view`).
- **Phạm vi:** kiểm tra tài liệu → nghiên cứu real-time → tài liệu nâng cấp → implement hub-side (long-poll) → giao TASK cho Research/Video qua Task API + DM → test E2E một phần → cập nhật tài liệu hệ → chuẩn bị bộ file push #14 (đổi số từ #11: push #11 BRD/PRD/SRS xong 23:58, push #12 của Video xong 00:43, push #13 của Video xong 01:03; CHƯA ĐẨY, chờ owner duyệt riêng).
- **Không làm trong lượt này:** không push repo; không chi tiêu/xóa/đổi token; không tạo tài khoản/bot mới; không sửa VM của Research/Video; không chạy browser task.

## File ra

| File | Đường dẫn | Ghi chú |
|---|---|---|
| Nghiên cứu real-time | `~/workspace/ideas/museai-co-work-nang-cap-tuong-tac-chu-dong-real-time/2026-12-07-nghien-cuu-giai-phap-gan-real-time.md` | Chọn long-poll 30 giây (giảm xuống 10 giây 23:58 theo quyết owner sau lỗi HTTP 409 ở lượt 23:24:30); webhook hoãn (loại trừ nhau với getUpdates, lỗi 409); chu kỳ tối thiểu 1 phút; daemon không cải thiện |
| Tài liệu nâng cấp | `~/workspace/ideas/museai-co-work-nang-cap-tuong-tac-chu-dong-real-time/2026-12-07-tai-lieu-nang-cap-tuong-tac-chu-dong-hai-chieu.md` | §3 bảng phân quyền, §4 luật trả lời owner, §5 xử lý cờ an toàn, §6 long-poll, §2.5 heartbeat chủ động |
| Báo cáo E2E | `~/workspace/ideas/museai-co-work-nang-cap-tuong-tac-chu-dong-real-time/2026-12-07-bao-cao-e2e-nang-cap-tuong-tac-chu-dong.md` | 9 check kèm evidence thật |
| plan / checks / progress | `~/workspace/ideas/museai-co-work-nang-cap-tuong-tac-chu-dong-real-time/{plan,checks,progress}.md` | plan đã đóng băng; checks có verdict; progress ghi quyết định + đường quay lại |
| Kiến trúc v1.4 | `docs/kien-truc-he-museai-co-work.md` (§8.1, §11.1, §12, §15, §16, §17) | Long-poll 10 giây + trạng thái 00:47 ngày 2026-12-08 |
| `FLEET.md`, `CONTEXT.md` | gốc workspace | Trạng thái 00:47 ngày 2026-12-08 |
| Log lượt này | File này | Trỏ tới các file trên, không copy nội dung |

## Kết quả chính (FACT, đo 2026-12-07)

- **Long-poll hub live 23:05:** `get-updates --timeout 30` (giảm xuống `--timeout 10` lúc 23:58 theo quyết owner sau lỗi HTTP 409 ở lượt 23:24:30; các lượt poll 00:02:30 + 00:03:30 ngày 2026-12-08 chạy tốt, chưa thấy 409 mới), helper `telegram.py` timeout client 30→60 giây; test cơ học PASS (34,0 giây, trả `[]`, không lỗi, không treo); body cron poll đã cập nhật + xác minh bằng `cron.view` (3 sửa đều có mặt, schedule vẫn 1 phút, timeout 120 giây).
- **Đo live đầu tiên sau long-poll:** owner nhắn trong group 23:10:20 → hub trả lời 23:11:24 (64 giây, message_id 33, reply-to 31, đúng mã TASK-OWN-20261207-7). Phần lớn là chu kỳ cron 60 giây + thời gian suy nghĩ của lượt chạy (~54 giây). Realtime thật (trả lời <5 giây) không đạt được trên nền tảng này — sàn ~1 phút.
- **TASK trên prod:** TASK-011 (Research) + TASK-012 (Video) + TASK-013 (chuỗi đa-bot chặng 1, Research) tạo 23:05, trạng thái "đã giao"; DM giao TASK-011 (message_id 38) và TASK-012 (message_id 39) gửi 23:07:55. TASK-014 test claim nguyên tử XONG 23:07: claim 1 → 200 ("đang làm"), claim 2 → 409, done kèm evidence, xác minh bằng `get` (xong).
- **Owner đang hỏi trực tiếp trong group 23:05–23:13:** "Video đang làm việc gì", "bot không trả lời thì làm thế nào", "mỗi bot làm được gì". Hub trả lời 2 lượt (message_id 33 lúc 23:11:24, message 34 lúc 23:13:30) đúng mã TASK-OWN. Research trả lời trong group nhưng vẫn dùng mã JOB (JOB-20261207-004/005/006). Video không trả lời — im lặng từ 22:53:57.
- **Bẫy kỹ thuật gặp trong lượt:** (1) create TASK-011 trả 409 nhưng thực ra đã tạo thành công — phản hồi bị proxy ngắt, helper thử lại 1 lần và nhận 409; xác minh bằng `get`/`list`. (2) Lệnh `done` TASK-014 trả lỗi kết nối nhưng server đã xử lý xong — xác minh bằng `get`. Bài học: mọi lệnh đổi trạng thái phải xác minh bằng `get` sau đó.
- **Phối hợp luồng docs song song:** một coordinator khác hệ thống hóa tài liệu repo thành BRD/PRD/SRS/spec, chỉ làm việc trong `~/workspace/ideas/museai-co-work-docs-he-thong-hoa/`, không sửa file musAI, không push. Luồng này giữ quyền sửa tài liệu hệ; coordinator kia tự map theo sau.

## Verdict E2E (9 check — chi tiết trong báo cáo E2E)

| Check | Verdict | Evidence ngắn |
|---|---|---|
| 1. Owner → hub trả lời đúng mã trong 1 chu kỳ poll | pass (bằng chứng là mention trong group, không phải DM — cùng đường Case A; DM chưa test riêng) | Owner 23:10:20 → hub message_id 33 lúc 23:11:24 (64s); owner 23:13:30 → hub message 34 (cùng lượt xử lý) |
| 2. Owner mention Research → Research trả lời đúng mã TASK | unresolved | Research trả lời 23:14:13 (~43s) nhưng bằng mã JOB-20261207-006; TASK-011 chưa claim |
| 3. Owner mention Video → Video trả lời trong group | unresolved | Owner hỏi 23:05:49; Video không trả lời tới 23:18 (~12 phút); Research trả lời thay bằng mã JOB |
| 4. Hub giao TASK cho Research + Video; cả 2 claim + done | unresolved (một phần) | TASK-011/012/013 đã giao + DM đã gửi; chưa có claim/done. TASK-014 (test claim nguyên tử, hub tự test): PASS |
| 5. Research gửi trực tiếp cho Video (DM) | unresolved | Chưa thấy tin Research→Video; TASK-011 mục 5 đã giao |
| 6. Task đa-bot end-to-end | unresolved | TASK-013 chặng 1 đã giao; chặng 2 chờ owner quyết 5-template-hay-1-khung |
| 7. Độ trễ trước/sau + giải pháp real-time | unresolved (một phần) | Cơ học PASS + cron đã đổi; live 1 số đo 64 giây; sàn ~1 phút, realtime <5s không đạt được |
| 8. Bảng phân quyền + tuân thủ | pass | Bảng phân quyền ở tài liệu nâng cấp §3; lượt này không push/deploy/xóa/chi tiêu, không chạm config VM khác, không ghi secret |
| 9. Dấu vết đầy đủ (EVENTS.log + API + state + báo cáo) | pass | EVENTS.log 90 dòng tới 23:19; Task API list 5 task đã xác minh; báo cáo E2E + log này đã lưu |

## Checkpoint phê duyệt

- Lượt chạy single-phase theo prompt harness đã duyệt (owner duyệt chạy tới hoàn thiện, chỉ nhận báo cáo cuối).
- Push #11 CHƯA ĐẨY — bộ file đã chuẩn bị (kiến trúc v1.4, FLEET.md, CONTEXT.md, EVENTS.log, log lượt này), cần owner duyệt riêng từng file trước khi đẩy. Xem manifest trong báo cáo E2E.

## CHƯA XÁC MINH

- Video im lặng từ 22:53:57 trong lúc owner hỏi trực tiếp — nguyên nhân chưa xác minh được từ phía hub.
- Research đã đọc TASK-011/TASK-013 hay chưa — chưa có claim/done hay tin TASK nào tính tới 23:18.
- Độ trễ trả lời live sau long-poll mới có 1 số đo (64 giây) — cần thêm số đo trước khi kết luận sàn ~1 phút là ổn định.
- Heartbeat chủ động (mỗi bot gửi NOTE mỗi giờ) — đã yêu cầu qua TASK-011/TASK-012, chưa xác nhận bot nào cài xong.
- Check 1 bản DM thuần (owner DM cho hub) chưa test — bằng chứng hiện tại là mention trong group.

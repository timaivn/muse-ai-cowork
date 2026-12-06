# CONTEXT.md — musAI

Ngôn ngữ domain của workspace musAI. Thuật ngữ định nghĩa ở
`GLOSSARY.md`; file này chỉ ghi điều bất biến, ranh giới và phạm vi — không
chứa quy tắc làm việc (xem `AGENTS.md`, SSOT).
Cấu trúc workspace do người dùng chốt ngày 2026-12-06 (ADR-0001): 1 folder kiến
thức chung với 10 nhóm + folder log nghiên cứu. Xem bản đồ đầy đủ ở `CONTEXT-MAP.md`.

## Glossary

Thuật ngữ sống duy nhất ở `GLOSSARY.md` (SSOT) — file này không chép lại
định nghĩa. Đọc `GLOSSARY.md` trước khi đặt tên, thiết kế, hoặc viết
nghiên cứu; gặp thuật ngữ mới thì thêm vào `GLOSSARY.md` trước (ghi nguồn +
ngày), rồi mới dùng trong file khác. Cấm dùng synonym.

## Invariants (luôn đúng)

1. File-first: một nghiên cứu hay thiết kế chỉ coi là xong khi có file mở được trong workspace này — không chỉ nằm trong tin nhắn chat.
2. Kiến thức chung không chứa dữ liệu riêng của 1 dự án cụ thể (tên khách, giá, quy trình riêng, dữ liệu thật) — kiến thức chung chỉ chứa cái dùng lại được cho mọi dự án; cái riêng sống trong dự án đó.
3. Trỏ tới, không copy: nội dung đã có ở workspace khác (tutor, goal, `~/workspace/AGENTS.md`, `~/workspace/ideas/…`) thì trỏ đường dẫn tới đó, không copy file sang đây khi chưa có phê duyệt di dời riêng.
4. Mọi con số (số skill, connector, cron, dung lượng, giá, tỉ lệ, giới hạn) kèm nguồn và ngày tra cứu / ngày đo, hoặc gắn CHƯA XÁC MINH ngay trong câu. Không trích số từ trí nhớ, không copy số snapshot cũ sang ngày mới.
5. Nội dung về sản phẩm MuseAI ghi rõ nguồn chính thức (`~/docs/muse.md`, muse.ai, Meta news, app store changelog) + ngày tra cứu; kết luận là suy luận có ghi giới hạn. Không ghi kết luận về tính năng khi chưa đọc tài liệu gốc.
6. Nhãn bằng chứng dùng chung với tài liệu tutor: FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH.
7. Duyệt tài liệu không phải duyệt hành động: duyệt một bản nghiên cứu hay thiết kế không duyệt việc sửa tài liệu tutor, cài skill, tạo cron, thay đổi VM, đăng bài, liên hệ đối tác hay chi tiền — mỗi việc cần phê duyệt riêng nêu rõ việc đó.
8. Không dữ liệu cá nhân thật trong bất kỳ file nào: không tên, số điện thoại, CCCD, địa chỉ hay hồ sơ thật. Ví dụ dùng dữ liệu giả và ghi rõ là ví dụ.
9. Nghiên cứu trước, kết luận sau: không viết kết luận khi chưa đọc nguồn gốc; nguồn thứ cấp (bài tổng hợp, video) không thay nguồn gốc (tài liệu chính thức của Meta/Muse, `~/docs/`, file `SKILL.md` / `CONNECTOR.md` gốc).
10. Không secret, token, API key, mật khẩu hay dữ liệu khách hàng trong bất kỳ file nào của workspace này.
11. Ngôn ngữ làm việc là tiếng Việt; giữ thuật ngữ tiếng Anh kèm giải nghĩa tiếng Việt ở lần nhắc đầu tiên trong mỗi file.
12. Một tài khoản MuseAI = một VM riêng, một agent riêng — không có trò chuyện nhóm hay trò chuyện chung giữa nhiều người dùng (theo tài liệu tutor 2026-11-07). Mọi kết luận về "team / nhiều Muse làm chung như một công ty" phải đối chiếu lại với điều này, không mặc định là có.
13. Phê duyệt rời rạc (theo `~/AGENTS.md` R2): mỗi lần push / deploy / browser test / delete / spend cần phê duyệt riêng của chính việc đó; phê duyệt tài liệu không bao giờ là phê duyệt hành động trong tài liệu.
14. File `.github/workflows/` của mọi nghiên cứu trong workspace (nếu có) chỉ đẩy qua kênh PAT riêng `custom.timai-ci-pat` — không qua connector GitHub Meta vì App của nó thiếu quyền `workflows`; mỗi lần đẩy cần phê duyệt riêng. Token PAT hết hạn 03/12/2027.

## Boundaries (phần nào sở hữu gì)

- **`kien-thuc-chung/`** sở hữu: toàn bộ kiến thức chung, dùng lại được về MuseAI, chia 10 nhóm (01 tổng quan sản phẩm → 10 vận hành / kiểm chứng). Không sở hữu dữ liệu riêng của 1 dự án cụ thể.
- **`kien-thuc-chung/NN-<ten-nhom>/`** sở hữu: nghiên cứu của đúng 1 nhóm kiến thức. Không copy nghiên cứu của nhóm khác sang — trỏ đường dẫn.
- **`nghien-cuu/`** sở hữu: log từng lượt nghiên cứu (phạm vi, nguồn, file ra, checkpoint phê duyệt). Không phải nơi chứa bản thân nghiên cứu dài — nghiên cứu dài sống trong nhóm kiến thức tương ứng, log chỉ trỏ tới.
- **`docs/adr/`** sở hữu: quyết định khó đảo của toàn workspace (vd ADR-0001: cấu trúc). Quyết định riêng của 1 nhóm sống trong nhóm đó, không sống ở đây.
- **Workspace root (`~/workspace/`)** sở hữu: `prompt/` (file prompt), `ideas/` (output lượt chạy prompt), `custom-skills/` (skill đã cài), `AGENTS.md` + `CONTEXT.md` gốc, `tutor/kien-truc-he-thong-muse-ai.md` (tài liệu kiến trúc). Quy tắc prompt → ideas đọc ở đó, không chép lại đây — ngoại trừ: workspace này là thư mục đích do người dùng đặt tên rõ, nên output nghiên cứu của nó sống trong chính nó (xem `AGENTS.md`).
- **Goal `muse-ai-architecture-documentation`** (`~/workspace/goals/muse-ai-architecture-documentation/`, goal `goal_607b455b62e1`) sở hữu: bộ 2 tài liệu bàn giao (tài liệu kỹ thuật vận hành + bài giới thiệu cho người dùng). Workspace này sở hữu nghiên cứu nền; goal sở hữu tài liệu bàn giao. Sửa tài liệu bàn giao cần phê duyệt riêng.

## Out of scope (workspace cố tình KHÔNG làm, tính tới 2026-12-06)

- Tư vấn pháp lý cho một vụ việc cụ thể, hay kết luận "hợp pháp / vi phạm" cho một hành vi thật — workspace này chỉ nghiên cứu và ghi rõ giới hạn.
- Thu thập, lưu trữ hay xử lý dữ liệu cá nhân thật của người dùng — mọi ví dụ dùng dữ liệu giả.
- Sửa VM, cài skill, tạo cron, đăng bài, gửi tin hay chi tiền từ workspace này — mỗi việc (nếu có) là phê duyệt riêng ở đúng nơi của nó, không nằm trong phạm vi thiết lập này.
- Kênh ngoài MuseAI (app native riêng, nền tảng khác) — thêm kênh cần một quyết định mới ghi bằng ADR, trừ khi nghiên cứu đó chốt phạm vi đã gồm kênh đó.
- Cam kết chính thức của Meta về giá, ưu đãi token, hạn dùng hay lộ trình tính năng — chỉ ghi khi có nguồn chính thức + ngày; ưu đãi token tới 2026-11-07 vẫn CHƯA XÁC MINH (theo tài liệu tutor).

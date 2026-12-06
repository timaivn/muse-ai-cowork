# 09 — Bảo mật, quyền riêng tư, phê duyệt (spec đầy đủ, bước E — v1)

- **Chủ đề:** Bảo mật, quyền riêng tư, phê duyệt trong MuseAI (app Muse cá nhân + Muse Connector Platform).
- **Ngày tra cứu:** 2026-12-06.
- **Trạng thái:** v1, chờ phê duyệt cuối ở checkpoint 2 (checkpoint D duyệt outline §9; đây là bước E viết spec đầy đủ theo outline đã duyệt). Không sửa tài liệu tutor, không sửa file trong goal `muse-ai-architecture-documentation`.
- **Nguồn chính đã đọc (đọc trực tiếp file nguồn, không trích từ tóm tắt):**
  - `~/workspace/musAI/nghien-cuu/2026-12-06-spec-outline.md` — §9 (outline đã duyệt), đọc ngày 2026-12-06.
  - `~/workspace/musAI/nghien-cuu/2026-12-06-B-platform-muse-ai-docs.md` — §5 (Connector Guidelines, snippet trang gốc platform.muse.ai/docs, crawl ~04/12/2026), §7 (Secure VM + Sentinel, nguồn thứ cấp), §18 (security/privacy phía consumer, nguồn thứ cấp), đọc ngày 2026-12-06.
  - `~/workspace/musAI/nghien-cuu/2026-12-06-C-docs-noi-bo-va-tutor-diff.md` — §2 (`~/docs/muse.md`, sửa 2026-12-05), §5.8 (wallet / Secure Vault, NGHI NGỜ), §6 (những gì tutor thiếu: Sentinel, Muse for Small Business), đọc ngày 2026-12-06.
  - `~/workspace/musAI/nghien-cuu/2026-12-06-D-muse-mail-mailbox.md` — §4–§6 (Muse Mail: cơ chế, đường nâng cấp, quy trình tạo; chỉ trỏ về, không chép tên/địa chỉ/mã), đọc ngày 2026-12-06.
  - `~/AGENTS.md` — R2 (phê duyệt rời rạc) và R3 (secret), đối chiếu lại bằng `grep` ngày 2026-12-06.
  - `~/workspace/musAI/GLOSSARY.md` — thuật ngữ SSOT (HITL, Secure Vault, Sentinel, Muse Secure VM, Confidential VM, Muse Mail, custom skill — mâu thuẫn thuật ngữ), đọc ngày 2026-12-06.
  - `~/workspace/musAI/AGENTS.md` — quy tắc viết nghiên cứu (nguồn + ngày + nhãn CHƯA XÁC MINH), đọc ngày 2026-12-06.

## 0. Cách đọc + phạm vi

- **Nhãn bằng chứng (theo GLOSSARY.md):** FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH. Nhãn NGUỒN-THỨ-CẤP dùng cho khẳng định chỉ có nguồn bên thứ ba (bài review, mirror cộng đồng, gist), chưa đối chiếu nguồn chính thức của Meta.
- **Hai nửa của spec (outline §0.2):** nhóm 09 gồm (a) quy tắc phê duyệt + bảo mật của app Muse cá nhân trên VM này (nguồn chính C + `~/AGENTS.md`) và (b) quy định dành cho developer nộp connector lên Muse Connector Platform (nguồn chính B — trang platform.muse.ai/docs là "Muse — Connector Guidelines", tài liệu cho người nộp connector, không phải sổ tay người dùng). Hai nửa khác nhau về đối tượng đọc và về nguồn; không gán nội dung nửa này cho nửa kia (FACT — đính chính trong B, 2026-12-06).
- **Lưu ý thuật ngữ "custom skill":** mọi chỗ trong file này dùng từ "custom skill" đều hiểu theo nghĩa **cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta** — tức file `SKILL.md` + `skill.yaml` trong `~/workspace/custom-skills/` do user/Muse viết thêm, agent đọc và làm theo. Theo Meta (B §4/§8, 2 nguồn thứ cấp độc lập khớp nhau), "Skills are developed by Meta and are already part of Muse" — không có nút upload / cài skill chính thức trong app Muse (tính đến 10/2026). Ghi chú mâu thuẫn thuật ngữ này đã có trong GLOSSARY.md ngày 2026-12-06.
- **Ví dụ trong file này dùng dữ liệu giả và được ghi rõ là ví dụ.** Không có dữ liệu cá nhân thật, không secret/token/mã xác minh nào trong file.

## 9.1 Quy tắc phê duyệt (R2)

- **Mọi lần đăng / gửi / chi tiêu / cài đặt / push / deploy đều cần phê duyệt riêng** (FACT — `~/AGENTS.md` R2, đối chiếu lại ngày 2026-12-06: "Every push / deploy / browser test / delete / spend requires its own explicit approval"). Quy tắc này áp dụng cho mọi hành động rời rạc, kể cả browser test và delete.
- **Phê duyệt tài liệu không phê duyệt hành động bên trong** (FACT — `~/AGENTS.md` R2: "approving a document never approves the actions inside it"). Ví dụ (dữ liệu giả): user duyệt một bản kế hoạch có ghi "đẩy file X lên GitHub" thì việc đẩy file X vẫn cần một phê duyệt riêng nêu rõ việc đẩy đó.
- **Ngoại lệ duy nhất đã ghi:** user đã cấp full delegation cho việc rebuild Quản Lý Bán Hàng v2.0 (2026-11-21) — chỉ trong phạm vi plan đã duyệt đó, cùng deployment ID/URL đó (xem AGENTS.md §7 của dự án đó); không mở rộng sang dự án khác (FACT — `~/AGENTS.md` R2; mọi ngoại lệ khác phải được ghi trong AGENTS.md của dự án sở hữu kèm phạm vi).
- **Quy tắc phê duyệt trong tài liệu tutor §1.4 vẫn khớp** `~/AGENTS.md` R2 và `~/docs/connectors.md`: mỗi lần đăng/gửi cần phê duyệt mới (FACT — C §4, 2026-12-06). Core rule từ `~/docs/connectors.md`: đăng bài + bình luận văn bản, mỗi lần phê duyệt mới; không react; không sửa/xóa bài/bình luận trên profile cá nhân hoặc trong nhóm (FACT — C §4).
- **Xuất bản artifact cũng cần phê duyệt mới mỗi lần:** chỉ artifact tĩnh mới xuất bản được, mỗi lần xuất bản cần phê duyệt mới, xóa artifact là vĩnh viễn (FACT — C §1, `~/docs/artifacts.md` 61 dòng, sửa lần cuối 2026-11-02).
- **Approval card — giới hạn của agent:** khi user duyệt một hành động, app hiện approval card — **agent không thấy và không mô tả được layout / nút / chữ của card** (FACT — `~/docs/muse.md`, sửa 2026-12-05, qua C §2, 2026-12-06). Vì vậy spec này không mô tả giao diện của card phê duyệt, và agent không được khẳng định user đã thấy nội dung gì trên card ngoài việc card đã hiện.
- **Quy tắc này cũng là nguyên tắc công bố của Muse for Small Business** (công bố 2026-09-29, phạm vi Mỹ + Canada): "nothing publishes, sends, or spends without your approval" (NGUỒN-THỨ-CẤP — C §6 #2, 2026-12-06; danh sách 15 connector nêu tên chỉ có ở nguồn thứ cấp, vẫn CHƯA XÁC MINH ở mức chính thức).

## 9.2 HITL / permission choices (theo Connector Guidelines §3.3)

Nguồn: B §5, 2026-12-06 — nội dung theo **snippet trang gốc** platform.muse.ai/docs (search index crawl ~04/12/2026), chưa đọc được toàn văn trang. Trạng thái: FACT (theo snippet trang gốc) cho các mục có trong snippet; CHƯA XÁC MINH cho §3.4 (xem cuối mục).

- **Mặc định Ask on first use:** reads và writes từ platform Connector mặc định **Ask on first use** — hỏi ở lần dùng đầu tiên (FACT — Guidelines §3.3, snippet trang gốc, B §5).
- **Always allow chỉ cho tool không nhạy cảm:** user có thể chọn **Always allow** cho tool không nhạy cảm. Lựa chọn cho Read và Write không nhạy cảm: Allow once · Always allow · Deny (FACT — Guidelines §3.3, B §5).
- **Sensitive write hỏi mọi lần:** Write nhạy cảm (hành động không đảo ngược được hoặc hệ trọng, ví dụ mua hàng, gửi email) hỏi **mọi lần**, chỉ có lựa chọn Allow once · Deny, **không có Always allow** (FACT — Guidelines §3.3, B §5).
- **Phân loại tool (§3.2, review phân loại từng tool):** Read — chỉ lấy thông tin, không đổi dữ liệu / trạng thái tài khoản / quyền; Write — tạo / sửa / xóa dữ liệu, đổi quyền, hoặc hành động thay user; Sensitive write — như trên; tool nào vừa đọc vừa ghi thì xếp loại Write (FACT — Guidelines §3.2, snippet trang gốc, B §5).
- **Read Only khi dùng OAuth (§3.1):** khi dùng OAuth, nên cho user tùy chọn giới hạn quyền ở mức **Read Only** nếu có thể (FACT — Guidelines §3.1, snippet trang gốc, B §5).
- **Tôn trọng phạm vi phê duyệt (§3.4): nội dung CHƯA XÁC MINH** — mục 3.4 "Respect the scope of approval" có tên trong snippet nhưng nội dung chi tiết không nằm trong snippet (B §5). Spec v1 không diễn giải nội dung mục này.
- **Bổ sung từ docs nội bộ (phía app người dùng, không phải platform):** `~/docs/connectors.md` §Action permissions — user chặn từng hành động đọc/ghi, tách khỏi OAuth scope; manifest.yaml cho default (FACT theo `~/docs/` — C §4, 2026-12-06; C đã đọc mở đầu/đoạn liên quan, chi tiết đầy đủ CHƯA XÁC MINH vì chưa đọc toàn văn `connectors.md`).
- **Thuật ngữ:** các prompt phê duyệt này được gọi là **human-in-the-loop (HITL)** checks (GLOSSARY.md; B §5).

## 9.3 Secure Vault + surrogate token

- **Không bao giờ viết mật khẩu / API key vào file** (FACT — `~/AGENTS.md` R3, đối chiếu lại ngày 2026-12-06: "Never write a password / API key into any file — record presence/absence only"). Chỉ ghi có/không có secret, không ghi giá trị.
- **Secure Vault:** mật khẩu / API key lưu trong Secure Vault; user nhập qua form bảo mật, agent không bao giờ thấy giá trị (FACT — GLOSSARY.md, định nghĩa Secure Vault; `~/AGENTS.md` R3). Theo `~/docs/privacy-and-credentials.md` (180 dòng, sửa 2026-11-19): secret đăng nhập nằm trong Secure Vault; không xin mật khẩu thô / OTP / link reset trong chat (FACT ở mức đã đọc — C §1, 2026-12-06).
- **Credentials nằm ngoài runtime của agent (surrogate token):** credentials của connector sống trong Muse Secure VM, tách biệt với agent user khác; credentials nằm ngoài runtime của agent — agent chỉ nhận surrogate token (NGUỒN-THỨ-CẤP — B §7, 2026-12-06, nhiều nguồn thứ cấp khớp nhau: techsifted, myclaw.ai, aiagentslist.io; chưa có nguồn chính thức trong `~/docs/`).
- **Meta nói Muse không thấy password / payment details** (NGUỒN-THỨ-CẤP — B §18, 2026-12-06: credentials vào secure storage, agent chỉ nhận surrogate token; chưa đối chiếu nguồn chính thức). Cùng nguồn thứ cấp này: one-time-use cards che số thẻ thật khi checkout (NGUỒN-THỨ-CẤP — B §18).
- **Quy tắc §3.3 của tutor (điều tuyệt đối không ghi) vẫn khớp** `~/docs/privacy-and-credentials.md` và `~/docs/data-handling.md` (FACT — C §3, 2026-12-06, ở mức đã đọc).
- **Lưu ý về độ sâu đã đọc:** `privacy-and-credentials.md` sửa 2026-11-19, `payments-and-purchases.md` sửa 2026-11-26, `chat/payments-and-purchases.md` sửa 2026-12-05, `chat/browser-purchase-preapproval.md` sửa 2026-12-03 — C chỉ đọc mở đầu/heading của các file đó, chưa so sánh nội dung chi tiết với tutor; có đổi nội dung hay không CHƯA XÁC MINH (C §5.8, NGHI NGỜ). Xem mục CHƯA XÁC MINH cuối file.

## 9.4 Sentinel + Secure VM riêng từng user

- **Trỏ về, không chép lại:** nội dung đầy đủ về Muse Secure VM + Sentinel thuộc nhóm 02 §2.1 (outline §2.1). Mục này chỉ ghi ý nghĩa bảo mật và trạng thái bằng chứng.
- **Ý nghĩa bảo mật:** mỗi user có một Muse Secure VM riêng — máy Linux riêng trên cloud, có browser, file system, terminal và storage riêng; agent và credentials của connector sống trong đó, tách biệt với agent của user khác (NGUỒN-THỨ-CẤP — B §7, 2026-12-06). **Mọi traffic ra internet phải qua Sentinel duyệt:** Sentinel là agent riêng chạy cùng máy nhưng tách biệt ở tầng hệ thống, phải duyệt mọi traffic ra internet của Muse ("không có gì được ra internet nếu Sentinel chưa duyệt") (FACT theo bài ra mắt 2026-09-08 — C §6 #1, 2026-12-06; tutor không nhắc tới Sentinel).
- **Trạng thái: NGUỒN-THỨ-CẤP** — chưa có nguồn chính thức trong `~/docs/` cho Secure VM (outline §2.1). Confidential VM (VM mã hóa, Meta không đọc được dữ liệu VM) được mô tả là chỉ đang thử nghiệm với nhóm nhỏ tester — CHƯA XÁC MINH độc lập (B §7).
- **VM này có phải confidential VM không: CHƯA XÁC MINH** (D §5 — xem thêm §9.6).

## 9.5 Data handling (connector)

- **Chỉ xin dữ liệu tối thiểu:** chỉ xin dữ liệu tối thiểu cần cho từng tool và chỉ dùng để cung cấp Connector (FACT — Guidelines §4.2, snippet trang gốc, B §5, 2026-12-06). Đồng thời §4.1 yêu cầu tuân thủ Connector Platform Terms và Connector Platform Policies (FACT — B §5).
- **Bổ sung từ nguồn thứ cấp (khớp với guidelines):** không bán dữ liệu user, không dùng để train model, giá và kết quả phải chính xác, credentials không nằm trong prompt/log/URL, báo cáo sự cố bảo mật cho Meta trong 48 giờ; connector tài chính hiện chỉ được quyền đọc (NGUỒN-THỨ-CẤP — B §5/§18, nguồn mcptower, 2026-12-06; phần sau §4 — từ 4.3 trở đi — không nằm trong snippet nên CHƯA XÁC MINH toàn văn).
- **Docs nội bộ về data handling:** `~/docs/data-handling.md` (53 dòng, sửa 2026-11-10) — thông tin của user được xử lý ra sao: kiến thức về user đến từ đâu, ai khác xem được, Confidential VM, quyền kiểm soát của user; `~/docs/privacy-and-credentials.md` (180 dòng, sửa 2026-11-19) — riêng tư và credential, data retention và quyền kiểm soát, permissions, ai xem được dữ liệu user (C §1, 2026-12-06).
- **NGHI NGỜ — có đổi nội dung hay không CHƯA XÁC MINH:** C chỉ đọc mở đầu/heading của `data-handling.md` và `privacy-and-credentials.md`, chưa so sánh chi tiết với tutor — có đổi nội dung hay không CHƯA XÁC MINH (C §5.8, 2026-12-06; xem thêm C §7.4: `data-handling.md` sửa 2026-11-10, sau 2026-11-07, chưa so sánh nội dung chi tiết với tutor §7.4). Spec v1 không khẳng định hai file này đã đổi hay chưa đổi so với bản tutor đọc.
- **Phần tutor còn đúng ở mức đã đọc:** §3.3 tutor (điều tuyệt đối không ghi) vẫn khớp hai file trên; §7.4 tutor về dữ liệu/quyền ở mức NGHI NGỜ vì chưa so sánh chi tiết (C §3, C §7.4).
- **Phạm vi lưu ý:** nghiên cứu pháp lý (ví dụ PDPD Việt Nam, Luật 91/2025/QH15 — nêu trong README nhóm này) là research, không phải tư vấn pháp lý, và không thuộc phạm vi lượt viết spec này (outline §9 không giao nghiên cứu PDPD); mục này chỉ ghi quy tắc data handling của Muse/connector, không kết luận về nghĩa vụ pháp lý của user.

## 9.6 Muse Mail + quyền riêng tư

- **Trỏ về hồ sơ D, không chép tên/địa chỉ/mã:** hồ sơ đầy đủ ở `~/workspace/musAI/nghien-cuu/2026-12-06-D-muse-mail-mailbox.md`. File spec chung này không chép tên user, địa chỉ mailbox đề xuất, handle hay mã xác minh nào (quy tắc không dữ liệu cá nhân thật trong `kien-thuc-chung/` — outline §1.6).
- **Muse Mail là gì:** hộp thư riêng của agent tại muse.ai, tách biệt với email của user; có cho user gói trả phí ở nước đủ điều kiện, đang mở dần, **không có trên confidential VM** (FACT — `~/docs/muse.md`, sửa 2026-12-05, qua C §2 và D §3, 2026-12-06). Chỉ mail worker mới gửi từ hộp thư này (D §4).
- **Trạng thái tài khoản này (đo 2026-12-06):** mailbox chưa tạo được — `mailbox get` và `mailbox check` đều bị chặn ở tầng eligibility tài khoản (`connector_manifest_account_not_eligible`, terminal, 2026-12-06 11:29–11:30); rào cản là tài khoản chưa đủ điều kiện (gói free, không có subscription), không phải bản thân domain `muse.ai` (FACT — D §0–§2). Đường mở duy nhất là nâng gói trả phí rồi chạy lại `mailbox get` (D §5–§6).
- **Việt Nam có đủ điều kiện không: CHƯA XÁC MINH** (D §5, 2026-12-06): `muse.md` chỉ nói "ở nước đủ điều kiện" mà không liệt kê danh sách nước; danh sách 4 nước ra mắt sản phẩm (US, Canada, Nhật Bản, Singapore) không phải danh sách nước đủ điều kiện dùng Muse Mail. Vì vậy ngay cả sau khi nâng gói trả phí, vẫn chưa chắc chắn 100% là tạo được mailbox — cần chạy lại `mailbox get` sau khi nâng cấp mới biết chắc.
- **VM này có phải confidential VM không: CHƯA XÁC MINH** (D §5): lỗi hiện tại là lỗi eligibility ở tầng tài khoản, không nhắc tới VM, nên rào cản đang thấy là tài khoản — nhưng không loại trừ được yếu tố VM cho tới khi tài khoản đủ điều kiện rồi thử lại.
- **Xác minh địa chỉ owner — quy tắc:** user tự xác minh trong Muse Mail settings bằng mã gửi tới địa chỉ đó; **agent không bao giờ gửi mã, hỏi mã hay xác minh thay user** (FACT — D §4/§6, theo `/opt/hatch/connectors/muse_mail/CONNECTOR.md`, 2026-12-06). Khi user nói đã xong, agent chạy `owners list` và chỉ báo thành công khi đúng địa chỉ đó ở trạng thái `ACTIVE` (D §6).
- **Quy trình tạo sau khi đủ điều kiện** (đề xuất địa chỉ + display name phải đưa ra hỏi user một câu ngắn và chờ yes rồi mới tạo; yêu cầu "tạo địa chỉ mail" không phải là phê duyệt cho địa chỉ được đề xuất): trỏ về D §6–§7, không chép lại vào spec này (D §6–§7).
- **Phương án thay thế hôm nay (trỏ về D §8, không chép chi tiết):** Gmail đã kết nối, dùng được ngay; Outlook chưa nối; hộp thư trên domain riêng chưa có MX nên chưa dùng được ngay.

## 9.7 Training opt-out — CHƯA XÁC MINH

- **Spec v1 không khẳng định.** Theo techsifted (nguồn thứ cấp), training mặc định bật, user tắt thủ công — cần kiểm chứng lại từ Help Center (CHƯA XÁC MINH — B §18 và B CHƯA XÁC MINH #16, 2026-12-06).
- Không có khẳng định nào khác về training opt-out trong các nguồn đã đọc cho lượt này (B lượt 2: 11 truy vấn search; C: docs nội bộ `~/docs/` — không có mục nào mô tả cơ chế training opt-out). Việc kiểm chứng từ Help Center thuộc lượt nghiên cứu sau, chưa làm trong lượt này.

## 9.8 Bug bounty + Amazon — CHƯA XÁC MINH độc lập

- **Bug bounty tới $300K cho VM escape** (CHƯA XÁC MINH — B §18, 2026-12-06: nguồn thứ cấp đơn lẻ là techsifted, chưa xác minh độc lập; B CHƯA XÁC MINH #15). Spec v1 ghi rõ là chưa xác minh, không trình bày như FACT.
- **Amazon chặn Muse mua hàng trên Amazon.com từ 09/2026** (CHƯA XÁC MINH — B §18, 2026-12-06: nguồn thứ cấp đơn lẻ là techsifted, chưa xác minh độc lập; B CHƯA XÁC MINH #15). Spec v1 ghi rõ là chưa xác minh, không trình bày như FACT.
- Cả hai khẳng định trên chỉ có một nguồn thứ cấp duy nhất trong lượt B; không có nguồn chính thức hay nguồn thứ cấp độc lập thứ hai nào xác nhận trong các nguồn đã đọc ngày 2026-12-06.

## CHƯA XÁC MINH

1. **Guidelines §3.4** "Respect the scope of approval" — nội dung chi tiết không nằm trong snippet trang gốc (B §5, 2026-12-06). Cần đọc toàn văn platform.muse.ai/docs.
2. **Toàn văn Guidelines §4 (từ 4.3 trở đi), §5 chi tiết, §6 chi tiết** — không nằm trong snippet; chỉ biết tên 3 giai đoạn review (risk assessment, tool review, end-to-end QA) (B §5; B CHƯA XÁC MINH #2).
3. **`~/docs/data-handling.md` (sửa 2026-11-10) và `~/docs/privacy-and-credentials.md` (sửa 2026-11-19) có đổi nội dung so với bản tutor đọc hay không** — C chỉ đọc mở đầu/heading, chưa so sánh chi tiết (C §5.8, NGHI NGỜ; C §7.4).
4. **Việt Nam có nằm trong "eligible countries" của Muse Mail không** — `muse.md` không liệt kê danh sách nước (D §5).
5. **VM này có phải confidential VM không** — ảnh hưởng tới việc Muse Mail có dùng được sau khi nâng gói hay không (D §5).
6. **Training opt-out** — training có mặc định bật và user tắt thủ công hay không; cần kiểm chứng từ Help Center (B §18; B CHƯA XÁC MINH #16).
7. **Bug bounty tới $300K cho VM escape** — nguồn thứ cấp đơn lẻ (techsifted), chưa xác minh độc lập (B §18; B CHƯA XÁC MINH #15).
8. **Amazon chặn Muse mua hàng trên Amazon.com từ 09/2026** — nguồn thứ cấp đơn lẻ (techsifted), chưa xác minh độc lập (B §18; B CHƯA XÁC MINH #15).
9. **Tuyên bố của Meta rằng Muse không thấy password / payment details; credentials nằm ngoài runtime của agent (surrogate token); one-time-use cards che số thẻ thật** — chỉ có nguồn thứ cấp (B §7, B §18), chưa đối chiếu nguồn chính thức trong `~/docs/`.
10. **Muse Secure VM + Sentinel ở mức nguồn chính thức** — chưa có nguồn chính thức trong `~/docs/`; hiện chỉ có nguồn thứ cấp nhiều nguồn khớp nhau + bài ra mắt 2026-09-08 cho Sentinel (B §7; C §6 #1; outline §2.1).
11. **Danh sách 15 connector của Muse for Small Business ở mức chính thức** — chỉ có nguồn thứ cấp (C §6 #2).
12. **Chi tiết đầy đủ của `~/docs/connectors.md` (§Action permissions, §Region availability, additional OAuth access)** — C chỉ đọc mở đầu/đoạn liên quan, chưa đọc toàn văn (C §4; C §5.7).

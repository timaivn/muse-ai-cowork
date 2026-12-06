# 2026-12-06 — D: Muse Mail — kiểm chứng mailbox `timai@muse.ai` + hồ sơ nâng cấp

- **Ngày đo:** 2026-12-06, các mốc 11:29 +07 (agent chính đo) và 11:30 +07 (lượt kiểm chứng này).
- **Vai trò file này:** kiểm chứng + lập hồ sơ + chuẩn bị sẵn bước tạo. KHÔNG tạo mailbox trong lượt này.
- **Nguồn đã đọc:** `/opt/hatch/connectors/muse_mail/CONNECTOR.md` toàn văn, `references/advanced.md`, `/opt/muse/skills/email-management/SKILL.md`, `~/docs/muse.md` (223 dòng, sửa 2026-12-05), §5.9 trong `~/workspace/musAI/nghien-cuu/2026-12-06-C-docs-noi-bo-va-tutor-diff.md`, `~/IDENTITY.md`, `~/USER.md`, memory_search về tên user và về yêu cầu ngày 2026-11-21.

## 0. Kết luận trước

- **Mailbox chưa tạo được hôm nay.** Rào cản là tài khoản chưa đủ điều kiện (user đang dùng gói free, không có subscription), không phải bản thân domain `muse.ai`.
- Lệnh kiểm chứng duy nhất trong lượt này, `mailbox check --handle timai`, trả về đúng lỗi chặn như `mailbox get`: `connector_manifest_account_not_eligible`, `terminal_for_attempt: true`. Dừng ở đó — không thử handle khác, không chạy `mailbox create`, không chạy lại `mailbox get`.
- **Đường mở duy nhất:** user nâng lên gói trả phí (subscription settings: https://muse.ai/subscriptions — link này chỉ dùng trong ngữ cảnh nâng cấp, xem §5), rồi chạy lại đúng quy trình tạo ở §6. Nhưng có một điểm chưa chắc chắn: `muse.md` chỉ nói "ở nước đủ điều kiện" mà không liệt kê danh sách nước; user đang ở Việt Nam, Việt Nam có đủ điều kiện hay không vẫn CHƯA XÁC MINH (xem §5).
- **Đề xuất để user duyệt khi đã đủ điều kiện:** địa chỉ `timai@muse.ai`, display name `TìmAI, on behalf of Phong` — user đã chọn tên "Phong" ngày 2026-12-06 11:43 (xem §7).
- **Dùng ngay hôm nay:** Gmail đã kết nối (xem §8). Outlook chưa kết nối. Hộp thư trên `timai.vn` chưa dùng được ngay vì chưa có MX.

## 1. Hai sự thật chặn đường (agent chính đo ngày 2026-12-06 11:29 +07 — không đo lại)

1. `/opt/hatch/bin/muse-mail mailbox get` → lỗi `connector_manifest_account_not_eligible`: "Muse Mail is not available for this account under current product eligibility. Reconnecting or retrying will not make it available. No connector credentials were read and no provider request was sent." — `terminal_for_attempt: true`. Theo `CONNECTOR.md`, lỗi khác `MAILBOX_NOT_FOUND` thì báo đúng như vậy, không được coi là "chưa có mailbox" để tạo mới.
2. `subscription-status status` → user KHÔNG có subscription (gói free). Usage: 100% of free weekly limit, reset Dec 8 lúc 11:59 +07. Additional tokens: 9% used (28B tokens left).
3. `~/workspace/muse-mail/` chưa tồn tại (chưa có `preferences.md`) — kiểm chứng lại trong lượt này: `ls` báo `No such file or directory`. Đây là file preferences cho mail worker khi gửi mail sau này, không phải điều kiện để tạo mailbox.

## 2. Kiểm chứng duy nhất trong lượt này: `mailbox check --handle timai`

Lệnh đã chạy 1 lần duy nhất lúc 11:30 +07 (handle `timai` là handle user từng xin ngày 2026-11-21):

```sh
/opt/hatch/bin/muse-mail mailbox check --handle timai
```

Kết quả nguyên văn (exit code 3):

```json
{"error":{"connector":"muse_mail","kind":"connector_manifest_account_not_eligible","message":"Muse Mail is not available for this account under current product eligibility. Reconnecting or retrying will not make it available. No connector credentials were read and no provider request was sent.","reconnect_available":false,"terminal_for_attempt":true},"status":"error"}
```

Đọc kết quả: đây là lỗi đủ điều kiện tài khoản, KHÔNG phải câu trả lời về handle có trống hay không. Tính khả dụng của handle `timai` vẫn CHƯA XÁC MINH — lệnh check không tới được bước kiểm tra handle vì bị chặn ở tầng eligibility trước đó. Không thử handle khác, không chạy `mailbox create`, không chạy lại `mailbox get` (đúng như giao việc; thử lại cũng không đổi kết quả vì lỗi ghi rõ "Reconnecting or retrying will not make it available").

## 3. Đính chính lịch sử 2026-11-21

Ngày 2026-11-21 ~16:54 +07, user xin tạo `timai@muse.ai` và được trả lời là "không tạo được vì muse.ai là domain của Meta", kèm 3 lựa chọn thay thế: thử đăng ký tài khoản Muse bằng địa chỉ đó (cần mã xác minh gửi tới chính hộp thư đó), gửi mail tới `timai@muse.ai`, hoặc tạo hộp thư công ty trên domain riêng `timai.vn` của user — lựa chọn khi đó vẫn chờ user (theo `memory/2026-11-21.md#L2995`).

**Đính chính:** cơ chế Muse Mail CÓ tồn tại. Theo `~/docs/muse.md` (sửa 2026-12-05): "Muse Mail — Your own email address at muse.ai, separate from the user's own email address. It is available to all users on a paid plan in eligible countries, is reaching more accounts gradually, and is not available on confidential VMs." Rào cản hiện tại là tài khoản chưa đủ điều kiện (chưa có gói trả phí), không phải bản thân domain `muse.ai`.

## 4. Muse Mail là gì (theo CONNECTOR.md + `muse.md`)

- Muse Mail là hộp thư riêng của Muse (agent), không bao giờ là tài khoản của user. Quản lý bằng `/opt/hatch/bin/muse-mail`. Skill Email (`/opt/muse/skills/email-management/SKILL.md`) quyết định khi nào đọc/gửi từ Muse Mail thay vì Gmail/Outlook của user.
- Chỉ mail worker mới gửi Muse Mail. Mọi agent khác (kể cả main agent, subagent, scheduled job) phải giao việc gửi/trả lời cho mail worker qua `mail.handoff`.
- User đọc, quản lý, xóa mail và mở settings Muse Mail trong app Muse; vị trí màn hình xem trong `~/docs/client-surfaces.md`.
- Địa chỉ có dạng `<handle>@muse.ai`. Handle: 3–32 ký tự (chữ thường, số, dấu `-`), bắt đầu và kết thúc bằng chữ hoặc số. `timai` (5 chữ cái) đúng định dạng handle.
- Địa chỉ sau khi tạo thì không đổi được; display name đổi được sau (`mailbox update --name '<display name>'` — chỉ khi user yêu cầu đổi).
- Muse Mail không tạo được địa chỉ nhận riêng (vd: cho newsletter, đăng ký dịch vụ, một vendor). Khi user hỏi địa chỉ nhận riêng thì nói rõ là không có.
- Xác minh địa chỉ owner: user tự xác minh trong Muse Mail settings bằng mã gửi tới địa chỉ đó; agent không bao giờ gửi mã, hỏi mã hay xác minh thay user.

## 5. Đường nâng cấp để mở được Muse Mail

Theo `~/docs/muse.md`:

- Muse có gói free với giới hạn sử dụng và các gói trả phí theo tháng (tự gia hạn), mua tại muse.ai, Apple App Store hoặc Google Play Store. Hạn mức làm mới theo lịch reset, không reset sớm, không tự reset được.
- Muse Mail có cho "all users on a paid plan in eligible countries", đang mở dần cho thêm tài khoản ("is reaching more accounts gradually"), và không có trên confidential VM.
- Gói trả phí (kể cả free trial) chạy Muse Wonder; gói free chạy Muse Spark. Runtime lượt này là Muse Spark 1.3.

**Link nâng cấp (chỉ ghi trong ngữ cảnh nâng cấp — đúng ngữ cảnh ở đây, vì câu hỏi là làm sao mở được Muse Mail):** subscription settings tại https://muse.ai/subscriptions. Theo `muse.md`, link này mở subscription settings trong app Muse và trên web; agent không thấy được trang đó nên chỉ gọi là subscription settings, không mô tả thêm. Giá gói Muse lấy từ skill `subscription_status`, không lấy từ web search — lượt này không trích giá nào.

**Điều kiện "eligible countries / mở dần" — kiểm chứng được tới đâu:**

- FACT: `muse.md` không liệt kê danh sách quốc gia đủ điều kiện (Research C §2 đã ghi: "Không có trong `muse.md`: … danh sách quốc gia đầy đủ"). Sản phẩm Muse ra mắt ở US, Canada, Nhật, Singapore (muse.md Quick Facts) — đó là danh sách nước sản phẩm có mặt, không phải danh sách nước đủ điều kiện dùng Muse Mail.
- CHƯA XÁC MINH: Việt Nam (nơi user đang ở, múi giờ Asia/Saigon) có nằm trong "eligible countries" cho Muse Mail hay không. Vì vậy, **ngay cả sau khi nâng gói trả phí, vẫn chưa chắc chắn 100% là tạo được mailbox** — cần chạy lại `mailbox get` sau khi nâng cấp để biết chắc. Đây là điểm cần nói rõ với user trước khi user trả tiền chỉ vì Muse Mail.
- CHƯA XÁC MINH: VM này có phải là "confidential VM" hay không (muse.md nói Muse Mail không có trên confidential VM; Research C ghi Confidential VM "cuối năm 2026" vẫn chưa tới hạn kiểm chứng). Lỗi hiện tại là lỗi eligibility ở tầng tài khoản (`connector_manifest_account_not_eligible`), không nhắc tới VM, nên rào cản đang thấy là tài khoản — nhưng không loại trừ được yếu tố VM cho tới khi tài khoản đủ điều kiện rồi thử lại.

## 6. Quy trình tạo mailbox sau khi đã đủ điều kiện (theo CONNECTOR.md — chưa chạy bước nào)

1. Chạy lại `mailbox get`:
   - Nếu trả về một mailbox: dùng lại mailbox đó, báo `email_address` của nó. Không tạo mới.
   - Nếu trả về `MAILBOX_NOT_FOUND` và user đã xin địa chỉ mail của riêng agent: chạy `mail.setup_card` (mở card cài đặt trong chat), truyền handle user đã chọn làm `handle`. Chỉ dùng `mailbox check` và `mailbox create` dưới đây khi kết quả của setup_card nói rằng chat này không hiện được card.
   - Nếu trả về `MAILBOX_TAKEN_DOWN` (mailbox bị vô hiệu do vi phạm chính sách): bỏ qua `mail.setup_card`, dùng `mailbox create` để thay thế.
   - Mọi lỗi khác: báo đúng lỗi như nó là, không coi là "chưa có mailbox".
2. `mailbox check --handle <handle>` để biết handle có trống không — không dùng `mailbox create` để dò.
3. Đề xuất đầy đủ địa chỉ `<handle>@muse.ai` kèm display name trong một câu hỏi phê duyệt ngắn, và **chờ user nói yes** rồi mới tạo. Yêu cầu "tạo địa chỉ mail" không phải là phê duyệt cho địa chỉ được đề xuất — chỉ bỏ qua bước đề xuất khi user đã duyệt đúng địa chỉ và đúng tên đó.
4. Chạy `mailbox create` đúng 1 lần, cho đúng địa chỉ user đã duyệt:
   ```sh
   /opt/hatch/bin/muse-mail mailbox create --handle <confirmed-handle> --name '<confirmed-name>'
   ```
   Chỉ truyền phần local part làm `--handle`; báo địa chỉ lệnh trả về. Sau xung đột hoặc kết quả không rõ, chạy lại `mailbox get` và hỏi user trước khi thử handle khác.
5. Sau khi mailbox đã tồn tại: chạy `owners list` và phân trang bằng `--after <cursor>` cho tới khi hết cursor. Lỗi hoặc danh sách chưa đủ nghĩa là trạng thái owner chưa biết.
6. Xác minh địa chỉ owner của user: user tự làm trong Muse Mail settings (nhập mã gửi tới địa chỉ đó). Khi user nói đã xong, chạy `owners list` và chỉ báo thành công khi đúng địa chỉ đó ở trạng thái `ACTIVE`. Khi user bỏ qua xác minh, làm nốt phần còn lại của setup và không nhắc xác minh trong các lần đọc inbox sau.
7. `~/workspace/muse-mail/preferences.md` chỉ được main agent ghi khi user yêu cầu đổi một preference bền vững (vd: chữ ký, giọng điệu) — không lưu địa chỉ, tên, handle hay alias của mailbox vào đó.

## 7. Đề xuất địa chỉ + display name để user duyệt (khi đã đủ điều kiện)

- **Địa chỉ đề xuất:** `timai@muse.ai` — handle `timai` là handle user tự chọn ngày 2026-11-21, đúng định dạng (5 chữ thường). Tính khả dụng của handle vẫn CHƯA XÁC MINH (xem §2).
- **Display name đề xuất (theo đúng công thức mặc định trong CONNECTOR.md):** `TìmAI, on behalf of Phong`
  - Phần tên agent: `TìmAI` — nguồn `~/IDENTITY.md` (Name: TìmAI).
  - Phần tên user: `Phong` — **user đã chọn ngày 2026-12-06 11:43** (bấm chọn "Phong" thay vì "Tuấn Phong" / "Phạm Tuấn Phong"). Trước đó memory ghi user là "Tuấn Phong" và "Phạm Tuấn Phong" (chủ thể domain phongpheo.com), mọi người gọi là "Phong"; `~/USER.md` đang trống hoàn toàn nên không có tên ưu tiên đã xác nhận trước lựa chọn này.
- Lưu ý: user đã yêu cầu tạo `timai@muse.ai` (2026-11-21 và lại ngày 2026-12-06 11:29) — nhưng yêu cầu tạo không phải là phê duyệt cho đúng địa chỉ + đúng display name này. Khi đã đủ điều kiện, vẫn phải đưa đề xuất trên ra hỏi user một câu ngắn và chờ yes rồi mới chạy `mailbox create`.

## 8. Phương án thay thế đã có sẵn hôm nay (không thực hiện phương án nào trong lượt này)

1. **Gmail (connector Gmail) — dùng được ngay.** `status` lúc 11:30 +07: `{"ok":true,"status":"connected"}`. Đây là mailbox riêng của user (không phải hộp thư của agent). Theo skill Email, "My inbox" / "my email" nghĩa là tài khoản đã kết nối này; gửi mail mới mặc định từ tài khoản đã kết nối của user trừ khi user chọn Muse Mail. Đọc/gửi/nháp qua `/opt/hatch/bin/hatch_gws_cli gmail` — mọi lần gửi vẫn cần user xem đúng nội dung rồi duyệt (approval card).
2. **Outlook Mail — chưa kết nối.** `--status` lúc 11:30 +07: `{"status":"not_connected","connection_required":true}` kèm `connect_url`. Muốn dùng thì user phải bấm link kết nối và đăng nhập bằng tài khoản Microsoft của mình; agent không tự kết nối thay được.
3. **Hộp thư trên domain riêng `timai.vn` — chưa dùng được ngay.** Theo khảo sát Cloudflare 2026-12-04 (ghi trong MEMORY.md): `timai.vn` không có DMARC, và 3 zone không có MX/SPF/DKIM/DMARC — tức chưa có hạ tầng nhận mail (MX) hoạt động cho domain này. Muốn có hộp thư `@timai.vn` thì phải dựng MX / dịch vụ mail cho domain trước, rồi mới tạo hộp thư; đó là một việc riêng, chưa làm trong lượt này.

## 9. Những gì KHÔNG làm trong lượt này

- Không chạy `mailbox create` (chưa có phê duyệt đúng địa chỉ, và tài khoản chưa đủ điều kiện).
- Không chạy lại `mailbox get` sau lần chặn terminal lúc 11:29 +07.
- Không thử handle nào khác ngoài `timai`.
- Không gửi mail nào, không xác minh địa chỉ owner thay user, không chạm vào mã xác minh nào.
- Không sửa file nào khác ngoài file này; không tạo `~/workspace/muse-mail/preferences.md`.

## CHƯA XÁC MINH

- Handle `timai` có trống không — lệnh check bị chặn ở tầng eligibility nên chưa tới bước kiểm tra handle.
- Việt Nam có nằm trong "eligible countries" của Muse Mail không (`muse.md` không liệt kê danh sách nước).
- Sau khi nâng gói trả phí, tài khoản này có được mở Muse Mail ngay không (mở dần — "reaching more accounts gradually" — có thể phải chờ thêm dù đã trả phí).
- VM này có phải confidential VM không (Muse Mail không có trên confidential VM).
- ~~Tên ưu tiên của user để đưa vào display name — ĐÃ CHỐT 2026-12-06 11:43: "Phong" (display name đầy đủ: `TìmAI, on behalf of Phong`).~~
- Giá các gói trả phí của Muse tại thời điểm nâng cấp (lấy từ skill `subscription_status` khi user hỏi, không trích từ web search).
- Outlook: user có tài khoản Microsoft nào muốn kết nối không — chưa hỏi.
- `timai.vn`: dịch vụ mail nào sẽ dùng cho MX (chưa chọn, chưa làm).

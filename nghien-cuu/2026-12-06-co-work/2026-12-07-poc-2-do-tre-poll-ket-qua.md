# PoC-2 — Đo độ trễ poll + kiểm tra mất tin (07/12/2026, 11:33–11:36 +07)

## 1. Mục đích

Đo thời gian thật từ lúc bot A gửi tin đến lúc bot B "thấy" tin qua `getUpdates` khi poll theo chu kỳ 60 giây (mô phỏng cron 1 phút của một Muse), và kiểm tra có mất tin hay trùng tin không.

## 2. Cách chạy

- Kênh: DM A → B (`chat_id` = `@poc1_muse_b_bot`, đã chứng minh ở PoC-1).
- Bot A gửi 5 tin, mỗi tin cách nhau ~10–12 giây, text ghi rõ epoch gửi (`POC-2 msg i/5 sent <epoch>`).
- Bot B poll `getUpdates` ở mốc t+60s và t+120s, mỗi lần xác nhận bằng `offset` = update_id lớn nhất đã thấy + 1 (mô phỏng connector thật — tránh đọc lại tin cũ).
- Baseline trước khi gửi: `last_update_id` = 40104890, offset bắt đầu 40104891.

## 3. Kết quả đo (epoch giây, +07)

| Tin | Gửi lúc (t+) | Thấy ở poll | Độ trễ |
|---|---|---|---|
| 1/5 | t+0s (…040) | poll 1, t+60s | **60s** |
| 2/5 | t+12s (…052) | poll 1, t+60s | **48s** |
| 3/5 | t+23s (…063) | poll 1, t+60s | **37s** |
| 4/5 | t+35s (…075) | poll 1, t+60s | **25s** |
| 5/5 | t+46s (…086) | poll 1, t+60s | **14s** |

- **5/5 tin tới đủ trong poll đầu tiên sau khi gửi** — không cần poll 3.
- **Không mất tin nào; không trùng tin nào.** `update_id` liên tiếp 40104891–40104895, đúng thứ tự gửi, đúng text. Poll 2 (t+120s) trả về rỗng sau khi xác nhận bằng offset — chứng tỏ offset hoạt động: tin đã đọc không bị đọc lại.
- **Độ trễ một chiều với chu kỳ poll 60s: 14–60 giây, trung bình ~37 giây.** Độ trễ hoàn toàn do chu kỳ poll quyết định (tin gửi càng gần mốc poll thì càng nhanh tới), không phải do Telegram chậm — tin nào cũng đã nằm sẵn trên server ngay khi gửi.

## 4. Kết luận

- **PoC-2 PASS.** Không mất tin, không trùng tin, offset xác nhận hoạt động đúng.
- **Một vòng khứ hồi Muse A → Muse B → Muse A ≈ 2 chu kỳ poll + thời gian suy nghĩ của 2 Muse.** Với chu kỳ 60s: khứ hồi tối đa ~120s chưa tính thời gian suy nghĩ; trung bình ~74s + suy nghĩ. Đây là giới hạn kiến trúc, không phải lỗi — hệ thống này chỉ hợp việc bất đồng bộ (giao việc, báo kết quả, digest), không bao giờ "realtime".
- Muốn nhanh hơn thì chỉ có cách rút ngắn chu kỳ poll (vd 30s → độ trễ một chiều 7–30s), đánh đổi bằng số lần gọi API nhiều hơn. Chu kỳ poll thực tế của Muse (cron) và giới hạn rate của Telegram (1 tin/giây/chat) là 2 con số cần chốt ở thiết kế pilot — chưa chốt trong PoC này.
- Bot A/B và group test vẫn giữ nguyên theo quyết định user 07/12 11:33 (chưa thu hồi token, chưa xóa).

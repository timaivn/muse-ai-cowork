# Giá gói Muse AI cho quyết định ngân sách P0-7 #4

Ngày tra cứu: 2026-12-07. Nguồn: nghiên cứu qua subagent (không mở được trực tiếp trang chính thức `muse.ai/subscriptions` trong phiên đó — các số dưới đây trích nguyên văn trang Help Center "About Muse subscriptions" của Meta qua nhiều nguồn thứ cấp độc lập, kiểm chứng chéo, nhất quán; lần kiểm tra gần nhất 27–30/11/2026). Trước khi trả tiền, đối chiếu lại trang Help Center + `muse.ai/subscriptions`.

## 1. Giá các gói (Muse bản consumer — app/trình duyệt, đúng loại tài khoản pilot dùng)

| Gói | Giá | Giới hạn token/tuần | Gọi điện/ngày |
|---|---|---|---|
| Free | $0 | Có giới hạn, Meta không công bố con số | Không công bố |
| Power | $20/tháng | 500 triệu token/tuần | 10 cuộc |
| Maximum | $100/tháng | 3 tỷ token/tuần | 20 cuộc |

- Tổng năm: Power $240/năm/người; Maximum $1.200/năm/người.
- Maximum đắt gấp 5 lần Power nhưng cho gấp 6 lần token.
- Giới hạn Free: bài ra mắt của Zuckerberg (08/09/2026) được Goldman Sachs trích là 100 triệu token/tuần, nhưng con số này không có trên trang Help Center của Meta — chỉ là mức được báo cáo, không phải cam kết chính thức.
- Có mục mua thêm token một lần (one-time purchase) theo Help Center, nhưng giá mua thêm chưa công bố (CHƯA XÁC MINH).
- Meta không công bố bảng quy đổi token → nhiệm vụ, nên mức tiêu thụ thật của mỗi pilot phải đo thực tế trong Phase 1, không tính được từ con số token.

## 2. Tính ngân sách cho pilot (để founder quyết #4)

Muse **không có gói team/doanh nghiệp, không có chiết khấu số lượng** — mỗi người là 1 subscription riêng, tính tiền theo đầu người:
- Pilot 3 người toàn Power: $60/tháng ($720/năm); 5 người toàn Power: $100/tháng ($1.200/năm).
- Pilot 3 người toàn Maximum: $300/tháng; 5 người toàn Maximum: $500/tháng.
- Hỗn hợp (founder Maximum + 4 người Power): $180/tháng ($2.160/năm).
- Phase 2 (12 người): toàn Power $240/tháng ($2.880/năm); toàn Maximum $1.200/tháng ($14.400/năm). Con số "$1.200" trong tài liệu 07 khớp đúng 12 × $100 Maximum/tháng — tức ước tính cũ đã dùng giá Maximum.
- Đề xuất: lấy **Power ($20/người/tháng) làm mức mặc định** cho pilot; chỉ nâng Maximum cho người dùng nặng nhất nếu đo thấy Free/Power không đủ.

## 3. Điểm chặn lớn nhất: Việt Nam chưa được mua

- Muse **chưa ra mắt tại Việt Nam, Meta chưa công bố ngày ra mắt**. Tính tới 05/12/2026 chỉ có đúng 7 nước: Mỹ (08/09), Canada (18/09), Nhật (23/10), Singapore (28/10), Mexico (05/11), Úc (17/11), Anh (24/11).
- Help Center của Meta ghi rõ: Muse và subscription "đang thử nghiệm giới hạn, chưa có ở mọi nơi"; muốn mua phải **đang ở nước mà Muse đã có mặt**, đủ 18 tuổi, đăng nhập bằng tài khoản Meta; quyền lợi có thể khác nhau theo vùng/tài khoản.
- Hệ quả cho quyết định #4: **về mặt chính thức, người ở Việt Nam chưa mua được subscription**. Tiền bạc chỉ là câu hỏi thứ hai — câu hỏi thứ nhất là pilot mua gói bằng cách nào. Đây khớp với điểm P0-1 đã ghi (ToS/truy cập CHƯA XÁC MINH, founder cho qua bằng quyết định).
- Gói Free ($0) không phải phương án dự phòng thực tế cho pilot: giới hạn Free không công bố con số, và tài khoản hiện tại đã đo được **dùng hết 100% hạn mức Free trong tuần vào 06/12/2026**.

**Founder quyết 07/12 ~14:40: bỏ qua SSOT/ADR về việc Muse tại Việt Nam — user đã dùng được MuseAI bình thường; không coi điểm "Việt Nam chưa được mua" ở trên là blocker cho P0-7 #4.**

## 4. Bẫy cần tránh

- **"MuseWork for Teams" (museai.im, $20/ghế/tháng, credit dùng chung) là sản phẩm KHÁC, không phải Muse của Meta** — không dùng giá của nó cho quyết định này.
- **Muse Code là sản phẩm khác** (coding agent) với giá riêng: Everyday $5, High $15, Power Usage $50, Maximum Usage $200/tháng — đừng lẫn với gói consumer Power $20 / Maximum $100.
- "Muse for Small Business" (Meta công bố 29/09/2026) chỉ là bộ skill + connector trong cùng Muse consumer, **không có giá riêng, không có ghế team, không có quản lý nhân viên** — không có trang chính thức nào của Meta nhắc tới team seats hay nhiều agent đặt tên (kiểm tra tới 13/10/2026).

## 5. CHƯA XÁC MINH

1. Giá $20/$100 có còn đúng hôm nay (07/12/2026) không — lần kiểm chứng độc lập gần nhất là 27–30/11/2026; không mở được trang chính thức trực tiếp trong phiên này.
2. Hạn mức Free chính xác là bao nhiêu token — Meta không công bố; 100 triệu/tuần chỉ là con số được báo cáo từ bài ra mắt.
3. Giá mua thêm token một lần là bao nhiêu — Help Center có nhắc tính năng này nhưng không công bố giá.
4. Khi nào Việt Nam được mua / có được mua từ Việt Nam không — chưa có ngày công bố; cách các tài khoản hiện tại đang truy cập từ Việt Nam vẫn là điểm P0-1 chưa xác minh trên giấy tờ.
5. Giá có thay đổi không — điều khoản của Meta giữ quyền thay đổi; không tìm thấy thông báo thay đổi giá nào.
6. Không có giá VND; phương thức thanh toán và quy đổi tiền tệ cho tài khoản Việt Nam chưa rõ.
7. Một nguồn theo dõi nhắc Brazil có thể là nước thứ 8 từ 03/12/2026 — chưa được xác nhận bởi các nguồn khác, không ảnh hưởng tới Việt Nam.

## Nguồn

- Meta Help Center — "About Muse subscriptions" (nguồn chính thức; trích nguyên văn qua các nguồn dưới — không mở trực tiếp được trang này trong phiên).
- `muse.ai/subscriptions` (trang nâng cấp chính thức — mở trực tiếp bị chặn trong phiên).
- SiftWire, "Muse AI Pricing" — kiểm tra trang chính thức 09/10/2026: https://siftwire.net/muse-ai/muse-ai-pricing/
- OneHuman, "Muse limits and pricing (Nov 2026)" — kiểm chứng 28–30/11/2026: https://onehuman.io/tools/muse
- Layer3Labs, "Meta Muse Pricing (2026)": https://www.layer3labs.io/guides/meta-muse-pricing
- Tech Insider, "Meta Muse AI Agent": https://tech-insider.org/meta-muse-personal-ai-agent-launch-2026/
- Built With Muse, "Which Countries Is Muse Available In? (2026)" — kiểm tra 26/11/2026: https://builtwithmuse.com/blog/muse-available-countries
- Built With Muse, "How to Use Muse in Vietnam" — kiểm tra 18/11/2026: https://builtwithmuse.com/blog/how-to-use-muse-in-vietnam
- Squad, "Meta Muse for Business: Connectors, Cost, and Team Limits" (khẳng định không có gói team): https://squad.so/resources/meta-muse-for-business
- TechCrunch 08/09/2026, CNBC 07/10 và 21/10/2026, Goldman Sachs 14/09/2026 (qua các nguồn trên).

**Tóm lại cho P0-7 #4:** ngân sách pilot nên chốt theo đầu người trên gói Power — **$60–100/tháng cho 3–5 người** — nhưng quyết định này kẹt ở chỗ Việt Nam chưa được mua chính thức; founder cần quyết hướng xử lý điểm đó trước khi chốt số tiền.

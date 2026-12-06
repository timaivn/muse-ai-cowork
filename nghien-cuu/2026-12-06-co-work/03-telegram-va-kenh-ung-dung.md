# 03 — Telegram & kênh ứng dụng: thực tế gì làm được, gì không

## 1. Sự thật về Telegram với Muse app [D]

| Câu hỏi | Trả lời |
|---|---|
| Muse có Telegram connector không? | **KHÔNG** — list connector chính thức (11–12/2026) không có Telegram; Telegram cũng không phải service có "official Muse connector" ở bất kỳ nước nào |
| Muse có vào group Telegram như bot được không? | **KHÔNG** — Muse không phải bot; không có Bot API mode; VM của Muse chạy browser nhưng đó là browser của **Meta cloud**, không phải cách đưa Muse vào Telegram của công ty |
| Muse có tự build Telegram connector được không? | **Có thể, nhưng không nên làm lõi** — custom connector = Muse gọi Telegram Bot API (sendMessage/getUpdates) như một service có API. Về mặt kỹ thuật là chạy được, nhưng: Meta không review; token quản lý trong Secure Credentials Store per-Muse; egress qua Sentinel (có thể bị hỏi duyệt); fragile khi Bot API đổi; **không có receiving realtime đáng tin** (Muse không chạy daemon 24/7 để poll getUpdates — crons trong VM là coarse-grained [U]) |
| WhatsApp? | **CÓ — native**: "Chat with your agent using the Muse app on mobile, desktop or **directly in WhatsApp**, by message or with voice mode" [D]. WhatsApp là kênh người↔Muse thật ở các nước launch (US/CA/MX/BR/UK…). **Nhưng**: 1-1 với Muse của chính mình, không phải group nhiều Muse, không phải bot-to-bot |

## 2. Kết luận: kênh nào cho cái gì

| Nhu cầu | Kênh | Cơ chế |
|---|---|---|
| Người ↔ Muse của mình (chat/lệnh/duyệt) | **Muse app / muse.ai / Mac app** (chính) · **WhatsApp** (kênh phụ, ở nước support) · Chrome Extension (khi làm việc trên web) | Native |
| Người ↔ người (nội bộ công ty, kể cả tại VN) | **Telegram group công ty** (như hiện tại) — con người nói chuyện với nhau, **không kéo Muse vào** | Con người tự relay lệnh vào Muse của mình qua app |
| Muse ↔ Muse (task/notify) | **Board + email bus** ([02] Pattern A/B); phase 3: **bus tự host + Telegram bot chỉ làm lớp THÔNG BÁO cho người** | Connector |
| Khách hàng ↔ công ty | Kênh hiện có của công ty (email/Zalo/website) — **Muse không tiếp khách trực tiếp**; Muse của nhân viên chỉ soạn draft, người gửi | Human-in-loop bắt buộc |

## 3. Nếu công ty vẫn muốn Telegram làm lớp notify/duyệt cho người (phase 3 — Pattern C)

Thiết kế duy nhất khả thi (và chỉ khả thi khi có hạ tầng):

```
[VPS Resonance] muse-bus (MCP server + API)
   ├── Tasks/messages board (hold/claim/evidence) — nguồn sự thật phụ, board chính vẫn ở Notion/Sheets
   ├── Telegram Bot (BOT CHỈ CHO NGƯỜI):
   │    ├── notify: task mới thuộc founder/dept X → post group + DM owner
   │    ├── duyệt: founder bấm nút trên Telegram để approve gate (không approve action
   │    │          Sentinel của Muse — approve ở đây chỉ là "duyệt task vào board",
   │    │          action thật vẫn Sentinel hỏi người sở hữu trong app Muse)
   │    └── digest: sáng post summary board, tối post kết quả tuần
   └── Mỗi Muse connect bus bằng **custom MCP connector** (Streamable HTTP,
        key per-Muse, nhập qua Secure Credentials prompt, scope narrow, revocable)
        — bus PHẢI reachable từ Meta cloud (public HTTPS + Traefik, IP allowlist
        không làm được vì egress Meta không cố định → token + rate limit + audit)
```

**Ràng buộc chấp nhận được**:
- Telegram **không phải kênh ra lệnh cho Muse** — lệnh thật vào bằng app Muse (người gõ) hoặc board/email. Telegram chỉ **thông báo + digest + duyệt cấp task/board**.
- Mọi action nhạy cảm (gửi mail, mua, cancel) **vẫn Sentinel hỏi người sở hữu trong app/WhatsApp** — không thể chuyển approval vào Telegram (Sentinel chỉ nói chuyện với client chính thức của nó [D]).
- Build + vận hành: VPS + bot + bus + review custom connector per-Muse — **chỉ khi fleet ≥ 8 người và A/B đã đủ kiểm chứng**.

## 4. Tại sao KHÔNG dùng browser automation để đưa Muse vào Telegram

- Muse VM có browser → về mặt lý thuyết Muse có thể mở Telegram Web và "làm như người". **Không làm**: (1) fragile — Telegram Web đổi UI là vỡ, không có SLA; (2) Sentinel egress sẽ hỏi/cho phép từng lần → experience rối; (3) ToS Telegram + Meta đều không rõ; (4) account Telegram của ai? Nếu là account cá nhân nhân viên → rủi ro ban; (5) audit trail lẫn vào lịch sử browser VM. **Chốt: không.**

## 5. Việc cần verify trước khi đóng gói kênh [U]

1. Tài khoản công ty đang ở nước nào → WhatsApp channel có bật không (chỉ nước launch có WhatsApp).
2. Voice mode hoạt động tiếng Việt không (nhân viên VN dùng voice?).
3. Chrome Extension: công ty có chính sách để Muse dùng Chrome cá nhân không (activity attribution = người dùng; logout account không muốn cho Muse trước).
4. Mac app computer-use: ai cần (operate app nội bộ trên Mac)? Permission posture?
5. Monitor trang availability + Help Center: VN/Singapore expansion + **Muse API enterprise** (business unit đã công bố, chưa có ngày).

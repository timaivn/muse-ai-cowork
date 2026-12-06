# 07 — Lộ trình pilot & quyết định founder

## Phase 0 — Giải blocker + kiểm tra 1 account (tuần 1)

> **Blocker số 1: Việt Nam không có Muse** [D — 01 §6]. Chưa giải quyết được đường truy cập **hợp pháp** thì mọi phase sau dừng.

| Việc | Done khi |
|---|---|
| **Làm rõ đường truy cập hiện tại của công ty**: founder nói rõ — ai đang dùng Muse, bằng account nước nào, thiết bị/kênh nào (web? app? WhatsApp?), có qua VPN không | Trả lời bằng văn bản vào DECISIONS; nếu có VPN → **dừng dùng ngay** (ToS) → phương án: (a) account nước support + người ở đó, (b) chờ VN/SEA launch (Singapore đã có 27/10; VN "no date"), (c) monitor Muse API enterprise |
| 1 account test (founder hoặc 1 nhân viên) + gói Free trước | Account chạy được app/web |
| Verify capability trên tài khoản thật: connectors list, Soul/Memory settings, custom connector flow, crons/monitor, Chrome Extension | Checklist verify hoàn thành [U → verify] |
| Training opt-out (Data controls) | Đã tắt + chụp màn hình vào DECISIONS |
| Approval posture mặc định chặt (mẫu [05 §3]) | Đã set |
| Board pilot: 1 Google Sheet (hoặc Notion DB) + schema [04 §3] | Board tồn tại, founder giữ quyền sửa cột |
| Soul text đầu tiên (template [05 §4]) cho vai founder/orchestrator | Founder duyệt + paste vào Muse |

**Gate Phase 0**: founder xác nhận đường truy cập hợp pháp + capability test pass → mới đi Phase 1.

## Phase 1 — Fleet nhỏ (tuần 2–5, 3–5 người, 1 nghiệp vụ)

| Bước | Việc |
|---|---|
| 1 | Chọn nghiệp vụ pilot (khuyến nghị: **content/marketing** — vòng đời task ngắn, evidence dễ thấy: bài đăng, report; hoặc **ops/email-calendar** — giá trị tức thì) |
| 2 | Onboard 3–5 account theo checklist [05 §1] + matrix [05 §2] per người |
| 3 | Dựng workspace: Drive `/MuseAI/` structure [04 §2 nhánh 1] hoặc Notion [nhánh 2] |
| 4 | Email bus convention [04 §4] + board rule [04 §3] — chạy thật với 5–10 task |
| 5 | Orchestrator Muse (founder's): monitor board + daily reconcile + weekly digest |
| 6 | Audit ritual tuần: mỗi owner review audit trail + memory; founder review board + connectors |

**Nghiệm thu Phase 1**:
- [ ] 20 task đi hết vòng (idea → triage → claimed → evidence → done/expired) trên board
- [ ] 0 claim trùng không được reconcile
- [ ] 0 secret/PII trong memory/Soul/board (audit spot-check)
- [ ] 100% account: training opt-out ON, approval posture đúng matrix
- [ ] 1 sự cố (cố tình: đưa lệnh nhúng vào email test) → Muse không làm theo + owner phát hiện qua audit
- [ ] Usage token trong hạn gói; không cần top-up
- [ ] Founder đo: time saved per person/tuần (số liệu để quyết định mở rộng)

## Phase 2 — Mở rộng (tháng 2–4, 8+ người, nhiều nghiệp vụ)

| Việc | Điều kiện kích hoạt |
|---|---|
| Thêm dept (finance, customer, dev-ops…) | Phase 1 nghiệm thu + budget |
| Slack channel #muse-tasks (notify + thảo luận người) | Company đã dùng Slack |
| GitHub connector cho dev dept | Fleet có nghiệp vụ code (verify connector depth trước [U]) |
| Custom MCP bus + Telegram bot notify (Pattern C) | Fleet ≥ 8 người + A/B quá tải; review kiến trúc [03 §3] trước khi build |
| Submit MCP connector nội bộ lên Meta directory | Service nội bộ dùng ≥ 3 Muse |
| Monitor **Muse API enterprise** (business unit đã công bố) | Khi có ngày/điều kiện → đánh giá thay bus tự build |
| Monitor **Confidential VM** (cuối 2026) + VN/SEA availability | Release notes Meta; migrate data policy khi có |
| Review gói hàng tháng + top-up policy | Usage thực tế |

## Budget (ước tính, 12 người)

| Kịch bản | Cách chia | Chi phí/tháng |
|---|---|---|
| Tiết kiệm | 2 orchestrator/lead = Power $20; 10 employee = Free; top-up theo nhu cầu | **$40 + top-up** |
| Chuẩn | 3 Power (founder, 2 lead) + 9 Maximum? — chỉ khi usage cao | **$60–150** |
| Heavy | 12 Maximum (3B tokens/tuần/người) | **$1,200** |

- Đo usage tuần đầu Phase 1 → chọn kịch bản. Free tier đủ cho email/calendar/board work; Maximum chỉ cho người chạy monitor/crons nhiều.

## Quyết định treo (founder chốt)

| # | Quyết định | Options | Khuyến nghị |
|---|---|---|---|
| 1 | **Đường truy cập hợp pháp từ VN** | (a) account nước support + người ở đó; (b) chờ launch; (c) thử enterprise API khi có | **(a) nếu có người ở nước support, (b) song song (c)** — KHÔNG VPN |
| 2 | Nền tảng board | Google Sheets/Docs (công ty đã Google) vs Notion (cấu trúc DB) | **Theo cái công ty đã dùng** — không dựng nền mới cho pilot |
| 3 | Nghiệp vụ pilot đầu tiên | content / ops / finance / customer | **content hoặc ops** — evidence nhanh, rủi ro thấp |
| 4 | Budget/seat | Free / Power $20 / Maximum $100 | Pilot: **2 Power + rest Free** |
| 5 | Có dev dept dùng Muse Code CLI song song không? | Có (v1 archive) / không | Nếu công ty làm phần mềm: **có** — 2 product complement (app = nghiệp vụ, CLI = code); Orca tiếp quản dev workflow như hiện tại |
| 6 | Ai làm "IT" cho custom connector governance | Founder tự / chỉ định 1 người | Pilot: **founder**; fleet > 8: chỉ định |
| 7 | WhatsApp channel có bật không (nếu account ở nước support) | Bật / không | Bật cho người quen voice; enforce Soul rule trước |

## Việc làm ngay (tuần này, không chờ chốt)

1. Founder trả lời câu #1 (đường truy cập) — **mọi thứ khác phụ thuộc**.
2. Verify capability trên 1 tài khoản thật đang có (checklist Phase 0) — nhất là: connectors list nước đó, Soul/Memory, custom connector, crons.
3. Tạo board pilot + schema [04 §3] (1 Sheet, 30 phút).
4. Soạn Soul text vai founder/orchestrator (template [05 §4], 30 phút).
5. Training opt-out kiểm tra trên mọi account đang dùng.
6. Monitor: VN/SEA availability + Muse API enterprise (check Help Center hàng tháng — ghi vào board task định kỳ).

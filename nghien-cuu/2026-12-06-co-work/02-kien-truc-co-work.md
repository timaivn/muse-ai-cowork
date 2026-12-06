# 02 — Kiến trúc co-work đúng thực tế Muse app

> Ràng buộc gốc: **1 account = 1 Muse cá nhân = 1 Muse Secure VM riêng. Không có team mode, không có cách native nào để 2 Muse nói chuyện với nhau** [D — security blog: "isolates each user's data from each other"; [T — so sánh Kasper/Helios: "Meta describes no way to run several agents, to let agents work together, or to share an agent with coworkers"].
>
> Cách duy nhất 2 Muse cộng tác được (nguyên văn bên thứ 3, 10/2026): **"a shared place both Muses reach, each with its own credentials"** — mỗi Muse dùng credentials riêng của người sở hữu, chạm vào cùng một nơi.

## 1. Dịch yêu cầu founder sang thực tế sản phẩm

| Yêu cầu founder | Thực tế trên Muse app | Kiến trúc v2 |
|---|---|---|
| "Mỗi MuseAI Account là 1 bot độc lập" | 1 account = 1 Muse **cá nhân**, hành động **danh nghĩa người sở hữu** (Gmail = mail của người đó, Slack = account của người đó) | "Bot" = Muse của từng người; **danh tính thật = người sở hữu**, không phải bot vô danh |
| "Hoạt động trên các VM museAI riêng" | **Muse Secure VM — Meta host, có sẵn theo sản phẩm**, không phải tự dựng | **Không có hạ tầng VM nào phải build** (khác v1 hoàn toàn) |
| "AI Agent co-work với nhau" | **Không native** — không message bus, không shared agent | **Shared-place patterns** (§2): board/email/MCP bus |
| "Mỗi nhân viên 1 MuseAI" | 1 nhân viên = 1 Meta account (18+, ở nước support) = 1 Muse = 1 VM | Chuẩn onboarding: 1 người 1 account, không dùng chung |
| "Phân cấp theo orchestrator chung" | **Không dispatch chương trình được** giữa các Muse | Orchestrator = **board + notify + người assign**; §3 |
| "Nghiệp vụ riêng" | Mỗi Muse có connector set + Soul/Memory theo vai → nghiệp vụ = **cấu hình per-account** | Connector matrix per role [05] |
| "Workspace chung" | Muse connect Drive/Sheets/Docs/Notion/Slack/GitHub… | **Shared board + artifacts** [04] |
| "Telegram" | Muse không phải bot, không vào group Telegram native | [03] |

## 2. Ba pattern co-work liên-Muse (chọn theo phase)

### Pattern A — Email bus (Gmail connector, phase 1, zero infra)

```
Founder's Muse (viết email task → gửi cho owner các Dept)
   → Gmail của owner nhận → Muse của owner đọc mail mới (connector đọc được mail)
   → owner's Muse làm việc (danh nghĩa owner) → reply email kết quả
   → về Gmail của founder → founder's Muse tổng hợp → notify founder
```

- **Ưu**: có sẵn ngay (mọi Muse connect Gmail là chạy được); bất đồng bộ; **người luôn thấy toàn bộ** (mail trong inbox owner); không cần hạ tầng.
- **Khuyết**: delay (poll mail + người duyệt); không có "claim task" chống 2 Muse làm trùng; attribution = email qua lại giữa 2 người, khó machine-parse.
- **Dùng cho**: điều phối tuần, giao việc giữa các dept, báo cáo.

### Pattern B — Shared board (Notion/Sheets/Slack connector, phase 1–2)

```
Board Task (Notion DB hoặc Google Sheet hoặc Slack channel #muse-tasks)
   ├── Founder's Muse: tạo task, đổi status, reconcile, escalate cho founder
   ├── Muse mỗi owner: MONITOR board (crons trong VM / "monitor things you care
   │    about") → thấy task thuộc vai mình → nhận (đánh dấu claim-by) → làm
   │    (danh nghĩa owner, qua connector của mình) → update kết quả + evidence
   └── Người: duyệt approval theo vai (Sentinel hỏi từng owner action của họ)
```

- **Ưu**: có cấu trúc (ID, status, assignee, evidence); chống trùng bằng convention **claim/hold** (1 task 1 người nhận — pattern Tokenrip: "a task one Muse starts is held so the other doesn't do it twice"); monitor/cron có sẵn trong VM [D].
- **Khuyết**: concurrent ghi = dễ conflict row/section → quy tắc **1 writer per row/section**, orchestrator Muse là người reconcile; không có transaction.
- **Dùng cho**: task board hằng ngày, sprint, monitoring loop.

### Pattern C — Self-hosted MCP bus (phase 3, có hạ tầng thật)

```
VPS (Resonance infra: Docker + Traefik) chạy MCP server:
   tasks API (create/claim/assign/status/evidence), messages, audit
   + Telegram bot (lớp người: notify + duyệt từ Telegram group)
Mỗi Muse: nhờ Muse build custom MCP connector trỏ vào bus
   (Streamable HTTP, key riêng per-Muse, nhập qua Secure Credentials prompt)
   → bus reachable TỪ METACLOUD (không phải chỉ từ laptop) [T]
```

- **Ưu**: gần "orchestration" nhất: task API thật, hold/claim thật, audit tập trung, Telegram cho người (human-only layer).
- **Khuyết**: **Meta không review custom connectors** → công ty tự review + key scoped/revocable; custom connector không có privsep; Sentinel vẫn gate egress (mọi call ra bus đều qua Sentinel — có thể bị hỏi duyệt nếu tainted); build + vận hành hạ tầng.
- **Dùng cho**: khi fleet > ~8 người và Pattern A/B không đủ; khi cần Telegram cho người.

**Khuyến nghị**: **Bắt đầu A+B** (song song, không cần hạ tầng) → đo 1 tháng → lên C nếu cần. C không bao giờ thay A/B (email + board vẫn là audit trail cho người).

## 3. Phân cấp (hierarchy) — bản honest

**Sự thật**: không Muse nào "ra lệnh" được Muse khác. Phân cấp thực tế = **con người + board + email**, Muse là bàn tay + mắt + ký thay người.

```
L0 FOUNDER (người)
   giữ mọi gate: duyệt task board, approve action tài chính/khách hàng,
   duyệt connector/policy, chọn gói
        ▲ notify (app/WhatsApp)          ▼ giao việc (email/board, qua người hoặc Muse viết thay)
L1 ORCHESTRATOR = Muse của founder
   viết plan vào board; monitor board + mail; tổng hợp status;
   KHÔNG tự merge/không tự chi/không tự đổi policy (Sentinel + người chặn)
        ▼ board/email
L2 DEPT = 1 Muse/người sở hữu dept (dev, content, finance, ops…)
   mỗi Muse: connector set theo vai + Soul theo vai + monitor board phần việc của mình
        ▼
L3 EMPLOYEE MUSE = Muse của từng nhân viên
   làm việc của chính người đó; nhận task từ board (claim) hoặc email
```

- **Orchestrator không dispatch** — nó *đề xuất* task lên board + *email* cho owner; **owner (người) hoặc Muse của owner nhận**. Đây là phân cấp "soft": quyền thật nằm ở người + connector permission của từng account.
- **Mỗi người tự duyệt action của Muse mình** (Sentinel hỏi người sở hữu, không hỏi founder) → founder chỉ gate những gì đi qua board/email/chi phí.
- **Audit tập trung**: board + mail + audit trail từng VM (owner tự review được Muse mình; founder review board).

## 4. Những gì KHÔNG làm được (chốt để không thiết kế vọng)

1. ❌ 2 Muse chat trực tiếp / call nhau (không API, không shared session).
2. ❌ Founder quản trị Muse của nhân viên từ xa (mỗi VM của mỗi người; **không có central console** — [T/D] permit.io: "Sentinel… has no view of the other agents").
3. ❌ Shared agent / agent dùng chung cho cả dept ("share an agent with coworkers" — Meta không mô tả cách).
4. ❌ Programmatic dispatch (`exec`, webhook vào Muse) — chưa có (chờ Muse API enterprise [U]).
5. ❌ Shared mailbox/helpdesk connector — khách hàng chung không gửi mail trực tiếp cho "dept Muse" được; luôn qua email người.
6. ❌ Telegram group chứa Muse như bot ([03]).
7. ⚠️ Cross-agent authorization: Sentinel chỉ trả lời "Muse này được làm X không", **không thấy** " Muse kia đã làm gì" → chống duplicate/foresight là việc board + convention.

## 5. Mapping vai trò → cấu hình (tóm tắt, chi tiết [04][05])

| Vai | Account | Connector tối thiểu | Board part | Approval posture |
|---|---|---|---|---|
| Founder/Orchestrator | 1 Meta account riêng (KHÔNG dùng account cá nhân) | Gmail, Calendar, Drive, (Sheets/Docs), Notion/Slack nếu company dùng | Toàn bộ board | Chặt nhất; tự action = approve mỗi lần |
| Dept lead | Account riêng theo người | + connector nghiệp vụ dept (write) | Section dept | Write connector = allow-per-action ban đầu |
| Employee | Account riêng | Gmail, Calendar, Drive, connector nghiệp vụ | Section cá nhân | Mặc định; read-only trước, write sau khi tin |
| Customer-facing (nếu có) | Account riêng, người trực | Gmail (read), Notion/Docs (knowledge) | Knowledge base | **Read-only + draft; gửi = approve từng cái** |

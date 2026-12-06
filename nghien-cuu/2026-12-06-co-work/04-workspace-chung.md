# 04 — Workspace chung: đặt ở đâu, tổ chức thế nào

> Trả lời câu hỏi founder: *Google Drive hay nền tảng nào?* — **Câu trả lời v2: Drive chỉ là một phần; phần "task board + spec" nên là nền tảng có cấu trúc — Notion hoặc Google Sheets/Docs — chọn theo cái công ty đã dùng.** Mọi ứng viên dưới đây đều **connect được native** với Muse (không cần custom connector) [D].

## 1. Dữ liệu ưu tiên: Google Workspace (research 12/12/2026 — founder: ưu tiên trước, data xác nhận)

### Độ phổ biến

| Chỉ số | Google Workspace | Microsoft 365 | Nguồn/ngày |
|---|---|---|---|
| **Email hosting tại Việt Nam** (BuiltWith, tính theo website) | **55.1%** | 27.2% (Zoho 17.6% "others") | BuiltWith Trends 10/2026 (HACKED24) |
| Toàn bộ Đông Nam Á | Thái 67.3% · Nam Triều Tiên 79.4% · Ấn Độ 58.4% · Malaysia 55.2% · Singapore 52.3% | Đều thua Google | Cùng nguồn |
| Mailbox provider toàn cầu (Tranco top 1M) | **21.8%** | 16.8% | 07/2026 |
| 6sense Office Suites (tracked domains) | **73.4%** | 16.4% | 09/2026 |
| Spend share (Cledara SaaS) | **#1 — 7.53%** | #3 — 6.52% | 09/2026 |
| Micro-business (0–9 nhân viên) | Dominant — 1.02M công ty trên 6sense | Bands ≥11 người mới thắng (72–87%) | 09/2026 |

- **Notion tại Việt Nam**: "chưa phổ cập đại trà như Google Workspace"; mạnh trong Gen Z/creator/startup từ 2023; "khó thay thế Google Drive hoàn toàn" [T — Bean JP fact-check].
- Guidance SMB Việt Nam: "đội ngũ thuần web, làm việc chủ yếu trên trình duyệt, cộng tác real-time → Google Workspace"; chỉ khi cần Excel macro/VBA nặng + đối tác gửi Word/Excel nhiều → M365 [T — Digi43 03/2026, FPT Corp 11/2026].
- **Chốt: Google Workspace là nền tảng workspace chung ưu tiên** (founder confirmed 12/12/2026 + data). Notion = fallback khi Sheets board hết dùng (Phase 2 re-evaluate).

### Độ sâu connector Google của Muse (verify 12/12/2026 từ docs + in-app check [T/D])

| App | Muse làm được | Nguồn |
|---|---|---|
| **Google Sheets** | **Live từ launch day 08/09/2026**; read + update cells; append rows; create new Sheets; build trackers; tính toán (total, so sánh tháng); đọc range bất kỳ; **approvals "ask me" = mỗi edit chờ người tap** | builtwithmuse 10/25/2026; web app in-app check 10/15/2026: **54 connectors** |
| **Google Docs** | Read + edit documents (dưới Google Workspace API rules) | drewmailen directory (weekly updated); getmusehelp |
| **Google Drive** | Find + open files (native); upload/create **cần verify [U]** trên tài khoản thật — route MCP bên 3 (Ryze) có 7 tools drive.file scope, không delete | postfa.st; AnythingMCP; get-ryze 11/18/2026 |
| **Google Slides, Forms** | Live (listed in in-app directory) | postfa.st 09/21/2026 |
| **Gmail** | Read + send (approve từng send); **nhiều tài khoản Gmail + nhiều calendar**; label/unsubscribe/trash | usecarly update 09/29; walkthrough 10/09 |
| **Google Calendar** | Create/update/delete events; **push update tự động khi lịch đổi** (connector chủ động share info) | walkthrough 10/09; Help Center |
| **Google Tasks, Contacts** | Listed | WindowsClub 11/10 |

- **Compliance**: "use of information received from Workspace APIs will adhere to the **Google User Data Policy, including the Limited Use requirements**" [D — Muse Help Center] → board/spec không chứa dữ liệu user bị cấm dùng (quảng cáo/sell); task board nội bộ OK.
- **Artifacts pipeline**: Muse tạo file (PDF/DOCX/XLSX/CSV/images/code/web tool) → lưu **Library tab** trong app; upload file cho Muse đọc được; **không share ai trừ khi người dùng bật** [T — Meta official guide 11/24/2026] → owner export artifact từ Library vào Drive `/MuseAI/02-ARTIFACTS/`.

## 2. Cấu trúc workspace chốt (Google Workspace)

```
Google Drive: /MuseAI/  (shared folder hoặc shared drive; founder = owner)
├── 00-BOARD/
│   └── TASK-BOARD (Google Sheet)       ← nguồn sự thật task (schema §3)
│        ├── Tab "Board"   — task rows hiện hành
│        ├── Tab "Archive" — done/expired > 30 ngày (orchestrator move monthly)
│        └── Tab "Log"     — quyết định gate (ai duyệt, khi nào)
├── 01-SPECS/                            ← Google Docs: spec dài, playbook per nghiệp vụ
├── 02-ARTIFACTS/                        ← output: báo cáo, slide, hình (owner export từ Library)
├── 03-SOUL/                             ← text Soul chuẩn per vai trò (founder duyệt, PR-style review)
├── 04-DECISIONS/                        ← quyết định, đánh số, không re-litigate
└── 05-CONNECTORS.md (Docs)              ← inventory custom connectors + key owner + review dates
```

**Quyền sửa theo folder**: Board = mọi người edit (claim convention §3) · SPECS = dept lead edit · 03-SOUL + 04-DECISIONS = **chỉ founder edit** · 02-ARTIFACTS = mỗi người ghi vào subfolder mình (`/content/`, `/finance/`…).

- Mỗi Muse connect bằng **account Google của người sở hữu** (credential per-person; không service account dùng chung — Sentinel + audit trail rõ theo người).
- **Fallback Notion**: chỉ khi Sheet board hết cấu trúc (relation, rollup, view per-dept) hoặc fleet >15 người — đánh giá lại Phase 2.

## 3. Task Board schema (áp cả 2 nhánh)

| Cột/Field | Quy tắc |
|---|---|
| `ID` | `TASK-NNN` — orchestrator Muse cấp, tăng dần, **không tái sử dụng** |
| `Title` | 1 dòng, imperative ("Soạn kế hoạch content tuần 3") |
| `Dept/Role` | `dev` / `content` / `finance` / `ops` / `customer` / `orchestrator` |
| `Assignee` | **Tên người sở hữu Muse** (vì Muse hành động danh nghĩa người) |
| `Status` | `idea → triage → assigned → claimed → in-progress → review → done / expired / blocked` |
| `Claim-by` | `Tên + ngày giờ` — chống 2 Muse nhận trùng: **claim trước khi làm**; orchestrator Muse reconcile 1 lần/ngày |
| `Spec` | Link Docs/Notion page (task > 5 dòng thì spec nằm ở page, board chỉ link) |
| `Evidence` | Link/citation chứng minh done (file artifact, screenshot, số liệu) — **"done" không có evidence = không tính** |
| `Gate` | `none / founder / dept-lead` — gate nào cần duyệt trước khi chuyển status tiếp |
| `Updated` | Timestamp + ai update |

**Quy tắc ghi đồng thời** (concurrent write):
1. **1 writer per row**: chỉ Muse của assignee + orchestrator Muse được sửa row đó; người khác để lại comment/ghi vào cột `Notes`.
2. Orchestrator Muse **chỉ thêm/xoá task + đổi status theo kết quả evidence**, không sửa nội dung task của người khác.
3. Xung đột (2 Muse claim cùng 1 task trong ngày) → **claim đầu (timestamp) thắng**, Muse sau tự chuyển task thành task mới liên quan hoặc báo orchestrator.
4. Mọi task `gate: founder` → founder duyệt trong app Muse/board (Sentinel hỏi người; board chỉ ghi quyết định).

## 4. Email bus — quy tắc (Pattern A, [02])

- Subject convention: `[MUSE-TASK-NNN] <title>` — máy-parse được, người tìm được.
- 1 email = 1 task/reply; **không thread dài quá 5 email** → chuyển sang board/spec.
- Nội dung email: title, spec link, deadline, evidence yêu cầu, gate. **Không gửi PII khách hàng/secrets trong email** (email đi qua nhiều hệ thống + inference).
- Owner's Muse đọc mail mới (connector) → phản hồi trong 1 ngày làm việc; quá → orchestrator escalate founder.

## 5. Artifacts & export

- Output (báo cáo, slide, bảng tính) → **Drive `/MuseAI/02-ARTIFACTS/`** (hoặc Notion Artifacts DB) — mỗi artifact đặt tên `YYYY-MM-DD_<dept>_<tên>.<ext>`.
- Muse export qua connector của **owner** (danh nghĩa owner) → audit trail rõ ai làm.
- **Không bao giờ** cho Muse ghi đè file người đang giữ bản quyền nội dung (quy tắc: Muse tạo file mới, không sửa file người unless được ask rõ — đưa vào Soul text).

## 6. Nếu fleet có nghiệp vụ code (dev dept)

- GitHub connector (Muse đọc/ghi issues, PR — mức độ chi tiết của connector **cần verify [U]** trên tài khoản thật: đọc issue? comment? tạo PR?).
- Dev vẫn dùng **Muse Code CLI / Orca** như công cụ dev chuyên dụng (v1 archive còn đó) — Muse app không thay được dev workflow (không có terminal/worktree/CI trong app consumer; VM Muse có biên dịch code + sub-agents nền nhưng không phải dev environment thật).
- Board task dev: GitHub Issues (code) + Notion/Sheets board chung (fleet) — 2 nguồn, orchestrator reconcile.

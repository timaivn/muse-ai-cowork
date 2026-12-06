# MuseAI Co-Work — bộ spec v2 (app/browser, 2026-12-06)

> **v2 rewrite**: v1 (`_archive-v1-muse-code/`) dựng trên giả định sai — tưởng "MuseAI" là **Muse Code CLI** chạy trên VPS tự dựng. Founder confirmed: đối tượng là **Muse app/browser** (consumer personal agent của Meta, chạy trên **Muse Secure VM do Meta host**). Toàn bộ cơ chế dispatch/CLI/subagent trong v1 không áp dụng được → v1 chỉ tham khảo, v2 thay thế.
>
> Nhãn bằng chứng: **[D]** docs chính thức Meta/press (muse.ai, ai.meta.com, about.fb.com, Help Center, security blog) · **[T]** test/thực tế từ nguồn bên thứ 3 (walkthrough, review) · **[U]** chưa verify, cần kiểm tra trên tài khoản thật.

## Index

| # | File | Nội dung |
|---|---|---|
| 01 | [muse-app-ban-chat.md](01-muse-app-ban-chat.md) | Sự thật về sản phẩm: Secure VM, Sentinel, connectors, browser, pricing, **availability 8 nước — Việt Nam KHÔNG có** |
| 02 | [kien-truc-co-work.md](02-kien-truc-co-work.md) | Kiến trúc co-work đúng thực tế: không có team mode → "shared place" patterns, phân cấp orchestrator không dispatch được |
| 03 | [telegram-va-kenh-ung-dung.md](03-telegram-kenh-ung-dung.md) | Telegram: Muse KHÔNG phải bot, không vào group Telegram được; kênh thật = app/web/WhatsApp; Telegram chỉ làm lớp người qua bus tự host |
| 04 | [workspace-chung.md](04-workspace-chung.md) | Workspace chung: Google Workspace vs Notion vs Slack vs GitHub — recommendation + task board schema |
| 05 | [connector-va-skills.md](05-connector-va-skills.md) | Connector matrix theo vai trò, permission levels, Soul/Memory chuẩn hoá, custom connector governance, MCP |
| 06 | [bao-mat-phan-quyen.md](06-bao-mat-phan-quyen.md) | Sentinel enforce được gì / không; policy công ty; ToS/availability compliance (VPN = vi phạm); incident runbook |
| 07 | [lo-trinh-pilot.md](07-lo-trinh-pilot.md) | 3 phase + checklist + budget + **5 quyết định founder cần chốt** |

## Executive summary — 5 sự thật định hình kiến trúc

| # | Sự thật | Hệ quả |
|---|---|---|
| 1 | **Mỗi account = 1 Muse cá nhân trên 1 Muse Secure VM riêng** (Meta host, cách ly hoàn toàn, 18+) | "VM museAI riêng" = có sẵn theo sản phẩm, **không phải tự dựng VPS**. Không có team mode, không share agent giữa đồng nghiệp [D] |
| 2 | **Không có cơ chế native để 2 Muse nói chuyện với nhau** — Meta "describes no way to run several agents, to let agents work together" | Co-work = **"shared place both Muses reach, each with its own credentials"**: Gmail bus, shared board (Notion/Sheets/Slack), hoặc self-hosted MCP bus [D] |
| 3 | **Muse KHÔNG phải Telegram bot** — không có Telegram connector, không vào group Telegram như bot được | Telegram chỉ có thể làm **lớp thông báo cho người** qua bus tự host (phase 3); kênh người↔Muse thật = app/web/WhatsApp [D] |
| 4 | **Việt Nam KHÔNG trong 8 nước có Muse** (US, Canada, Japan, Singapore, Mexico, Australia, UK, Brazil — 12/2026); đăng ký VN bị chặn; **dùng VPN vi phạm ToS**. → **Founder confirmed 12/12/2026: dùng được qua browser** (account đang chạy) | Ghi vào DECISIONS: account ở nước nào, ai sở hữu, verify 18+, cam kết không VPN; re-check availability + Muse API enterprise hàng tháng [D][V-founder] |
| 5 | **Sentinel** = permission authority độc lập trong VM: control mọi egress + approval, credentials không bao giờ qua model (surrogate tokens), tainted-egress tracking | An toàn nền **mạnh hơn mọi kiến trúc tự build** — nhưng Sentinel **không thấy các Muse khác** trong fleet → governance cross-agent là việc công ty [D] |

## Quyết định kiến trúc v2 (khác v1 hoàn toàn)

| Khía cạnh | v1 (SAI — Muse Code CLI) | v2 (ĐÚNG — Muse app) |
|---|---|---|
| Runtime | VPS tự dựng + `muse` CLI + tmux + bubblewrap | **Muse Secure VM do Meta host** — không hạ tầng, không SSH |
| Dispatch | `muse exec` / SSH / subagents native | **Không dispatch được** — board + email bus + người assign |
| Orchestrator | Agent chia task chương trình được | Muse của founder = **người viết board + monitor + notify**; assign qua người/email |
| Telegram | Bot-to-bot `/task@Bot` | **Bất khả thi native** — chỉ bus tự host làm lớp người (phase 3) |
| Workspace | GitHub org = SSOT | **Google Workspace = nền tảng ưu tiên trước** (founder confirmed 12/12/2026 + data VN: 55.1% email hosting vs M365 27.2%): Sheets = board, Docs = spec, Drive = artifact; Notion chỉ khi Sheets hết dùng |
| Skills | Skill pack + agents.json | **Soul/Memory settings per Muse + custom connectors/skills Muse tự build trong VM** |
| Security | Tự enforce (whitelist, branch protection) | **Sentinel enforce sẵn** + policy công ty (connector minimization, approvals, audit) |
| Chi phí | VPS + subscription CLI $5–200 | **Free (weekly limit) / Power $20 / Maximum $100 mỗi seat** + token top-up |

## Việc founder cần chốt trước khi build (chi tiết [07](07-lo-trinh-pilot.md))

1. ~~Đường truy cập hợp pháp từ Việt Nam~~ → ✅ **CONFIRMED (12/12/2026): dùng được qua browser**. Việc còn lại: ghi account nước nào / ai sở hữu / verify 18+ / cam kết không VPN vào DECISIONS (compliance record).
2. ~~Nền tảng công ty đang dùng~~ → ✅ **CONFIRMED: Google Workspace ưu tiên trước** (12/12/2026). Data hỗ trợ: VN 55.1% email hosting (vs M365 27.2%), dominant ở micro-business; Notion VN chưa đại trà. Chi tiết [04](04-workspace-chung.md).
3. Fleet này làm **nghiệp vụ gì** (email/lịch/lịch hẹn/monitoring/small-business) — hay có cả **dev** (khi đó Muse Code CLI là công cụ bổ sung riêng, v1 archive còn đó)?
4. Budget/seat: Free ($0, ~100M tokens/tuần) · Power ($20, 500M/tuần) · Maximum ($100, 3B/tuần)?
5. Vai trò nào đi trước (khuyến nghị: founder + 1 nghiệp vụ rõ ràng nhất).

# Đánh giá kiến trúc "AI Agent Co-work" cho MuseAI (bộ tài liệu zip, spec v2)

- **Chủ đề:** đối chiếu bộ tài liệu "AI Agent Co-work" (8 file, user gửi ngày 2026-12-06, đã giải nén) với spec MuseAI v1 (10 nhóm `kien-thuc-chung/`) và nghiên cứu giải pháp team ngày 2026-11-30.
- **Ngày tra cứu / đánh giá:** 2026-12-06.
- **Trạng thái:** nghiên cứu + đánh giá — KHÔNG deploy, KHÔNG cài đặt, KHÔNG cron, KHÔNG push, KHÔNG publish, KHÔNG liên hệ ai trong lượt này. Mọi bước triển khai đều cần user phê duyệt riêng sau (R2).
- **Nguồn chính đã đọc (đọc toàn văn, không trích từ tóm tắt):**
  - Bộ tài liệu zip tại `~/workspace/musAI/nghien-cuu/2026-12-06-co-work/`: README.md (48 dòng), 01-muse-app-ban-chat.md (124), 02-kien-truc-co-work.md (108), 03-telegram-va-kenh-ung-dung.md (55), 04-workspace-chung.md (96), 05-connector-va-skills.md (87), 06-bao-mat-phan-quyen.md (72), 07-lo-trinh-pilot.md (81) — tổng 671 dòng.
  - Spec v1 `~/workspace/musAI/kien-thuc-chung/*/2026-12-06-spec-day-du.md` (10 file, 1.549 dòng), đọc toàn văn cả 10 file.
  - `~/workspace/musAI/GLOSSARY.md` + `~/workspace/musAI/AGENTS.md` (quy ước nhãn FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH; "custom skill" = cơ chế nội bộ của VM này, không phải tính năng cài đặt chính thức của Meta — D-Q1, 2026-12-06 12:18).
  - Nghiên cứu giải pháp team 2026-11-30 trong `~/MEMORY.md`: MuseAI là personal-only — không có team workspace, admin controls hay business data terms theo docs Meta; hướng đã chọn lúc đó là connector-first, Google Drive làm workspace chung / source of truth, Muse làm reasoning layer; 3 lựa chọn đang chờ user (1 Google-only, 2 Google + Asana/Notion, 3 Google + GitHub); trang giải pháp 'MuseAI cho Team - Giải pháp Workspace chung' đã xây theo hướng connector-first.
- **Quy ước nhãn:** FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH (theo GLOSSARY + AGENTS.md của musAI). Verdict mỗi khối: **KHẢ THI** (có nguồn trong spec/docs) / **MÂU THUẪN** (ghi cả hai phía + nguồn, không tự chọn một bên) / **CHƯA XÁC MINH** (ghi bước kiểm chứng đề xuất).
- **Ví dụ trong file này dùng dữ liệu giả và được ghi rõ là ví dụ.** Không có dữ liệu cá nhân thật, không secret/token/mã xác minh nào trong file.
- **KHÔNG sửa 8 file gốc** của bộ tài liệu zip (tài liệu user gửi).

## 0. Bối cảnh: spec v2 sửa sai lầm của v1

- Bộ zip tự nhận là "spec v2" (app/browser). v1 của bộ này xây trên giả định sai — rằng "MuseAI" là **Muse Code CLI** trên VPS tự dựng; founder đã xác nhận mục tiêu là **app/browser Muse** (personal agent, Muse Secure VM do Meta host). Cơ chế v1 (dispatch/CLI/subagent) không áp dụng cho app/browser; v1 chỉ còn giá trị tham khảo (FACT — README của zip).
- Ý này **khớp** spec v1: spec v1 phân biệt rõ app Muse cá nhân với Muse Code CLI là sản phẩm khác (GLOSSARY: "Muse Code — coding agent CLI của Meta — sản phẩm KHÁC app Muse cá nhân"), và nhóm 02 mô tả VM do Meta host (NGUỒN-THỨ-CẤP). Verdict: **KHẢ THI** — v2 đi đúng hướng, loại bỏ giả định sai của v1.

## 0.1 Cờ cảnh báo về ngày tháng trong bộ zip — ĐỌC TRƯỚC KHI TIN BẤT KỲ "ĐÃ XÁC NHẬN" NÀO

- Bộ zip nhiều lần ghi "Founder confirmed 12/12/2026" (vd: browser access hoạt động; Google Workspace là ưu tiên) và các lần kiểm tra ghi ngày 05/12/2026.
- Hôm nay là **2026-12-06**. Một xác nhận ghi ngày 12/12/2026 **không thể đã xảy ra** tính tới hôm nay.
- Quy tắc áp dụng trong toàn bộ file này: mọi khẳng định trong zip gắn ngày 12/12/2026 hoặc "founder confirmed" với ngày đó được xử lý là **CHƯA XÁC MINH / chưa thể xác minh hôm nay**, không phải FACT đã chốt. Các khẳng định đó được ghi lại đúng nguyên văn kèm cờ này ở từng mục liên quan (đặc biệt §4 và §7), không xóa khỏi hồ sơ nhưng không dùng làm cơ sở cho quyết định triển khai cho tới khi founder xác nhận lại bằng lời của chính mình ở thời điểm hiện tại.
- Đây là vấn đề của bộ tài liệu, không phải của spec v1 — spec v1 không có khẳng định nào ghi ngày tương lai.

## 1. Tóm tắt từng file (3–5 dòng/file) + map sang spec 01–10

### README.md (48 dòng) — bản đồ bộ tài liệu
- Giới thiệu bộ 8 file là "spec v2" cho Muse app/browser, nêu rõ v1 sai giả định (Muse Code CLI trên VPS tự dựng) và v2 sửa lại theo app/browser.
- Liệt kê mục đích từng file 01–07 và cách đọc: đọc theo thứ tự, mỗi file độc lập kiểm chứng được.
- Nêu nguyên tắc xuyên suốt: 1 tài khoản = 1 Muse cá nhân = 1 Secure VM; không có team mode; co-work chỉ qua "nơi chung" mà các Muse cùng chạm tới.
- Map spec: nhóm **01** (tổng quan sản phẩm, 1 tài khoản = 1 VM) + nhóm **10** (phương pháp, lịch sử tài liệu). Verdict: **KHẢ THI** — khung đọc khớp spec v1; riêng các "founder confirmed 12/12/2026" trong bộ này xem §0.1 (CHƯA XÁC MINH).

### 01-muse-app-ban-chat.md (124 dòng) — bản chất app Muse
- Khẳng định: Muse là personal agent; 1 tài khoản = 1 Muse = 1 Secure VM do Meta host, cách ly hoàn toàn, 18+; không có team mode, không có cách native để 2 Muse nói chuyện với nhau.
- Liệt kê các nước Muse có mặt: 8 nước (US, Canada, Nhật, Singapore, Mexico, Úc, Anh, Brazil — mốc 08/09/2026 → 03/12/2026); **Việt Nam KHÔNG nằm trong danh sách**; đăng ký từ VN bị chặn; dùng VPN vi phạm ToS (nguy cơ bị ban + mất dữ liệu VM).
- Mô tả app/web: chat, Feed, Ideas, Goals, Library, artifact/Space, subagent, cron/hook; browser access hoạt động (ghi "founder confirmed 12/12/2026" — xem §0.1).
- Map spec: nhóm **01** (§1.1–§1.2: 1 user = 1 VM; §1.6: Muse Mail; §1.7: Small Business), nhóm **02** (Secure VM + Sentinel, mức NGUỒN-THỨ-CẤP), nhóm **03** (subagent, cron/hook, memory), nhóm **07** (Space = web artifact; thiết bị). Verdict: **MÂU THUẪN** về Việt Nam (xem §2.1); **KHẢ THI** về bản chất 1 tài khoản = 1 VM; **CHƯA XÁC MINH** về browser access "đã xác nhận" (ngày tương lai, §0.1).

### 02-kien-truc-co-work.md (108 dòng) — ba mẫu co-work
- Ba mẫu: **A — Email bus** (Gmail connector, phase 1, zero hạ tầng); **B — Shared board** (Notion/Sheets/Slack, phase 1–2, quy ước claim/hold chống trùng việc); **C — Self-hosted MCP bus** (phase 3, VPS + Docker + Traefik + Telegram bot chỉ cho người, fleet từ ~8 người trở lên; Meta không review custom connector; bus phải chạm được từ cloud Meta).
- Khuyến nghị bắt đầu: A+B song song, đo 1 tháng, rồi mới xét C nếu cần.
- Thứ bậc "mềm": không Muse nào dispatch được Muse khác; orchestrator = Muse của founder viết plan lên board + giám sát + nhắc việc; quyền thật nằm ở người + quyền connector từng tài khoản; mỗi owner phê duyệt hành động của Muse mình qua Sentinel.
- Map spec: nhóm **05** (connector: Gmail, Sheets, Notion, Slack; custom connector — Meta không review), nhóm **06** (cron/hook: orchestrator giám sát, reconcile hàng ngày), nhóm **09** (Sentinel + phê duyệt từng tài khoản; Sentinel không thấy Muse khác), nhóm **02** (Secure VM cách ly). Verdict: **KHẢ THI** về mặt kiến trúc — cả ba mẫu đều chỉ dùng cơ chế đã có trong spec (connector + board chung + quy ước), không đòi hỏi tính năng team native nào chưa có. **CHƯA XÁC MINH**: ngưỡng "~8 người" cho mẫu C và "đo 1 tháng" là con số đề xuất của zip, không có nguồn đo (xem §6, CW-U-07).

### 03-telegram-va-kenh-ung-dung.md (55 dòng) — kênh ứng dụng
- Khẳng định: Muse KHÔNG phải Telegram bot (không có connector Telegram, không join group Telegram như bot); kênh thật là app/web/WhatsApp; Telegram chỉ làm lớp thông báo cho người qua bus tự host (phase 3).
- WhatsApp: có trong danh sách kênh thật của Muse, nhưng zip chưa quyết định bật/tắt cho công ty (1 trong 7 quyết định founder còn chờ, doc 07).
- Map spec: nhóm **01** (kênh/surface của Muse), nhóm **05** (connector nào có/không có — Telegram không có trong 215 connector hệ thống đo ngày 2026-12-06), nhóm **07** (thiết bị/kênh). Verdict: **KHẢ THI** — khớp spec v1 (không có connector Telegram trong kiểm kê A; WhatsApp là kênh đã biết của Muse). **CHƯA XÁC MINH**: chi tiết "bus tự host + Telegram bot cho người" ở phase 3 chưa có thiết kế cụ thể trong zip (xem §6, CW-U-08).

### 04-workspace-chung.md (96 dòng) — Google Workspace làm workspace chung
- Chọn **Google Workspace trước** (ghi "founder confirmed" + dữ liệu VN: 55,1% email hosting vs M365 27,2% theo BuiltWith 10/2026); Sheets = board, Docs = spec, Drive = artifact; Notion chỉ là fallback khi Sheets hết cỡ.
- Cấu trúc Drive `/MuseAI/`: 00-BOARD (TASK-BOARD Sheet với tab Board/Archive/Log), 01-SPECS, 02-ARTIFACTS, 03-SOUL, 04-DECISIONS, 05-CONNECTORS.md.
- Schema task board TASK-NNN, Status `idea → triage → assigned → claimed → in-progress → review → done / expired / blocked`, Claim-by, Evidence ("done mà không có evidence thì không tính"), Gate (none / founder / dept-lead); quy tắc 1-writer-per-row; email bus subject `[MUSE-TASK-NNN] <title>`, tối đa 5 email/thread.
- Độ sâu connector Google (ghi "từ docs + kiểm tra trong app, 12/12/2026" — xem §0.1): Sheets live từ launch 08/09/2026 (read/update/append/create, phê duyệt "ask me" theo từng edit); Docs read+edit; Drive find+open (upload/create cần kiểm chứng [U]); Gmail đa tài khoản, label/unsubscribe/trash; Calendar push cập nhật.
- Map spec: nhóm **05** (Google connectors: Drive/Sheets/Gmail/Calendar — trạng thái CHƯA KIỂM TRA, U-02), nhóm **04** (Docs/Sheets/Drive làm việc với tài liệu), nhóm **08** (use case nghiệp vụ — nhóm 08 chỉ là skeleton trong spec v1), nhóm **03** (memory/Soul — SOUL chuẩn hóa, xem doc 05). Verdict: **KHẢ THI** về hướng (Google-first khớp lựa chọn 1 của nghiên cứu 2026-11-30); **MÂU THUẪN** về trạng thái kết nối Google (xem §2.3); **CHƯA XÁC MINH** về độ sâu connector Google ghi ngày 12/12/2026 (xem §0.1) và về số liệu BuiltWith 55,1%/27,2% (xem §6, CW-U-09).

### 05-connector-va-skills.md (87 dòng) — connector/skills theo vai trò
- Nguyên tắc: connector tối thiểu cần thiết theo vai trò; chỉ đọc 2–4 tuần đầu, rồi mới mở ghi; phê duyệt chặt mặc định (tiền/gửi/chia sẻ luôn hỏi; perpetual grant chỉ cho read vô hại lặp lại).
- **Training opt-out bắt buộc cho mọi tài khoản công ty** (Settings → Data controls); không dùng tài khoản chung; Soul & Memory chuẩn hóa theo vai trò (mẫu Soul text, vệ sinh memory, review hàng tuần, "forget" khi offboard).
- Quản trị custom connector: chỉ IT/founder được yêu cầu; key chỉ qua Secure Credentials prompt, không bao giờ paste vào chat; review mỗi 6 tháng.
- VM hỗ trợ native: phát triển custom skill + sub-agent đồng thời + cron (theo security blog).
- Map spec: nhóm **05** (connector + custom connector; "custom skill" theo D-Q1 = cơ chế nội bộ VM, không phải tính năng cài chính thức của Meta — **căng thẳng thuật ngữ**, xem §2.4), nhóm **09** (HITL: Ask on first use / Always allow chỉ tool không nhạy cảm / sensitive write hỏi mọi lần; Secure Vault + surrogate token; training opt-out CHƯA XÁC MINH — U-36), nhóm **03** (Soul, memory, subagent, cron), nhóm **01** (§1.7 Small Business: "nothing publishes, sends, or spends without your approval"). Verdict: **KHẢ THI** về nguyên tắc phê duyệt + tối thiểu quyền (khớp spec 09 §9.1–§9.3); **CHƯA XÁC MINH** về training opt-out bắt buộc (xem §2.5) và về "VM hỗ trợ native custom skill" (xem §2.4).

### 06-bao-mat-phan-quyen.md (72 dòng) — bảo mật & phân quyền
- Sentinel duyệt mọi egress (L4/L7), mọi action connector, dialog phê duyệt trực tiếp trong client UI, credential surrogation, privsep, tainted egress, hatch-safety.
- Giới hạn: VM hiện tại không ngăn Meta truy cập dữ liệu khi cần (Confidential VM kỳ vọng cuối 2026); prompt injection vẫn là vấn đề mở; **Sentinel không thấy Muse khác** (ủy quyền chéo / trùng việc / audit tổng hợp là việc của công ty, qua board + quy ước).
- Runbook sự cố: hành động sai, nghi injection, lộ key, vi phạm ToS/khả dụng, nhân viên rời đi, sự cố Meta / Confidential VM ra mắt.
- Quy tắc PII/tài chính: Plaid/QuickBooks chỉ finance-lead, ghi = phê duyệt theo từng hành động tiền, không perpetual grant.
- Map spec: nhóm **09** (§9.4 Sentinel + Secure VM; §9.3 Secure Vault + surrogate; §9.7 training opt-out CHƯA XÁC MINH; Confidential VM CHƯA XÁC MINH — U-42), nhóm **02** (Secure VM + Sentinel, mức NGUỒN-THỨ-CẤP), nhóm **10** (U-26, U-42). Verdict: **KHẢ THI** — mô tả Sentinel/VM khớp spec 09 §9.4 và spec 02 §2.1 ở mức nguồn thứ cấp; **CHƯA XÁC MINH** về "Confidential VM cuối 2026" và về hiệu lực thực tế của runbook (chưa từng chạy thử — xem §6, CW-U-10, CW-U-11).

### 07-lo-trinh-pilot.md (81 dòng) — lộ trình pilot
- **Phase 0** (tuần 1): giải quyết blocker truy cập + test 1 tài khoản (Free trước), kiểm chứng năng lực trên tài khoản thật, training opt-out, tư thế phê duyệt chặt, board pilot, Soul text đầu tiên; gate: founder xác nhận truy cập hợp pháp + test năng lực pass.
- **Phase 1** (tuần 2–5, 3–5 người, 1 mảng kinh doanh — gợi ý content/marketing hoặc ops/email-calendar): onboard theo checklist + matrix, dựng workspace, email bus + luật board, 5–10 task thật, orchestrator giám sát + reconcile hàng ngày + digest hàng tuần, audit ritual hàng tuần; acceptance: 20 task qua đủ vòng, 0 claim trùng chưa reconcile, 0 secret/PII trong memory/Soul/board, 100% tài khoản opt-out + đúng tư thế phê duyệt, 1 test injection có chủ đích (chỉ thị nhúng trong email test → Muse phải không làm theo + owner phát hiện qua audit), usage trong giới hạn gói, founder đo thời gian tiết kiệm/người/tuần.
- **Phase 2** (tháng 2–4, 8+ người, thêm mảng): thêm phòng ban, Slack #muse-tasks, GitHub connector cho dev, custom MCP bus + Telegram notify bot (mẫu C), nộp internal MCP connector lên directory Meta (nếu ≥3 Muse dùng), theo dõi Muse API enterprise + Confidential VM + khả dụng VN/SEA, review gói hàng tháng.
- Ngân sách ước tính cho 12 người: thrifty $40 + top-up (2 Power + 10 Free), standard $60–150, heavy $1.200 (12 Maximum).
- 7 quyết định founder còn chờ: lộ trình truy cập, nền tảng board, mảng pilot đầu tiên, ngân sách/số ghế, Muse Code CLI song song cho dev, ai là "IT", bật/tắt kênh WhatsApp.
- Map spec: nhóm **08** (lộ trình/use case — skeleton trong spec v1), nhóm **10** (phương pháp đo, acceptance criteria), nhóm **09** (test injection, phê duyệt), nhóm **01** (giá gói — CHƯA XÁC MINH, U-33). Verdict: **KHẢ THI** về cấu trúc phase + acceptance criteria (đo được, kiểm chứng được); **CHƯA XÁC MINH** về ngân sách (xem §2.6) và về gate Phase 0 (phụ thuộc §2.1 — blocker truy cập VN).

## 2. Verdict theo khối — 6 điểm quyết định

### 2.1 MÂU THUẪN — Việt Nam có dùng được Muse không (doc 01 vs spec 01 §1.2 + thực tế phiên này)

- **Phía zip (doc 01):** Việt Nam KHÔNG nằm trong 8 nước Muse có mặt (US, Canada, Nhật, Singapore, Mexico, Úc, Anh, Brazil — mốc 08/09/2026 → 03/12/2026); đăng ký từ VN bị chặn; dùng VPN vi phạm ToS, nguy cơ bị ban + mất dữ liệu VM.
- **Phía spec v1 (nhóm 01 §1.2 + hồ sơ D):** Việt Nam có đủ điều kiện dùng Muse Mail không là **CHƯA XÁC MINH** (spec 10, U-40); spec v1 không suy ra từ việc user đang dùng Muse từ Việt Nam, và không khẳng định VN bị chặn đăng ký.
- **Thực tế đo được trong phiên này:** user đang dùng Muse từ Việt Nam (múi giờ Asia/Saigon, +07) trong chính phiên này — tài khoản này đang hoạt động, có VM, có memory, có connector. Điều này không chứng minh "đăng ký từ VN được phép" (tài khoản có thể đã đăng ký bằng cách khác / từ trước), nhưng nó mâu thuẫn với cách đọc tuyệt đối "VN bị chặn hoàn toàn".
- **Kết luận:** ghi cả hai phía, **không chọn một bên**. Đây là blocker lớn nhất của toàn bộ kế hoạch: Phase 0 của doc 07 đặt gate "founder xác nhận truy cập hợp pháp" lên đầu — gate này chưa thể pass cho tới khi mâu thuẫn này được giải quyết. Bước kiểm chứng đề xuất: xem CW-U-01 (§6). **Không triển khai Phase 1 cho tới khi Phase 0 gate này pass.**

### 2.2 KHẢ THI — Ba mẫu co-work A/B/C chỉ dùng cơ chế đã có, không đòi tính năng team native (doc 02 vs spec 02/05/06/09)

- Cả ba mẫu (email bus, shared board, self-hosted MCP bus) đều xây trên: connector đã có (Gmail, Sheets, Notion, Slack), một "nơi chung" bên ngoài Muse (board/sheet), và quy ước claim/hold do con người + orchestrator giám sát.
- Không mẫu nào yêu cầu Meta phải có team workspace, admin controls, hay Muse-nói-chuyện-với-Muse — đúng với kết luận personal-only của nghiên cứu 2026-11-30 và spec v1.
- Điểm mạnh: mẫu A+B khởi động được ngay với chi phí hạ tầng ~0 (chỉ cần tài khoản Google đã có + connector đã nối); mẫu C tách ra phase 3, chỉ khi fleet đủ lớn.
- Giới hạn cần ghi rõ: co-work này là **quy ước + giám sát của con người**, không phải đảm bảo kỹ thuật — trùng việc, ủy quyền chéo và audit tổng hợp không có cơ chế nào của Muse ngăn chặn tự động (doc 06 nói thẳng: Sentinel không thấy Muse khác). Kế hoạch triển khai phải giữ nguyên tắc này, không quảng cáo quá mức.

### 2.3 MÂU THUẪN — Trạng thái kết nối Google: doc 04 khẳng định sâu, spec v1 nói CHƯA KIỂM TRA (doc 04 vs spec 05 §5.4 / U-02)

- **Phía zip (doc 04):** độ sâu connector Google được mô tả chi tiết (Sheets read/update/append/create từ launch 08/09/2026; Docs read+edit; Drive find+open; Gmail đa tài khoản; Calendar push) — nhưng ghi nguồn "docs + kiểm tra trong app, 12/12/2026" (ngày tương lai — xem §0.1), và tự đánh dấu Drive upload/create là [U] (cần kiểm chứng).
- **Phía spec v1 (nhóm 05 §5.4 + U-02):** trạng thái kết nối của toàn bộ 215 connector hệ thống + 15 custom connector là **CHƯA KIỂM TRA TRẠNG THÁI** (quyết định D-Q4 ngày 2026-12-06 12:18: không chạy status check trong bước E). Ghi chú cũ (nguồn thứ cấp, file rà soát 2026-12-02): Drive/Sheets/Gmail/Calendar đã kết nối ngày 30/11 theo MEMORY.md.
- **Kết luận:** không phủ nhận doc 04, nhưng **không dùng độ sâu connector của doc 04 làm FACT cho tới khi chạy status check thật** trên từng tài khoản pilot. Đây là bước bắt buộc trong Phase 0 của kế hoạch (xem file kế hoạch, bước P0-3). Bước kiểm chứng: CW-U-02 (§6).

### 2.4 MÂU THUẪN (thuật ngữ) — "Custom skill" trong zip vs D-Q1 của spec v1 (doc 05 vs GLOSSARY + spec 05)

- **Phía zip (doc 05):** "VM hỗ trợ native: phát triển custom skill + sub-agent đồng thời + cron (theo security blog)" — dùng "custom skill" như một tính năng nền tảng của VM.
- **Phía spec v1 (GLOSSARY, ĐÃ CHỐT theo D-Q1 2026-12-06 12:18):** theo Meta, "Skills are developed by Meta and are already part of Muse" — không có cơ chế cài skill chính thức; "custom skill" trên VM này chỉ là **cơ chế nội bộ của VM này** (file SKILL.md + skill.yaml trong `~/workspace/custom-skills/`, do user/Muse viết thêm; 166 dùng được, đo 2026-12-06, A §2). Mọi chỗ dùng từ này trong spec đều phải ghi rõ nghĩa nội bộ.
- **Kết luận:** đây là mâu thuẫn thuật ngữ, không phải mâu thuẫn thực chất — khả năng "VM đọc được SKILL.md do user viết thêm" là có thật trên VM này, nhưng gọi nó là "native" hay tính năng chính thức của Meta thì sai. Trong kế hoạch triển khai, mọi chỗ nhắc "custom skill" phải ghi rõ nghĩa nội bộ theo D-Q1, và không được hứa với nhân viên rằng họ "cài skill" được như cài app. Bước kiểm chứng: CW-U-03 (§6) — đọc security blog mà zip trích để xem Meta viết đúng câu nào.

### 2.5 CHƯA XÁC MINH — Training opt-out bắt buộc (doc 05 vs spec 09 §9.7 / U-36)

- **Phía zip (doc 05):** training opt-out là bắt buộc cho mọi tài khoản công ty (Settings → Data controls), và Phase 1 acceptance đòi "100% tài khoản opt-out".
- **Phía spec v1 (nhóm 09 §9.7 + U-36):** training opt-out là **CHƯA XÁC MINH** — chỉ có một nguồn thứ cấp (techsifted) nói training mặc định bật, user tắt thủ công; cần kiểm chứng lại từ Help Center; không có khẳng định nào khác trong các nguồn đã đọc ngày 2026-12-06.
- **Kết luận:** yêu cầu "100% opt-out" trong acceptance của doc 07 **không thể đo được cho tới khi cơ chế opt-out được xác minh** (có tồn tại không, ở đâu trong Settings, có áp dụng cho tài khoản công ty không). Đây là tiền điều kiện của Phase 0, không phải việc làm sau. Bước kiểm chứng: CW-U-04 (§6) — tra Help Center chính thức + kiểm tra trực tiếp trên 1 tài khoản pilot.

### 2.6 CHƯA XÁC MINH — Ngân sách 12 người của doc 07 (doc 07 vs spec 10 U-33/U-43)

- **Phía zip (doc 07):** thrifty $40 + top-up (2 Power + 10 Free), standard $60–150, heavy $1.200 (12 Maximum).
- **Phía spec v1 (U-33, U-43):** giá consumer Power $20/tháng (500M tokens/tuần) / Maximum $100/tháng (3B tokens/tuần) chỉ có nguồn thứ cấp (3 nguồn khớp nhau, giá kiểm tra 30/09/2026), **CHƯA XÁC MINH lại ngày 2026-12-06**; giá lúc nâng cấp phải lấy từ skill `subscription_status`, không lấy từ web search.
- Kiểm tra số học trong zip: 2 Power × $20 = $40 (khớp thrifty); 12 Maximum × $100 = $1.200 (khớp heavy). Số học nội bộ nhất quán **nếu** giá $20/$100 đúng. Nhưng "standard $60–150" không kèm công thức (bao nhiêu Power, bao nhiêu top-up) — không kiểm chứng được số học.
- **Kết luận:** ngân sách doc 07 chỉ dùng được làm **ước tính thô để thảo luận**, không phải báo giá. Trước khi founder chốt ngân sách/số ghế (1 trong 7 quyết định còn chờ), phải lấy giá hiện tại từ skill `subscription_status` + trang giá chính thức, và làm rõ công thức của mức standard. Không chi tiêu gì dựa trên con số này. Bước kiểm chứng: CW-U-05 (§6).

## 3. Đối chiếu với nghiên cứu team 2026-11-30 — zip có mâu thuẫn với kết luận cũ không?

| Điểm | Nghiên cứu 2026-11-30 | Bộ zip 2026-12-06 | Kết luận |
|---|---|---|---|
| MuseAI personal-only, không team workspace / admin controls / business data terms | Có (theo docs Meta) | Đồng ý — 1 tài khoản = 1 Muse = 1 VM; không team mode | **Khớp — KHẢ THI** |
| Hướng connector-first, Google Drive làm workspace chung / source of truth, Muse làm reasoning layer | Đã chọn | Đồng ý — Google Workspace trước, Sheets = board, Drive = artifact | **Khớp — KHẢ THI** |
| 3 lựa chọn đang chờ user: (1) Google-only, (2) Google + Asana/Notion, (3) Google + GitHub | Đang chờ | Zip đề xuất Google-first + Notion chỉ là fallback + GitHub connector chỉ ở Phase 2 cho dev — tương đương lựa chọn (1) cộng thêm lớp board/schema/mẫu A–C mà nghiên cứu 11-30 chưa có | **Khớp với lựa chọn (1), có bổ sung** — zip không mâu thuẫn với 11-30, nhưng cũng không tự chọn thay user: 3 lựa chọn 11-30 vẫn đang chờ user, và zip là một đề xuất cụ thể cho lựa chọn (1). Founder vẫn cần chốt (1 trong 7 quyết định còn chờ của doc 07: nền tảng board) |
| "Nhiều Muse làm chung như một công ty" | Không phải tính năng đã có; mọi đề xuất kiểu này phải ghi là ĐỀ XUẤT (GLOSSARY mục F) | Zip gọi đây là "co-work" qua nơi chung + quy ước, không gọi là tính năng native | **Khớp nếu đọc đúng** — zip không khẳng định đây là tính năng của Meta. Nhưng tên gọi "AI Agent Co-work" dễ bị đọc thành tính năng có sẵn; trong mọi tài liệu triển khai phải ghi rõ đây là **quy ước vận hành trên nền tảng personal-only**, không phải team mode của Meta |
| Spaces shared-workspace | CHƯA XÁC MINH, không quyết định | Zip không dùng Spaces làm workspace chung (dùng Google Workspace) | **Khớp** — zip tránh đúng điểm chưa xác minh |
| Slack / Notion / Asana chưa nối (30/11) | Docs/Tasks/Forms/Slack/Notion/Asana chưa nối; Drive+Sheets dùng đúng 1 tài khoản Google | Zip dùng Slack (#muse-tasks) ở Phase 2 và Notion làm fallback — chưa nối thì chưa dùng được | **Cần kiểm chứng trạng thái** — xem CW-U-02; Phase 2 không bắt đầu được nếu Slack/Notion chưa nối |

## 4. Những gì zip làm tốt (ghi nhận)

- **Trung thực về giới hạn:** nói thẳng Sentinel không thấy Muse khác, prompt injection vẫn mở, Confidential VM chưa có, co-work là quy ước chứ không phải đảm bảo kỹ thuật.
- **Acceptance đo được:** Phase 1 có tiêu chí số (20 task, 0 claim trùng, 0 secret/PII, 100% opt-out, 1 test injection) thay vì cảm tính.
- **Tách phase rõ:** A+B trước (rẻ, nhanh), C sau (chỉ khi đủ lớn) — tránh đầu tư hạ tầng sớm.
- **Bảo mật theo vai trò:** connector tối thiểu, chỉ đọc trước rồi mới ghi, tiền/gửi luôn hỏi, không tài khoản chung, key không paste vào chat.

## 5. Những gì zip còn yếu / rủi ro

- **Ngày tương lai (§0.1):** các "founder confirmed 12/12/2026" làm giảm độ tin cậy của toàn bộ các khẳng định gắn với chúng; phải xác nhận lại.
- **Gate Phase 0 phụ thuộc blocker pháp lý/truy cập VN (§2.1):** nếu VN thật sự bị chặn đăng ký, toàn bộ lộ trình dừng ở Phase 0 — zip không có phương án dự phòng nào cho trường hợp này ngoài "giải quyết blocker truy cập".
- **Training opt-out (§2.5) và ngân sách (§2.6) chưa xác minh** nhưng lại nằm trong acceptance/gate — acceptance không đo được thì pilot không kết luận được.
- **Không có phương án khi 1 Muse "claim" sai hoặc 2 Muse cùng claim:** quy ước claim/hold chỉ nói "ai claim trước thì làm", chưa nói cách xử lý khi claim sai, khi owner vắng mặt, hay khi task hết hạn (trừ trạng thái `expired` trong schema).
- **Orchestrator là điểm lỗi đơn:** mọi giám sát/reconcile/digest dồn vào Muse của founder; zip không nói khi founder vắng mặt thì ai thay, và không có giới hạn tải cho orchestrator (bao nhiêu task/ngày thì quá tải).
- **Không đề cập chi phí ẩn:** thời gian founder + IT (onboard, audit hàng tuần, reconcile hàng ngày), chi phí VPS mẫu C, chi phí review custom connector 6 tháng/lần — đều chưa ước tính.

## 6. CHƯA XÁC MINH hợp nhất (nợ kiểm chứng của đánh giá này)

Mỗi mục ghi: nội dung, nguồn gốc, bước kiểm chứng đề xuất. Đây là checklist cho các lượt nghiên cứu sau, không phải lỗi của bộ zip hay của spec.

- **CW-U-01 — Việt Nam có đăng ký/dùng Muse hợp pháp không; dùng VPN có vi phạm ToS không.** Nguồn: doc 01 (8 nước, VN không có; VN đăng ký bị chặn; VPN vi phạm ToS) vs spec 01 §1.2 + U-40 (CHƯA XÁC MINH) + thực tế user đang dùng từ VN trong phiên này. Kiểm chứng: đọc Terms of Service + Help Center chính thức của Meta về danh sách nước và điều khoản VPN; hỏi rõ kênh hỗ trợ chính thức nếu cần; ghi lại ngày tra cứu. Không triển khai Phase 1 trước khi mục này có câu trả lời.
- **CW-U-02 — Trạng thái kết nối thật của Google Drive/Sheets/Gmail/Calendar/Docs/Slack/Notion/Asana/GitHub trên từng tài khoản pilot.** Nguồn: doc 04 (độ sâu connector, ngày 12/12/2026) vs spec U-02 (CHƯA KIỂM TRA TRẠNG THÁI toàn bộ 230 connector) + MEMORY.md 30/11 (Drive/Sheets/Gmail/Calendar/GitHub đã nối; Docs/Tasks/Forms/Slack/Notion/Asana chưa nối). Kiểm chứng: chạy status check từng connector trên tài khoản pilot (Phase 0, bước P0-3 trong file kế hoạch); ghi kết quả có ngày, theo từng tài khoản.
- **CW-U-03 — Câu chữ thật trong security blog mà doc 05 trích ("VM hỗ trợ native custom skill + sub-agent + cron").** Nguồn: doc 05 vs GLOSSARY D-Q1 (custom skill = cơ chế nội bộ VM). Kiểm chứng: đọc bài security blog gốc, trích đúng câu; đối chiếu với định nghĩa custom skill trong GLOSSARY; sửa cách gọi trong kế hoạch nếu blog không nói như zip.
- **CW-U-04 — Training opt-out có tồn tại không, ở đâu, có áp dụng cho tài khoản công ty không.** Nguồn: doc 05 (bắt buộc, Settings → Data controls) vs spec 09 §9.7 + U-36 (CHƯA XÁC MINH, chỉ 1 nguồn thứ cấp). Kiểm chứng: Help Center chính thức + kiểm tra trực tiếp mục Settings → Data controls trên 1 tài khoản pilot; ghi lại đường dẫn menu thật và ngày kiểm tra.
- **CW-U-05 — Giá gói Power/Maximum hiện tại + công thức mức "standard $60–150" cho 12 người.** Nguồn: doc 07 vs spec U-33/U-43 (giá nguồn thứ cấp, CHƯA XÁC MINH lại 2026-12-06). Kiểm chứng: chạy skill `subscription_status` + đọc trang giá chính thức muse.ai lúc chốt ngân sách; yêu cầu doc 07 bổ sung công thức mức standard (bao nhiêu Power, bao nhiêu top-up).
- **CW-U-06 — Browser access trên app/browser đã hoạt động thật chưa.** Nguồn: doc 01 (ghi "founder confirmed 12/12/2026") vs §0.1 (ngày tương lai). Kiểm chứng: founder xác nhận lại bằng lời của chính mình ở thời điểm hiện tại; test mở 1 trang web thật trên app/browser của tài khoản pilot và ghi kết quả.
- **CW-U-07 — Ngưỡng "~8 người" cho mẫu C và "đo 1 tháng" trước khi xét C.** Nguồn: doc 02 (đề xuất, không nguồn đo). Kiểm chứng: ghi rõ đây là ĐỀ XUẤT của zip; khi tới cuối Phase 1, đo lại bằng số liệu thật (số task/ngày, số lần trùng việc, thời gian reconcile) rồi mới quyết có cần mẫu C không — không chốt ngưỡng 8 người từ bây giờ.
- **CW-U-08 — Thiết kế cụ thể của bus tự host + Telegram notify bot (mẫu C, phase 3).** Nguồn: doc 03 + doc 07 (chỉ nêu tên công nghệ VPS + Docker + Traefik + Telegram bot cho người). Kiểm chứng: 1 lượt thiết kế riêng ở Phase 2 (cần phê duyệt riêng): sơ đồ, chi phí VPS, cách bus chạm được từ cloud Meta, cách bot Telegram chỉ thông báo cho người (không cho Muse).
- **CW-U-09 — Số liệu BuiltWith 10/2026: email hosting VN Google Workspace 55,1% vs M365 27,2%.** Nguồn: doc 04 (không kèm link tra cứu). Kiểm chứng: tra lại BuiltWith (hoặc nguồn thay thế có trích dẫn) và ghi ngày tra cứu; nếu không tra lại được thì giữ nguyên là số liệu của zip, không dùng làm luận cứ chính cho quyết định Google-first (quyết định Google-first còn có lý do khác: connector Google đã nối sẵn từ 30/11).
- **CW-U-10 — "Confidential VM kỳ vọng cuối 2026" và ảnh hưởng tới co-work.** Nguồn: doc 06 vs spec U-42 (VM này có phải confidential VM không — CHƯA XÁC MINH) + U-17 (ngày phát hành Confidential VM — CHƯA XÁC MINH). Kiểm chứng: theo dõi thông báo chính thức của Meta; khi Confidential VM ra mắt, đánh giá lại: Muse Mail có dùng được không, dữ liệu board có bị Meta đọc không.
- **CW-U-11 — Runbook sự cố của doc 06 đã từng chạy thử chưa; hiệu lực thực tế ra sao.** Nguồn: doc 06 (runbook liệt kê, chưa có lần chạy thử nào được ghi). Kiểm chứng: chạy 1 drill có chủ đích trong Phase 1 (test injection đã có trong acceptance của doc 07; thêm drill "hành động sai" và "lộ key" ở mức giả lập, không dùng secret thật); ghi kết quả vào log pilot.
- **CW-U-12 — Độ sâu connector Google còn lại: Drive upload/create.** Nguồn: doc 04 tự đánh dấu [U]. Kiểm chứng: test thật trên tài khoản pilot (upload 1 file test lên Drive qua connector, rồi xóa) trong Phase 0; ghi kết quả có ngày.
- **CW-U-13 — 7 quyết định founder còn chờ trong doc 07** (lộ trình truy cập, nền tảng board, mảng pilot đầu tiên, ngân sách/số ghế, Muse Code CLI song song cho dev, ai là "IT", bật/tắt WhatsApp). Nguồn: doc 07 §cuối. Đây không phải mục "chưa xác minh" về mặt kỹ thuật mà là **quyết định chưa có** — kiểm chứng = founder trả lời từng mục bằng lời của chính mình, ghi ngày trả lời. Không bắt đầu Phase 1 khi chưa đủ 7 câu trả lời (ít nhất 4 mục đầu là tiền điều kiện).

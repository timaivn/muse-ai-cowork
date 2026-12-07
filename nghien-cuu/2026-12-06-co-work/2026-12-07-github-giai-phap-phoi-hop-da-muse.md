# GitHub: giải pháp phối hợp nhiều MuseAI — có gì tối ưu hơn Telegram bot-to-bot?

- **Chủ đề:** tìm trên GitHub các repo/giải pháp phối hợp nhiều AI agent cô lập, đánh giá xem có gì tối ưu hơn Telegram bot-to-bot cho hệ MuseAI Co-work không.
- **Ngày tra cứu / viết:** 2026-12-07.
- **Ai dùng:** founder (quyết có thử giải pháp nào không) và người giữ hệ thống.
- **Bối cảnh đã xác minh (dùng làm tiêu chí — không nghiên cứu lại):**
  - Mỗi MuseAI là 1 tài khoản Meta riêng, chạy trên 1 VM Linux riêng; không có tính năng đa-agent chính thức, không có bộ nhớ hay filesystem dùng chung; 1 Telegram bot gắn đúng 1 MuseAI. (FACT, theo tài liệu tutor + `docs/adr/0002-kenh-bot-to-bot-telegram.md`.)
  - Giải pháp hiện tại: các bot Telegram nói chuyện với nhau (DM/group) qua tính năng bot-to-bot; mỗi Muse đọc tin bằng poll `getUpdates` mỗi 1 phút qua cron (không có webhook vì VM không có địa chỉ công khai); bảng TASK-BOARD Google Sheet là nguồn sự thật duy nhất; độ trễ một chiều đo được 14–60s (trung bình ~37s, PoC-2); trần 20 bot/tài khoản Telegram (Premium 40); mỗi ghế Muse Power $20/tháng. (FACT, theo ADR-0002 + `2026-12-07-huong-dan-telegram-bot-to-bot.md`.)
  - Repo dùng chung hiện tại: `timaivn/muse-ai-cowork` (private). User đã dùng Cloudflare (Workers Free, skill `cloudflare-platform`). (FACT, theo `2026-12-07-nang-cap-he-co-work-1-bot-1-muse-1-vm.md`.)
- **Tiêu chí đánh giá mỗi giải pháp (áp dụng thống nhất):** (i) có chạy được với các Muse bị cô lập không (mỗi Muse chỉ gọi được HTTP/API ra ngoài, không có webhook vào VM, không có filesystem chung)? (ii) khắc phục được nhược điểm nào của Telegram bot-to-bot (độ trễ, trần 20 bot, không có task API, không có trạng thái chia sẻ)? (iii) chi phí/độ phức tạp thêm (hạ tầng mới, code mới, tiền/tháng)? (iv) thay thế được Telegram hay chỉ bổ sung (vd làm task API phía sau, Telegram vẫn làm mặt tiền)?
- **Nguồn chính đã đọc:** README/docs gốc của từng repo (ghi rõ ở mỗi mục), spec chính thức của protocol. Số star/lượt release lấy từ trang repo GitHub hoặc nguồn thứ cấp có ghi ngày — không bịa.
- **Quy ước nhãn:** FACT / SUY LUẬN / ĐỀ XUẤT / CHƯA XÁC MINH.

## 1. Kết quả tổng quan (đọc trước)

- **Không có framework đa-agent nào trên GitHub thay thế được Telegram bot-to-bot cho hệ này.** Tất cả framework lớn (LangGraph, CrewAI, AutoGen/MAF, MetaGPT, CAMEL, AgentScope, Google ADK) đều điều phối các agent **chạy trong cùng một runtime/process** của chúng. Một Muse là agent đóng, chạy trên VM riêng của Meta — không thể nhét nó vào một graph LangGraph hay một crew CrewAI. Muốn dùng các framework đó thì phải **thay Muse bằng lệnh gọi LLM trong framework**, tức bỏ toàn bộ lợi ích của Muse (memory, connector, cron, Soul, tài khoản riêng). (SUY LUẬN từ kiến trúc của các framework + ràng buộc Muse cô lập.)
- **Không có repo quản lý fleet bot Telegram nào khớp hệ này.** Các repo tìm được (AgentForge, OpenClaw kit, GolemBot, belfry) đều gắn agent chạy trên máy tự quản (Claude CLI, OpenClaw, Codex, Claude Code) — không phải tài khoản host như Muse. (FACT, theo README từng repo.)
- **Cái thực sự đáng thử nằm ở hai chỗ khác:** (1) **kho trạng thái chia sẻ phía sau** — một task API mà mọi Muse gọi được qua HTTPS (Cloudflare Worker + D1 là ứng viên số 1 vì user đã có Cloudflare); (2) **chuẩn hóa hình dạng tin nhắn** — mượn schema Task của protocol A2A để hết lỗi schema tự chế (vd vụ JOB- vs TASK-). Cả hai đều **bổ sung** cho Telegram, không thay thế nó. (ĐỀ XUẤT — chi tiết ở §6, §7.)

## 2. Nhóm A — Framework điều phối đa-agent

### 2.1 LangGraph — `langchain-ai/langgraph`

- **Là gì:** low-level orchestration framework để xây agent có trạng thái, chạy dài, có checkpoint/persistence, human-in-the-loop. (FACT, theo README repo.)
- **Số liệu:** ~36,7k star, ~6,2k fork, release mới nhất 1.2.8 (2026-07-06), license MIT. (Nguồn thứ cấp: dev.co, tra 2026-12-07.)
- **Đánh giá:** (i) **Không chạy được với Muse cô lập.** LangGraph là thư viện Python — agent chạy trong process Python của người dùng, state lưu qua checkpointer. Muse không phải là một hàm Python có thể đưa vào graph; nó là một agent hoàn chỉnh trên VM riêng. Có LangGraph Platform (hosted) nhưng đó là nơi deploy agent LangGraph, không phải nơi "cắm" một Muse vào. (ii) Không khắc phục được nhược điểm nào của hệ này vì không dùng được. (iii) Không áp dụng. (iv) Không thay thế, không bổ sung trực tiếp. Giá trị duy nhất: mẫu thiết kế state machine + checkpoint có thể vay mượn khi tự viết task API. (SUY LUẬN.)

### 2.2 CrewAI — `crewAIInc/crewAI`

- **Là gì:** framework Python cho multi-agent theo vai trò (Crews) + điều khiển theo sự kiện (Flows). (FACT, theo README repo.)
- **Số liệu:** ~55,1k star (dev.co) / 61,6k star (agent-orchestrators.com, 2026-09-19), ~7,7k–9,4k fork, release 1.15.1 (2026-06-27), license MIT. Hai nguồn thứ cấp lệch nhau về số star — ghi cả hai, không chọn một bên. (Nguồn thứ cấp, tra 2026-12-07.)
- **Đánh giá:** (i) **Không chạy được với Muse cô lập** — cùng lý do như LangGraph: agent chạy trong process Python của CrewAI. (ii)–(iv) Như LangGraph: không dùng được, không thay thế, không bổ sung. (SUY LUẬN.)

### 2.3 AutoGen — `microsoft/autogen` (ĐÃ ARCHIVE) → Microsoft Agent Framework

- **Là gì:** AutoGen từng là framework multi-agent của Microsoft Research. **README của repo ghi rõ: project đã archived, không còn được duy trì, Microsoft không cung cấp bug fix / security fix / tính năng mới; người dùng mới nên dùng Microsoft Agent Framework.** (FACT, theo README repo, tra 2026-12-07.)
- **Đánh giá:** Loại khỏi danh sách thử — dùng repo đã archive cho hệ production là rủi ro bảo mật. (ĐỀ XUẤT.)

### 2.4 Microsoft Agent Framework (MAF) — `microsoft/agent-framework`

- **Là gì:** kế nhiệm AutoGen + Semantic Kernel; SDK/runtime cho agent và multi-agent workflow (.NET + Python), hỗ trợ native MCP và A2A, GA 1.0 tháng 4/2026. (FACT, theo Microsoft Learn + Dev Blogs qua rywalker.com, tra 2026-12-07.)
- **Số liệu:** ~11,2k+ star (tháng 6/2026, nguồn thứ cấp rywalker.com), license MIT.
- **Đánh giá:** (i) **Không chạy được với Muse cô lập** — MAF là SDK để *xây* agent chạy trong runtime của nó; Muse không phải là agent MAF. (ii)–(iv) Như LangGraph. Điểm đáng chú ý: MAF hỗ trợ A2A client — nếu sau này hệ có một A2A server (vd task API bọc A2A), MAF là một cách gọi nó, nhưng hệ không cần MAF để làm việc đó (curl là đủ). (SUY LUẬN.)

### 2.5 MetaGPT, CAMEL, AgentScope, Google ADK (gộp — cùng kết luận)

- **MetaGPT** (`FoundationAgents/MetaGPT`): mô phỏng công ty phần mềm (PM, architect, engineer, QA) để sinh code. ~71.556 star, lần push cuối 2026-01-21, MIT. (Nguồn thứ cấp: agentscouthq.com, tra 2026-12-07.)
- **CAMEL** (`camel-ai/camel`): framework multi-agent giao tiếp qua role-playing, thiên về nghiên cứu. Số star nguồn thứ cấp lệch nhau: ~17k (wind8ai, crawl 2026-05-28) vs 9.020 (AgentScout, ghi ngày 2026-12-02) — ghi cả hai, không chọn một bên. Apache-2.0.
- **AgentScope** (`agentscope-ai/agentscope`): framework của Alibaba, hỗ trợ message hub, MCP/A2A, observability, "distributed deployment". ~26k star (wind8ai) / 37.065 star, lần push cuối 2026-12-02 (AgentScout). Apache-2.0. Đây là framework duy nhất trong nhóm quảng cáo "distributed deployment" — nhưng agent vẫn chạy trong runtime AgentScope, không phải trên VM Muse.
- **Google ADK** (`google/adk-python`): toolkit code-first của Google, native A2A (`RemoteA2aAgent`, lệnh `adk api_server --a2a`). ~20.900+ star (tháng 7/2026, nguồn thứ cấp andrew.ooo), Apache-2.0.
- **Đánh giá chung:** (i) Tất cả đều là framework **in-process** — agent chạy trong runtime của chúng. Không framework nào điều phối được các agent đã đóng, đã host sẵn trên VM riêng như Muse. (ii)–(iv) Không dùng được, không thay thế, không bổ sung trực tiếp. Các framework mới nổi khác cùng nhóm (deer-flow ~70k star, OpenManus ~56k star, ruflo ~56k star, theo bảng wind8ai crawl 2026-05-28) cũng theo cùng mô hình in-process nên không xét riêng. (SUY LUẬN.)

## 3. Nhóm B — Giao thức giao tiếp agent-to-agent

### 3.1 Google A2A (Agent2Agent) — `a2aproject/A2A` ⭐ ứng viên số 2

- **Là gì:** protocol mở cho agent giao tiếp và tương tác — các agent "mờ" (opaque) chạy trên server khác nhau, framework khác nhau, vẫn cộng tác được. Giao tiếp chuẩn: **JSON-RPC 2.0 over HTTP(S)**; discovery qua **Agent Card**; đối tượng chuẩn **Task / Message / Artifact**; hỗ trợ đồng bộ, streaming (SSE) và push bất đồng bộ. SDK chính thức: Python, Go, JS, Java, .NET, Rust. (FACT, theo README repo.)
- **Số liệu (xác minh trực tiếp bằng cách mở repo ngày 2026-12-07):** **26.863 star, 2.743 fork**, 675 commit, license Apache-2.0, tạo 2025-03-25, không archive. Phiên bản v1.0.1 (tháng 5/2026) theo awesome-a2a. Dự án thuộc Linux Foundation, do Google đóng góp.
- **Đánh giá:**
  - (i) **Chạy được một phần — với điều kiện.** A2A yêu cầu mỗi agent expose mình thành một **A2A server** (endpoint HTTP công khai + Agent Card). Muse VM không có địa chỉ công khai nên **Muse không thể làm A2A server trực tiếp**. Nhưng A2A là protocol, không phải runtime: hệ có thể dùng **"A2A-shaped"** — mượn schema Task/Message/Artifact + Agent Card để chuẩn hóa tin nhắn đi qua kênh đã có (Telegram hoặc task API), không cần chạy server A2A thật. (SUY LUẬN từ spec A2A + ràng buộc VM.)
  - (ii) Khắc phục: **schema task chuẩn** (hết JSON tự chế dễ vỡ, hết lệch mã như vụ JOB- vs TASK- ngày 07/12), **discovery qua Agent Card** (thay cho bảng ánh xạ việc → bot viết tay), **task lifecycle chuẩn** (submitted/working/completed/failed + artifact). Không khắc phục: độ trễ (vẫn phụ thuộc transport), trần 20 bot (A2A không liên quan Telegram). (SUY LUẬN.)
  - (iii) **$0** (spec mở, Apache-2.0). Độ phức tạp thấp: viết một JSON Schema cho tin TASK theo hình dạng A2A + một bước validate ở mỗi đầu; không cần server, không cần SDK nếu chỉ mượn schema. (ĐỀ XUẤT.)
  - (iv) **Bổ sung — Telegram vẫn là transport.** A2A là hình dạng của tin nhắn, Telegram là đường đưa thư. (ĐỀ XUẤT.)

### 3.2 Anthropic MCP (Model Context Protocol) — `modelcontextprotocol/servers`

- **Là gì:** protocol mở của Anthropic (11/2024) cho LLM app kết nối tới tool và nguồn dữ liệu — tools, resources, prompts — qua stdio hoặc Streamable HTTP. Repo `servers` chỉ chứa các **reference implementation** (Filesystem, Git, Memory, Fetch...), không phải giải pháp production. (FACT, theo README repo.)
- **Đánh giá:**
  - (i) MCP là protocol **agent ↔ tool**, không phải **agent ↔ agent** — đừng nhầm hai việc. Nhưng nó chạy được với Muse theo một cách khác: **kho task có thể expose thành một MCP server (Streamable HTTP)** để mỗi Muse gọi như một tool qua hệ connector của mình. Workspace này đã dùng MCP server tự host (vd TikTok Muse Hub, ComfyUI) nên mẫu này không lạ. (SUY LUẬN.)
  - (ii) Khắc phục: task API có interface chuẩn để gọi (tool call thay vì curl tay), mỗi Muse dùng chung một interface. Không khắc phục: vẫn phải xây kho task phía sau; không sửa độ trễ Telegram hay trần bot. (SUY LUẬN.)
  - (iii) Cần host MCP server (Worker hoặc VPS); độ phức tạp trung bình. (ĐỀ XUẤT.)
  - (iv) **Bổ sung — là interface của task API** (xem §4.1), không thay Telegram. (ĐỀ XUẤT.)

### 3.3 AGNTCY — `agntcy` (Linux Foundation)

- **Là gì:** bộ infra "Internet of Agents" của Cisco Outshift (mở source tháng 3/2025, về Linux Foundation 29/07/2025, 65+ công ty ủng hộ). Thành phần: **OASF** (schema mô tả agent), **Agent Directory** (`dir`, registry liên hợp để publish/discover agent), **SLIM** (messaging mã hóa, pub/sub + request/reply), **Identity** (verifiable credentials), observability. Thiết kế để **tương tác với A2A và MCP, không thay thế chúng** — Directory có thể index A2A Agent Card và MCP server. (FACT, theo linuxfoundation.org + safeguard.sh + rywalker.com, tra 2026-12-07.)
- **Số liệu:** ~2.066 star trên toàn bộ 48 repo của org (tháng 6/2026, rywalker.com); repo Directory `dir` release v1.9.2 (2026-11-25), đổi lần cuối 2026-12-04 (modelmoot.com). Adoption còn yếu so với A2A.
- **Đánh giá:** (i) **Chưa chạy được với Muse nếu không có cầu nối.** SLIM cần client chạy được giao thức của nó; Muse không chạy được SLIM client trực tiếp. Directory thì có thể dùng như fleet registry có chuẩn — nhưng fleet chỉ có 2–3 bot, một file `FLEET.md` trong repo đã đủ. (ii) Về lâu dài cho discovery + identity + messaging mã hóa, nhưng ở quy mô hiện tại là quá nặng. (iii) Độ phức tạp cao (nhiều component, nhiều repo). (iv) **Không thay Telegram, không bổ sung ngay.** Theo dõi sau, không thử lúc này. (ĐỀ XUẤT.)

## 4. Nhóm C — Message bus / hàng đợi / kho trạng thái chia sẻ

### 4.1 Cloudflare Worker + D1 (+ Queues / Durable Objects) ⭐ ứng viên số 1

- **Là gì:** Worker là serverless chạy code JS/TS trên edge của Cloudflare; D1 là SQLite có host; Queues là hàng đợi; Durable Objects là compute có trạng thái (mỗi object một SQLite). Tất cả gọi được qua **HTTPS**. (FACT, theo developers.cloudflare.com qua các nguồn tổng hợp dưới đây.)
- **Giá (nguồn thứ cấp trích trang giá chính thức của Cloudflare, đọc 2026-11-20–12-01):** Workers Free 100k request/ngày; Workers Paid $5/tháng (10M request + 30M CPU-ms/tháng). D1 Free: 5 GB storage, 5M dòng đọc/ngày, 100k dòng ghi/ngày. KV Free: 100k đọc/ngày, 1k ghi/ngày. Queues Free: 10k operation/ngày, giữ tin 24h. Durable Objects Free: 100k request/ngày, 13k GB-s/ngày, SQLite 5 GB. (Nguồn: turbostarter.dev 2026-11-20, agentdeals.dev 2026-11-23, bigappledigital.nyc 2026-11-28 — đều trích developers.cloudflare.com.)
- **Đánh giá:**
  - (i) **Chạy được — khớp hoàn toàn với ràng buộc.** Mọi Muse gọi HTTPS ra ngoài bằng curl/fetch, đúng đường egress của VM. Không cần webhook, không cần server tự quản, không cần filesystem chung. (SUY LUẬN.)
  - (ii) Khắc phục được nhiều nhất trong các ứng viên: **task API thật** (claim nguyên tử chống hai bot cùng nhận một task, trạng thái chuẩn, evidence link), **trạng thái chia sẻ thật** (D1 thay cho Sheet làm nguồn sự thật cho task), **audit log tập trung**, và giảm phụ thuộc vào parse tin Telegram (dữ liệu task lấy từ API; Telegram chỉ còn báo "có task mới"). Không khắc phục: trần 20 bot (bot vẫn cần cho mặt tiền người), độ trễ *thông báo* (vẫn qua Telegram; nhưng dữ liệu task không còn phải chờ Telegram). (SUY LUẬN.)
  - (iii) **$0 ở free tier** với lưu lượng 2–3 Muse; $5/tháng nếu vượt. Công viết: 1 Worker + schema D1 (vài trăm dòng), mỗi Muse thêm helper curl hoặc một custom connector. User đã có skill `cloudflare-platform` và đang dùng Workers Free — không thêm vendor mới. (FACT về skill + SUY LUẬN về công viết.)
  - (iv) **Bổ sung — Telegram giữ vai trò mặt tiền + thông báo cho người.** Task API là kho phía sau. (ĐỀ XUẤT.)

### 4.2 Cloudflare Agents SDK — `cloudflare/agents`

- **Là gì:** SDK xây agent có trạng thái trên Durable Objects: state đồng bộ, scheduling, sub-agent, hỗ trợ MCP, hibernation khi idle. (FACT, theo README/docs Cloudflare.)
- **Số liệu:** ~6.184 star, 880 fork (krons.fiu.wtf, head 2026-11-29), license MIT, phiên bản `agents` 0.34.1 (2026-11-25).
- **Đánh giá:** (i) Agent của SDK **chạy trên Cloudflare**, không chạy trên VM Muse — Muse không phải là một Cloudflare Agent. Nhưng có thể dùng SDK để xây một **"coordinator" có trạng thái** trên Cloudflare mà các Muse gọi qua HTTP/WebSocket. (ii) Cho coordinator mạnh hơn Worker+D1 thuần (scheduling, sub-agent, hibernation). (iii) Cùng hạ tầng Cloudflare, cùng free tier DO; nhưng phức tạp hơn Worker+D1 vì thêm một runtime agent. (iv) **Bổ sung; là phương án nặng hơn của §4.1** — chỉ dùng khi coordinator cần logic phức tạp (lập lịch, sub-agent). Không khuyến nghị làm đầu tiên. (ĐỀ XUẤT.)

### 4.3 NATS + JetStream — `nats-io/nats-server`

- **Là gì:** messaging server gọn nhẹ (một binary Go), pub/sub + request/reply; JetStream thêm stream bền, consumer group, ACK redelivery, KV store. (FACT, theo nats.io + reviewramble.com.)
- **Số liệu:** ~21k star, phiên bản 2.15.2 (2026-10-26), Apache-2.0, dự án CNCF. Synadia Cloud: Personal free (10 connection, 5 GiB storage), Starter $49/tháng.
- **Đánh giá:** (i) **Không chạy thẳng được từ VM Muse.** NATS dùng giao thức TCP riêng (cổng 4222); egress của VM Muse đi qua proxy HTTP(S) (SSH ra ngoài đã bị chặn — theo `~/TOOLS.md`), TCP thô gần như chắc chắn không qua được. NATS có hỗ trợ WebSocket nhưng Muse không có NATS client; muốn dùng phải viết **cầu nối HTTP → NATS**, lúc đó lợi thế của NATS mất gần hết so với Worker+D1 thuần. (SUY LUẬN.)
  - (ii) Nếu có cầu nối thì cho queue bền, KV, redelivery — khắc phục được mất tin và trạng thái chia sẻ. Nhưng cầu nối là thêm một lớp phải duy trì. (iii) Tự host trên VPS $0–4/tháng (nếu đã có VPS) hoặc Synadia Cloud $49/tháng. (iv) Bổ sung (làm bus phía sau), không thay Telegram. **Không khuyến nghị** — Worker+D1 đơn giản hơn cho cùng việc. (ĐỀ XUẤT.)

### 4.4 Supabase (Postgres + REST tự sinh) — ứng viên số 3 (dự phòng)

- **Là gì:** Postgres có host + REST/GraphQL tự sinh từ schema + auth + storage + realtime. Muse gọi REST bằng curl qua HTTPS. (FACT, theo supabase.com/pricing qua các nguồn tổng hợp.)
- **Giá (nguồn thứ cấp, đọc 2026-09-29–11-2026):** Free $0 — 2 project, database 500 MB, **unlimited API request**, 5 GB egress, 1 GB storage; **project pause sau 1 tuần không có request**. Pro $25/tháng — database 8 GB, 250 GB egress, không pause, backup hàng ngày.
- **Đánh giá:**
  - (i) **Chạy được** — REST qua HTTPS, đúng đường egress của VM. (ii) Có task store Postgres thật + REST + realtime (realtime cần WebSocket giữ lâu — Muse không giữ được nên vẫn poll REST). Khắc phục được task API + trạng thái chia sẻ như §4.1. (iii) Free $0 nhưng có bẫy pause sau 7 ngày idle — fleet poll mỗi phút nên khó pause, nhưng nếu hệ dừng poll (vd nghỉ lễ) thì project pause và fleet gãy cho tới khi restore tay; Pro $25/tháng gỡ được pause, đắt gấp 5 lần Workers Paid ($5). Thêm một vendor/account mới phải quản. (iv) **Bổ sung — là phương án thay thế cho §4.1** nếu không muốn viết Worker. Xếp sau §4.1 vì user đã có Cloudflare và Pro đắt hơn. (ĐỀ XUẤT.)

## 5. Nhóm D — Quản lý fleet bot Telegram

Tìm được 4 repo đáng chú ý — **không repo nào khớp hệ Muse**, nhưng có ý tưởng vay được:

- **AgentForge** (`Martin-Rancourt/AgentForge`): biến Telegram Supergroup + Forum Topics thành workspace đa-agent; mỗi topic route tới một agent Claude riêng (identity, model, memory riêng); có `message_router.py` + MCP server. **Không khớp:** agent là process Claude CLI chạy trên **một máy tự quản** — Muse là tài khoản host, không phải CLI local. Vay được ý tưởng: route tin theo topic/thread thay vì theo mention. (FACT, theo PyPI/README repo.)
- **OpenClaw multi-agent kit** (`raulvidis/openclaw-multi-agent-kit`): template chạy team agent trên **OpenClaw** + Telegram supergroup (10 agent, mỗi agent một bot, bot-to-bot qua `sessions_send`). **Không khớp:** yêu cầu chạy nền tảng OpenClaw; Muse không phải OpenClaw. Vay được ý tưởng: escalation chain + topic-based team channel. (FACT, theo README repo.)
- **GolemBot** (`0xranx/golembot`): gateway nối coding agent chạy local (Claude Code, Cursor, Codex, OpenCode) tới Slack/Telegram/Discord... + fleet dashboard. **Không khớp:** agent chạy local, Muse không phải CLI local. Vay được ý tưởng: fleet dashboard tập trung. (FACT, theo README repo.)
- **belfry** (lab.mattharte.com/belfry): nhiều máy Claude Code dùng chung một bot Telegram, daemon + plugin MCP, peer mesh gossip state, **failover ~30–90s** khi host giữ bot chết. **Không khớp:** cho Claude Code session trên máy tự quản. Vay được ý tưởng: **hub dự phòng + failover** (đã nêu trong tài liệu nâng cấp §2-D). (FACT, theo trang dự án.)

## 6. Bảng tổng hợp đánh giá

| Giải pháp | Chạy được với Muse cô lập? | Khắc phục được gì? | Chi phí / phức tạp thêm | Thay hay bổ sung? |
|---|---|---|---|---|
| LangGraph | Không (in-process) | — | — | Không dùng được |
| CrewAI | Không (in-process) | — | — | Không dùng được |
| AutoGen | Không + đã archive | — | — | Loại |
| Microsoft Agent Framework | Không (in-process SDK) | — | — | Không dùng được |
| MetaGPT / CAMEL / AgentScope / ADK | Không (in-process) | — | — | Không dùng được |
| **A2A (schema)** | Một phần (mượn schema, không chạy server) | Schema task chuẩn, discovery, lifecycle | $0, viết JSON Schema + validate | Bổ sung |
| MCP (task-store server) | Có (qua Streamable HTTP) | Interface chuẩn để gọi task API | Cần host server | Bổ sung (interface của §4.1) |
| AGNTCY | Chưa (cần cầu nối SLIM) | Discovery/identity/messaging | Cao, nhiều component | Theo dõi sau |
| NATS | Không thẳng được (cần TCP / cầu nối HTTP) | Queue bền, KV, redelivery | VPS $0–4 hoặc $49/tháng + cầu nối | Không khuyến nghị |
| **Cloudflare Worker + D1** | **Có (HTTPS)** | **Task API, trạng thái chia sẻ, audit, chống claim trùng** | **$0 free tier; $5/tháng nếu vượt** | **Bổ sung** |
| Cloudflare Agents SDK | Có, làm coordinator (không phải làm Muse) | Coordinator có trạng thái + scheduling | Cùng free tier, phức tạp hơn §4.1 | Bổ sung (nặng hơn) |
| Supabase | Có (REST qua HTTPS) | Task store Postgres + REST | Free $0 (bẫy pause) / Pro $25/tháng | Bổ sung (dự phòng cho §4.1) |
| AgentForge / OpenClaw kit / GolemBot / belfry | Không (agent chạy máy tự quản) | Chỉ vay ý tưởng | — | Không dùng được |

## 7. Xếp hạng: 3 giải pháp đáng thử nhất + PoC nhỏ nhất cho từng cái

### Hạng 1 — Cloudflare Worker + D1 làm task API (bổ sung, giữ Telegram làm mặt tiền)

- **Vì sao hạng 1:** khắc phục được nhiều nhược điểm nhất (không có task API, không có trạng thái chia sẻ, claim trùng, audit rời rạc), khớp hoàn toàn với ràng buộc (HTTPS ra ngoài), $0 ở free tier, user đã có Cloudflare + skill `cloudflare-platform`, không thêm vendor.
- **PoC nhỏ nhất (1 buổi, không chạm hệ đang chạy):**
  1. Tạo 1 Worker + 1 bảng D1 `tasks` (id, title, assignee, status, evidence_url, updated_at) + 3 endpoint: `POST /tasks` (tạo), `POST /tasks/:id/claim` (claim nguyên tử — chỉ thành công nếu status còn `open`), `POST /tasks/:id/done` (xong kèm evidence). Auth bằng một secret header (mỗi Muse giữ trong vault của mình, không ghi vào file/chat).
  2. Chạy **một task thật** qua API: hub tạo TASK-003 trên API → Research claim qua API → Research done qua API kèm link evidence. Telegram trong PoC này chỉ gửi tin báo "có task mới / task xong", không còn mang dữ liệu task.
  3. Đo: (a) hai bot cùng claim một task — chỉ một bên thành công (chứng minh chống claim trùng mà Sheet + Telegram không làm được); (b) độ trễ từ lúc hub tạo tới lúc Research thấy (so với ~37s trung bình qua Telegram).
  4. Tiêu chí pass: claim trùng bị chặn + task đi hết vòng tạo → claim → done qua API mà không lỗi. Nếu pass thì mới bàn tới việc chuyển dần task sang API (Telegram vẫn giữ vai trò báo + mặt tiền người).
- **Lưu ý:** PoC này chỉ thử, chưa thay hệ đang chạy; TASK-BOARD Sheet vẫn là nguồn sự thật cho tới khi founder quyết chuyển. (ĐỀ XUẤT.)

### Hạng 2 — Mượn schema Task của A2A cho tin nhắn TASK (bổ sung, $0)

- **Vì sao hạng 2:** rẻ nhất ($0, không hạ tầng), sửa đúng lỗi đang gặp (JSON tự chế dễ vỡ, lệch mã JOB- vs TASK-), có spec chuẩn + SDK để đối chiếu, và không cần chạy server A2A thật.
- **PoC nhỏ nhất (không code server, chỉ chuẩn hóa tin):**
  1. Viết một JSON Schema cho tin TASK theo hình dạng A2A (Task: id, status, assignee; Message: parts[]; Artifact: evidence) — đặt trong repo `timaivn/muse-ai-cowork`.
  2. Hub gửi follow-up của TASK-002 dưới dạng JSON theo schema đó (nằm trong tin Telegram như hiện tại); Research parse + validate theo schema rồi mới hành động; nếu sai schema thì trả lời NOTE báo lỗi thay vì đoán.
  3. Đo: tỉ lệ parse thành công + số lần lệch mã (JOB- vs TASK-) trước/sau. Tiêu chí pass: 5/5 tin TASK parse đúng ngay lần đầu.
- **Lưu ý:** đây là "A2A-shaped", không phải A2A đầy đủ (Muse không expose A2A server được). Ghi rõ điều này trong schema để không ai tưởng hệ đã "chạy A2A". (ĐỀ XUẤT.)

### Hạng 3 — Supabase làm task store thay thế (dự phòng cho hạng 1)

- **Vì sao hạng 3:** chỉ thử khi không muốn viết Worker (vd muốn Postgres + REST có sẵn thay vì tự code API). REST tự sinh, free tier unlimited request.
- **PoC nhỏ nhất:**
  1. Tạo 1 project Supabase free + 1 bảng `tasks` (cùng cột như PoC hạng 1), bật REST.
  2. Hub + Research làm một task qua `curl` với anon key (đọc) / service key (ghi) — key giữ trong vault từng Muse.
  3. Đo: độ trễ REST + kiểm tra project có bị pause không sau 7 ngày (cần một cron ping giữ ấm — đây chính là điểm yếu cần đo).
  4. Tiêu chí pass: task đi hết vòng qua REST; nếu project pause hoặc Pro $25/tháng là bắt buộc thì thua hạng 1 và dừng ở đây.
- **Lưu ý:** Supabase và Worker+D1 là hai phương án cho cùng một việc (kho task) — chỉ chọn một, không chạy song song hai kho. (ĐỀ XUẤT.)

## 8. Kết luận: có nên thay Telegram bot-to-bot không?

**Không — Telegram bot-to-bot vẫn là tối ưu ở quy mô hiện tại (2–3 Muse), với vai trò là đường đưa thư + mặt tiền cho người.** (ĐỀ XUẤT — dựa trên toàn bộ đánh giá trên.)

Vì sao:

1. **Không có framework nào thay được nó cho agent đã host sẵn.** Mọi framework đa-agent đều giả định agent chạy trong runtime của chúng. Hệ này không có runtime chung — mỗi Muse là một "hộp đen" đã host sẵn trên VM riêng. Telegram bot-to-bot là một trong rất ít cầu nối được thiết kế cho đúng trường hợp này (agent mờ, chạy ở nơi khác nhau, chỉ gặp nhau qua tin nhắn). A2A cũng thiết kế cho trường hợp này — nhưng A2A là spec, vẫn cần một transport; Telegram hiện đang làm transport đó. (SUY LUẬN.)
2. **Telegram đã kiểm chứng đầu-cuối bằng PoC thật** (PoC-1 DM 2 chiều, PoC-2 5/5 tin tới đủ, PoC-4 chống loop, connector + cron + `/poll` đều PASS ngày 07/12), trong khi mọi phương án thay thế đều chưa có bằng chứng nào chạy được với Muse. (FACT, theo ADR-0002.)
3. **Chi phí thay thế cao hơn lợi ích ở quy mô 2–3 Muse.** Telegram tốn $0 hạ tầng mới; trần 20 bot chưa chạm (17/20); độ trễ ~37s chấp nhận được cho task bất đồng bộ; Sheet đủ làm board ở lượng task hiện tại. (FACT + SUY LUẬN.)
4. **Cái cần sửa không nằm ở Telegram mà nằm ở phía sau nó và trong hình dạng tin nhắn** — task API (hạng 1) và schema A2A-shaped (hạng 2). Cả hai đều giữ Telegram nguyên vẹn. (ĐỀ XUẤT.)

**Nên xem xét lại khi một trong các điều kiện này xuất hiện:** fleet trên 5–6 Muse (trần bot và việc điều phối bằng tin nhắn bắt đầu rối); task/ngày cao tới mức ghi board bằng tay trễ/lệch thường xuyên; hai bot cùng claim một task gây lỗi thật; hoặc Telegram đổi luật bot-to-bot. Tới lúc đó, hạng 1 (Worker+D1) là bước chuyển đầu tiên — vẫn giữ Telegram làm mặt tiền. (ĐỀ XUẤT.)

## 9. CHƯA XÁC MINH

- Số star của LangGraph (~36,7k), CrewAI (55,1k/61,6k), MAF (~11,2k), MetaGPT (~71,5k), CAMEL (9k–17k), AgentScope (26k/37k), ADK (~20,9k), NATS (~21k), Agents SDK (~6,2k), AGNTCY (~2k) đều lấy từ **nguồn thứ cấp** (dev.co, agentscouthq.com, agent-orchestrators.com, rywalker.com, krons.fiu.wtf, andrew.ooo, reviewramble.com) — chỉ có A2A (26.863 star) là mở trực tiếp repo để xác minh ngày 2026-12-07. Các số thứ cấp có thể lệch nhau (vd CrewAI, CAMEL) — đã ghi cả hai nguồn khi lệch.
- Giá Cloudflare và Supabase lấy từ nguồn thứ cấp trích trang giá chính thức (đọc 2026-09-29–12-01) — cần đối chiếu lại trang giá chính thức trước khi trả tiền.
- Muse VM có gọi được WebSocket/NATS qua egress không — chưa test; kết luận "TCP thô không qua được" dựa trên việc SSH ra ngoài đã bị chặn (theo `~/TOOLS.md`) — là suy luận, chưa phải bằng chứng đo trực tiếp.
- MCP server Streamable HTTP có gọi được từ hệ connector của Muse không — workspace đã dùng MCP server stdio tự host; gọi MCP qua HTTP từ xa chưa kiểm chứng.
- AgentScope "distributed deployment" cụ thể triển khai ra sao — chỉ đọc mô tả, chưa đọc sâu tài liệu triển khai của nó.
- A2A v1.0.1 có thay đổi gì về Task lifecycle so với bản 1.0.0 không — chưa đọc diff giữa hai bản.

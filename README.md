# musAI

Workspace nghiên cứu toàn bộ **kiến trúc nghiệp vụ của MuseAI và VM MuseAI** — người không biết code đọc xong cũng hiểu MuseAI là gì, chạy ở đâu, làm được gì, và làm việc với nó như thế nào.

- **Đường dẫn chuẩn:** `~/workspace/musAI` (`/home/hatch/workspace/musAI`)
- **Ngày tạo:** 2026-12-06
- **Tên gọi:** `musAI` — viết đúng như user đặt. Không đổi thành `muse-ai`, `MuseAI` hay `musai` trong tên thư mục.
- **Lưu ý đường dẫn:** `/workspace/musAI` không tồn tại — `/workspace` là đường dẫn ephemeral, đã mất hẳn ngày 2026-10-28 (xem `~/workspace/AGENTS.md`). Workspace này ở vị trí bền vững `~/workspace/` theo quy ước chung.

## Workspace này là gì, không phải là gì

- **Là:** nơi tập hợp kiến thức chung, dùng lại được, về MuseAI — sản phẩm, VM, agent, skill, connector, tự động hoá, nghiệp vụ người dùng, mô hình kinh doanh, bảo mật và vận hành.
- **Không phải:** nơi chứa dữ liệu riêng của một dự án cụ thể (Zalo Mini App, TikTok Hub, VLST…). Các dự án đó giữ workspace riêng của chúng và chỉ trỏ tới đây khi cần.
- **Không phải:** bản sao của tài liệu tutor hay của goal. Nó trỏ tới chúng, không copy chúng.

## Cấu trúc (ADR-0001)

```
musAI/
├── kien-thuc-chung/          # 10 nhóm kiến thức chung về MuseAI (xem README trong đó)
│   ├── 01-tong-quan-san-pham/
│   ├── 02-kien-truc-vm-ha-tang/
│   ├── 03-agent-tri-nho-dinh-danh/
│   ├── 04-skills-playbook/
│   ├── 05-connectors-ket-noi-ngoai/
│   ├── 06-tu-dong-hoa-cron-hooks-subagent/
│   ├── 07-nghiep-vu-nguoi-dung-use-cases/
│   ├── 08-mo-hinh-kinh-doanh-saas/
│   ├── 09-bao-mat-quyen-rieng-tu-phe-duyet/
│   └── 10-van-hanh-kiem-chung-chat-luong/
├── nghien-cuu/               # log từng lượt nghiên cứu (ngày, phạm vi, file ra)
├── docs/adr/                 # quyết định khó đảo của toàn workspace
├── AGENTS.md / CONTEXT.md / CONTEXT-MAP.md / CLAUDE.md / GLOSSARY.md
└── README.md                 # file này
```

## File context

- `AGENTS.md` — cách làm việc trong workspace này (SSOT).
- `CONTEXT.md` — thuật ngữ, điều bất biến, ranh giới, phạm vi.
- `CONTEXT-MAP.md` — bản đồ: kiến thức chung ở đâu, nguồn cũ ở đâu.
- `GLOSSARY.md` — SSOT thuật ngữ (định nghĩa + cụm từ KHÔNG dùng).
- `CLAUDE.md` — pointer mỏng cho Claude Code.
- `docs/adr/0001-cau-truc-workspace-musai.md` — quyết định cấu trúc.

## Nguồn đã có trước khi tạo workspace này — trỏ tới, không copy

| Nguồn | Nội dung | Trạng thái |
|---|---|---|
| `~/workspace/tutor/kien-truc-he-thong-muse-ai.md` | Tài liệu kiến trúc hệ thống MuseAI, 673 dòng, ngày đo số liệu 2026-11-07 (đếm lại 2026-12-06) | Tài liệu gốc, đang dùng |
| `~/workspace/ideas/muse-ai-kien-truc-cap-nhat-2026-11-07/` | Lượt cập nhật tutor 2026-11-07: plan, checks, progress, research A/B/C | Đã duyệt plan, đã sửa tài liệu đích |
| `~/workspace/ideas/muse-ai-kien-truc-va-tro-ly-ca-nhan/` | Tài liệu kỹ thuật MuseAI 2026-10-28 (511 dòng) + tài liệu giới thiệu + research A–F | Nguồn gốc 2026-10-28 |
| `~/workspace/ideas/museai-vm-scan-reconcile-optimize-system-architecture/` | Lượt rà soát / tối ưu VM 2026-12-01 | Tham khảo khi làm nhóm 02 + 10 |
| `~/workspace/goals/muse-ai-architecture-documentation/` | Goal `goal_607b455b62e1`: bộ 2 tài liệu (tài liệu kỹ thuật vận hành + bài giới thiệu cho người dùng) | Goal đang mở; workspace này là nơi nghiên cứu cho goal đó |
| `~/workspace/AGENTS.md` | Snapshot VM 2026-12-02 ~07:15: skill hệ thống 57, custom skill 162 dùng được, connector 209, custom connector 11, cron 43 | Snapshot — đếm lại trước khi trích dẫn sang ngày khác |
| `~/docs/muse.md` | Tài liệu sản phẩm Muse (Meta) | Đọc trước khi viết nhóm 01 |

## Trạng thái lúc tạo (2026-12-06)

- Workspace đã tạo xong khung: 6 file context + ADR-0001 + mục lục 10 nhóm kiến thức + log nghiên cứu.
- **Chưa có file nghiên cứu nội dung nào.** Mỗi nhóm trong `kien-thuc-chung/` mới chỉ có `README.md` ghi phạm vi + nguồn cần đọc đầu tiên + mục CHƯA XÁC MINH.
- Việc tạo workspace không phê duyệt bất kỳ bước nghiên cứu, sửa tài liệu, cài skill, tạo cron hay chi tiền nào — mỗi bước cần phê duyệt riêng.

## Trạng thái hiện tại — spec v1 đã duyệt, là bản chốt (2026-12-06 17:22 +07)

- **Ngày 2026-12-06 đã chạy xong 5 lượt nghiên cứu** (log trong `nghien-cuu/`): A kiểm kê VM bằng lệnh thật (11:23–11:31), B platform.muse.ai/docs (lượt 1 browser BLOCKED 11:24–12:09, lượt 2 web search 12:10), C docs nội bộ + đối chiếu tutor 2026-11-07, D hồ sơ Muse Mail (mailbox chưa tạo được vì tài khoản chưa đủ điều kiện), E extension Muse for Chrome qua MuseLink.
- **Outline spec đã duyệt ở checkpoint 1 (12:18 +07)**, kèm cả 5 quyết định D-Q1–D-Q5 (giữ từ "custom skill" nghĩa nội bộ VM, ghi rõ ở mọi chỗ dùng; 6 mục B thiếu lấy từ nguồn thay thế; nhóm 07 + 08 viết skeleton; không chạy status check 230 connector; chương Connector Platform đầy đủ).
- **Spec v1 đã viết xong cùng ngày 2026-12-06**: 10 file `2026-12-06-spec-day-du.md`, mỗi nhóm 1 file trong `kien-thuc-chung/` (01: 151 dòng, 02: 160, 03: 166, 04: 164, 05: 187, 06: 134, 07: 151, 08: 117, 09: 105, 10: 214 — tổng 1.549 dòng), README từng nhóm đã cập nhật trỏ tới file spec mới. GLOSSARY đã cập nhật theo D-Q1.
- **Danh sách CHƯA XÁC MINH hợp nhất: 52 mục (U-01–U-52)** trong file spec nhóm 10 §10.7 (gộp và khử trùng từ A 12 + B 19 + C 12 + D 7 + E 7 = 57 mục thô); tổng số mục liệt kê ở cuối 10 file là 104 (trùng lặp giữa các nhóm, vì cùng một mục xuất hiện ở nhiều nhóm).
- ✅ **Spec v1 ĐÃ DUYỆT ở checkpoint 2 ngày 2026-12-06 17:22 +07** (user nhắn "duyệt spec v1") — spec v1 là bản chốt. Phê duyệt spec không phê duyệt bất kỳ hành động nào bên trong nó (chạy status check, chạy validator, gửi phản hồi cho Meta, sửa tutor/goal…), mỗi việc cần phê duyệt riêng.

## Bước tiếp theo (sau khi spec v1 đã duyệt)

1. ~~**Duyệt spec v1**~~ — ✅ đã duyệt 2026-12-06 17:22 +07.
2. **Lượt nghiên cứu riêng cho nhóm 07 + 08** (sau checkpoint 2, khi user quyết) — use case người dùng thật + mô hình kinh doanh / SaaS, từ các workspace đã có (founder pack, Muse-AI-Factory…); cần phê duyệt riêng trước khi đọc memory/goals thật.
3. **Các lượt kiểm chứng tiếp theo (chưa duyệt)** — status check 230 connector, chạy lại validator custom skill, đọc toàn văn platform docs /docs khi mở được, tra Help Center cho các mục CHƯA XÁC MINH.

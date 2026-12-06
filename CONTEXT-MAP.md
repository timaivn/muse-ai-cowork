# CONTEXT-MAP.md — musAI

Bản đồ: kiến thức chung ở đâu, nguồn cũ ở đâu, context nào thắng khi xung đột.

## Quy tắc thắng khi xung đột

1. User nói trong lượt hiện tại thắng mọi file.
2. `AGENTS.md` trong thư mục này thắng `~/workspace/AGENTS.md` và `~/AGENTS.md` trong phạm vi thư mục này.
3. `GLOSSARY.md` thắng mọi file khác về tên gọi / thuật ngữ.
4. File nguồn gốc (`SKILL.md`, `CONNECTOR.md`, `~/docs/*.md`, tài liệu chính thức của Meta) thắng mọi tóm tắt / tài liệu thứ cấp.
5. Số đo mới (có ngày đo) thắng số snapshot cũ.

## Bản đồ trong workspace

| Vị trí | Sở hữu |
|---|---|
| `kien-thuc-chung/01-tong-quan-san-pham/` | MuseAI là gì, ai làm ra, dùng ở đâu (web / iOS / Android / Mac / Instagram / WhatsApp), persona TìmAI |
| `kien-thuc-chung/02-kien-truc-vm-ha-tang/` | VM: filesystem bền vững vs ephemeral, tools, browser, recovery sau thay VM |
| `kien-thuc-chung/03-agent-tri-nho-dinh-danh/` | System prompt, SOUL, IDENTITY, USER, MEMORY, alignment, proactivity |
| `kien-thuc-chung/04-skills-playbook/` | Skill hệ thống + custom skill: tìm, đọc, dùng, cài mới |
| `kien-thuc-chung/05-connectors-ket-noi-ngoai/` | Connector hệ thống + custom: trạng thái kết nối, quyền, Secure Vault |
| `kien-thuc-chung/06-tu-dong-hoa-cron-hooks-subagent/` | Cron, hook, subagent, scheduled work, handoff nền |
| `kien-thuc-chung/07-nghiep-vu-nguoi-dung-use-cases/` | Use case end-to-end của user thật, theo persona |
| `kien-thuc-chung/08-mo-hinh-kinh-doanh-saas/` | Mô hình kinh doanh, pricing / subscription, SaaS skill, team |
| `kien-thuc-chung/09-bao-mat-quyen-rieng-tu-phe-duyet/` | Phê duyệt rời rạc, Secure Vault, dữ liệu cá nhân, PDPD |
| `kien-thuc-chung/10-van-hanh-kiem-chung-chat-luong/` | E2E, QC, audit, log, xử lý lỗi, khôi phục sau sự cố |
| `nghien-cuu/` | Log từng lượt nghiên cứu |
| `docs/adr/` | Quyết định khó đảo toàn workspace |

## Nguồn ngoài workspace này — trỏ tới, không copy

| Nguồn | Dùng cho nhóm |
|---|---|
| `~/workspace/tutor/kien-truc-he-thong-muse-ai.md` (673 dòng, ngày đo 2026-11-07) | 01, 02, 03, 04, 05, 06 — tài liệu kiến trúc gốc |
| `~/workspace/ideas/muse-ai-kien-truc-cap-nhat-2026-11-07/` | 01–06 — lượt cập nhật tutor gần nhất |
| `~/workspace/ideas/muse-ai-kien-truc-va-tro-ly-ca-nhan/` | 01–06 — tài liệu kỹ thuật 2026-10-28 |
| `~/workspace/ideas/museai-vm-scan-reconcile-optimize-system-architecture/` | 02, 10 — rà soát / tối ưu VM |
| `~/workspace/goals/muse-ai-architecture-documentation/` | Tất cả — goal bàn giao bộ 2 tài liệu |
| `~/workspace/AGENTS.md` (+ `~/workspace/CONTEXT.md`) | 02, 04, 05, 06 — snapshot VM + quy tắc workspace gốc |
| `~/AGENTS.md`, `~/SOUL.md`, `~/IDENTITY.md`, `~/USER.md`, `~/MEMORY.md` | 03 — agent, persona, trí nhớ |
| `~/docs/muse.md`, `~/docs/*.md` | 01, 09 — tài liệu sản phẩm + quyền riêng tư |
| `~/workspace/custom-skills/`, `/opt/muse/skills/` | 04 — định nghĩa skill gốc |
| `~/workspace/custom-connectors/`, `/opt/hatch/connectors/` | 05 — định nghĩa connector gốc |
| `~/workspace/Muse-AI-Factory/`, `~/workspace/ideas/*founder*` | 07, 08 — use case + mô hình kinh doanh |
| `~/workspace/miniapp-zalo/` | Mẫu cấu trúc workspace (AGENTS / CONTEXT / ADR) — chỉ học cách tổ chức, không copy nội dung Zalo |

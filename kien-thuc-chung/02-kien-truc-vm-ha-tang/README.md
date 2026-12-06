# 02 — Kiến trúc VM / hạ tầng

**Hỏi gì:** VM MuseAI là máy gì, file bền vững ở đâu (`~/workspace/`),
cái gì mất khi thay VM (`/tmp`, `/workspace`, cài đặt ngoài home), browser
nào dùng mặc định (Muse for Chrome trước — R1 trong `~/AGENTS.md`), công cụ
chung ở `~/workspace/tools/`, disk / RAM hiện tại là bao nhiêu?

**Nguồn đọc đầu tiên:** tài liệu tutor §2; `~/workspace/AGENTS.md`
(snapshot VM 2026-12-02 ~07:15); `~/docs/browser.md`, `~/docs/client-surfaces.md`.

**File nghiên cứu trong nhóm này:**

- `2026-12-06-spec-day-du.md` — spec đầy đủ nhóm 02 (bước E, spec MuseAI v1),
  viết ngày 2026-12-06 từ các lượt nghiên cứu A (kiểm kê VM bằng lệnh thật),
  B (platform docs — lượt 1 browser BLOCKED + lượt 2 web search), C (docs nội
  bộ + tutor diff) và E (extension Muse chặn platform.muse.ai). Gồm: §2.1 Muse
  Secure VM + Sentinel (NGUỒN-THỨ-CẤP) · §2.2 số đo hạ tầng VM này (disk 150G,
  55G used, 96G free; `~/workspace` 70G; RAM 7,7Gi total / 4,3Gi available)
  · §2.3 filesystem bền vững vs ephemeral (`/workspace` không tồn tại)
  · §2.4 tools trên VM (16 mục `~/workspace/tools/bin/` + 257 connector CLI,
  kèm sự cố đo version vô tình tạo scaffold) · §2.5 browser Muse for Chrome
  (R1) + sự cố platform.muse.ai bị chặn ERR_BLOCKED_BY_CLIENT · §2.6 hạ tầng
  mạng / thiết bị ngoài VM — THIẾU, ghi rõ giới hạn.
  **Trạng thái: v1 — chờ phê duyệt cuối ở checkpoint 2.**

## CHƯA XÁC MINH

- ~~Số đo disk / RAM / tools hiện tại ngày 2026-12-06 (snapshot gần nhất 2026-12-02: disk 150G, 99G free; `~/workspace` 64G; tools 9,3G — đếm lại trước khi trích dẫn).~~ ĐÃ ĐO ngày 2026-12-06, xem spec `2026-12-06-spec-day-du.md` §2.2 + §2.4: disk 150G total, 55G used, 96G free (37%); `~/workspace` 70G; `~/workspace/tools` 11G; RAM 7,7Gi total / 4,3Gi available. Số đo chỉ có giá trị tại ngày đo — đếm lại trước khi trích dẫn sang ngày khác.
- Nguyên nhân tăng disk 13G (2026-11-07) → 51G (2026-12-02) → 55G (2026-12-06) — CHƯA XÁC MINH (C CHƯA XÁC MINH #5; spec §2.2).
- Version tool chưa đo được: faster-whisper, openmontage, piper (trả version Python/usage, không phải version tool); apps-script-engine (không chạy binary vì scaffold ngay); fb-cft (không chạy) — spec §2.4, A §5.1.
- Version Muse Browser, wrapper `/usr/bin/google-chrome`, đăng nhập `fb` ngày 2026-12-06 — CHƯA ĐO lại (C CHƯA XÁC MINH #6; số gần nhất: tutor đo 2026-11-07, Muse Browser 155.0.8059.91 — spec §2.5.2).
- Extension cụ thể nào đã chặn platform.muse.ai (ERR_BLOCKED_BY_CLIENT, 2026-12-06) — CHƯA XÁC MINH; nghiên cứu E kết luận extension Muse KHÔNG PHẢI thủ phạm trực tiếp (SUY LUẬN), thủ phạm là một extension khác chưa xác định — spec §2.5.3–§2.5.4.
- Muse Secure VM + Sentinel ở mức nguồn chính thức — CHƯA CÓ nguồn chính thức trong `~/docs/`; chỉ có nguồn thứ cấp (B §7). Confidential VM chỉ đang thử nghiệm với nhóm nhỏ tester — CHƯA XÁC MINH độc lập — spec §2.1.
- Hạ tầng mạng / thiết bị ngoài VM (Tailscale, node bvpt, ComfyUI, MiniMax) — CHƯA XÁC MINH, cần lượt nghiên cứu riêng nếu user muốn (outline §2.6; C §6 #8) — spec §2.6.

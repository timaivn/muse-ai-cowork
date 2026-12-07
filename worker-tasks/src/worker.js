/**
 * muse-cowork-tasks — Task API cho hệ MuseAI Co-work (PoC).
 *
 * Transport: Cloudflare Worker + D1. Telegram chỉ làm thông báo; API này là
 * nguồn sự thật cho trạng thái task.
 *
 * Endpoints:
 *   POST /tasks              tạo task (code TASK-NNN, title, assignee, description)
 *   POST /tasks/:code/claim  nhận việc (nguyên tử: chỉ claim được khi đang 'đã giao')
 *   POST /tasks/:code/done   báo xong + evidence link (chỉ khi đang 'đang làm' hoặc 'chờ duyệt')
 *   GET  /tasks              danh sách, lọc ?status= & ?assignee=
 *   GET  /tasks/:code        chi tiết một task
 *   GET  /                  health check
 *
 * Trạng thái: 'đã giao' | 'đang làm' | 'chờ duyệt' | 'xong' | 'hủy'.
 * Envelope trả về: { ok, data, error, requestId } (theo skill cloudflare-platform).
 *
 * Auth (PoC): nếu Worker secret MUSE_API_KEY được cấu hình thì mọi request phải
 * kèm header X-Muse-Key trùng secret; nếu chưa cấu hình secret thì API mở (chế độ
 * PoC, chỉ dùng dữ liệu test) và trả thêm meta.auth = 'off (PoC)'. TRƯỚC KHI DÙNG
 * PRODUCTION BẮT BUỘC đặt secret (wrangler secret put MUSE_API_KEY hoặc qua API)
 * và phát secret cho từng Muse qua Secure Vault — không ghi secret vào file/chat/log.
 *
 * Không dùng Hono/Zod ở PoC này: viết JavaScript thuần, một file, không bước build,
 * để upload trực tiếp qua Cloudflare API (wrangler chưa đăng nhập được trên VM này).
 * Hono + Zod là mẫu khuyên dùng của skill cloudflare-platform cho bản production.
 */

const STATUSES = ["đã giao", "đang làm", "chờ duyệt", "xong", "hủy"];
const CODE_RE = /^TASK-[A-Z0-9]{1,20}$/;

function jsonResponse(payload, status, requestId) {
  const body = { ok: status < 400, requestId, ...payload };
  return new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json; charset=utf-8" },
  });
}

function err(requestId, status, message) {
  return jsonResponse({ error: message }, status, requestId);
}

function isNonEmptyString(v) {
  return typeof v === "string" && v.trim().length > 0;
}

function publicTask(row) {
  if (!row) return null;
  return {
    code: row.code,
    title: row.title,
    assignee: row.assignee,
    description: row.description,
    status: row.status,
    evidence: row.evidence,
    created_at: row.created_at,
    updated_at: row.updated_at,
  };
}

async function readJson(request) {
  try {
    const text = await request.text();
    if (!text.trim()) return { ok: false, error: "Body trống, cần JSON." };
    return { ok: true, value: JSON.parse(text) };
  } catch {
    return { ok: false, error: "Body không phải JSON hợp lệ." };
  }
}

export default {
  async fetch(request, env) {
    const requestId = crypto.randomUUID();
    const url = new URL(request.url);
    const method = request.method.toUpperCase();
    const path = url.pathname.replace(/\/+$/, "") || "/";

    // Auth: nếu secret đã cấu hình thì bắt buộc header X-Muse-Key.
    const authOff = !env.MUSE_API_KEY;
    if (!authOff) {
      const key = request.headers.get("X-Muse-Key");
      if (!key || key !== env.MUSE_API_KEY) {
        return err(requestId, 401, "Thiếu hoặc sai header X-Muse-Key.");
      }
    }
    const authMeta = authOff ? "off (PoC)" : "on";

    // Health check.
    if (method === "GET" && path === "/") {
      return jsonResponse(
        { data: { service: "muse-cowork-tasks", version: "0.1.0", auth: authMeta } },
        200,
        requestId
      );
    }

    // GET /tasks — danh sách + lọc theo status / assignee.
    if (method === "GET" && path === "/tasks") {
      const status = url.searchParams.get("status");
      const assignee = url.searchParams.get("assignee");
      if (status !== null && !STATUSES.includes(status)) {
        return err(requestId, 400, `status không hợp lệ. Cho phép: ${STATUSES.join(", ")}.`);
      }
      let sql = "SELECT * FROM tasks";
      const params = [];
      const where = [];
      if (status !== null) { where.push("status = ?"); params.push(status); }
      if (assignee !== null) { where.push("assignee = ?"); params.push(assignee); }
      if (where.length) sql += " WHERE " + where.join(" AND ");
      sql += " ORDER BY id ASC LIMIT 100";
      const { results } = await env.DB.prepare(sql).bind(...params).all();
      return jsonResponse(
        { data: results.map(publicTask), meta: { count: results.length, auth: authMeta } },
        200,
        requestId
      );
    }

    // GET /tasks/:code — chi tiết.
    if (method === "GET" && path.startsWith("/tasks/")) {
      const code = decodeURIComponent(path.slice("/tasks/".length));
      if (!CODE_RE.test(code)) {
        return err(requestId, 400, "Mã task không hợp lệ (dạng TASK-NNN).");
      }
      const row = await env.DB.prepare("SELECT * FROM tasks WHERE code = ?").bind(code).first();
      if (!row) return err(requestId, 404, `Không tìm thấy task ${code}.`);
      return jsonResponse({ data: publicTask(row), meta: { auth: authMeta } }, 200, requestId);
    }

    // POST /tasks — tạo task.
    if (method === "POST" && path === "/tasks") {
      const parsed = await readJson(request);
      if (!parsed.ok) return err(requestId, 400, parsed.error);
      const { code, title, assignee, description } = parsed.value;
      if (!isNonEmptyString(code) || !CODE_RE.test(code)) {
        return err(requestId, 400, "code bắt buộc, dạng TASK-NNN (vd TASK-010, TASK-TEST).");
      }
      if (!isNonEmptyString(title)) {
        return err(requestId, 400, "title bắt buộc, chuỗi không rỗng.");
      }
      if (!isNonEmptyString(assignee)) {
        return err(requestId, 400, "assignee bắt buộc (vd @museai_research_bot).");
      }
      if (description !== undefined && typeof description !== "string") {
        return err(requestId, 400, "description phải là chuỗi.");
      }
      const now = new Date().toISOString();
      try {
        await env.DB.prepare(
          "INSERT INTO tasks (code, title, assignee, description, status, evidence, created_at, updated_at) VALUES (?, ?, ?, ?, 'đã giao', NULL, ?, ?)"
        ).bind(code, title.trim(), assignee.trim(), description ?? null, now, now).run();
      } catch (e) {
        if (String(e.message || e).includes("UNIQUE constraint")) {
          return err(requestId, 409, `Task ${code} đã tồn tại.`);
        }
        throw e;
      }
      const row = await env.DB.prepare("SELECT * FROM tasks WHERE code = ?").bind(code).first();
      return jsonResponse({ data: publicTask(row), meta: { auth: authMeta } }, 201, requestId);
    }

    // POST /tasks/:code/claim — nhận việc, nguyên tử.
    if (method === "POST" && path.endsWith("/claim") && path.startsWith("/tasks/")) {
      const code = decodeURIComponent(path.slice("/tasks/".length, -"/claim".length));
      if (!CODE_RE.test(code)) {
        return err(requestId, 400, "Mã task không hợp lệ (dạng TASK-NNN).");
      }
      const now = new Date().toISOString();
      const result = await env.DB.prepare(
        "UPDATE tasks SET status = 'đang làm', updated_at = ? WHERE code = ? AND status = 'đã giao'"
      ).bind(now, code).run();
      if (result.meta.changes === 0) {
        const row = await env.DB.prepare("SELECT * FROM tasks WHERE code = ?").bind(code).first();
        if (!row) return err(requestId, 404, `Không tìm thấy task ${code}.`);
        return err(requestId, 409, `Không claim được: task ${code} đang ở trạng thái '${row.status}' (chỉ claim khi 'đã giao').`);
      }
      const row = await env.DB.prepare("SELECT * FROM tasks WHERE code = ?").bind(code).first();
      return jsonResponse({ data: publicTask(row), meta: { auth: authMeta } }, 200, requestId);
    }

    // POST /tasks/:code/done — báo xong + evidence.
    if (method === "POST" && path.endsWith("/done") && path.startsWith("/tasks/")) {
      const code = decodeURIComponent(path.slice("/tasks/".length, -"/done".length));
      if (!CODE_RE.test(code)) {
        return err(requestId, 400, "Mã task không hợp lệ (dạng TASK-NNN).");
      }
      const parsed = await readJson(request);
      if (!parsed.ok) return err(requestId, 400, parsed.error);
      const { evidence } = parsed.value;
      if (evidence !== undefined && typeof evidence !== "string") {
        return err(requestId, 400, "evidence phải là chuỗi (link bằng chứng).");
      }
      const now = new Date().toISOString();
      const result = await env.DB.prepare(
        "UPDATE tasks SET status = 'xong', evidence = ?, updated_at = ? WHERE code = ? AND status IN ('đang làm', 'chờ duyệt')"
      ).bind(evidence ?? null, now, code).run();
      if (result.meta.changes === 0) {
        const row = await env.DB.prepare("SELECT * FROM tasks WHERE code = ?").bind(code).first();
        if (!row) return err(requestId, 404, `Không tìm thấy task ${code}.`);
        return err(requestId, 409, `Không done được: task ${code} đang ở trạng thái '${row.status}' (chỉ done khi 'đang làm' hoặc 'chờ duyệt').`);
      }
      const row = await env.DB.prepare("SELECT * FROM tasks WHERE code = ?").bind(code).first();
      return jsonResponse({ data: publicTask(row), meta: { auth: authMeta } }, 200, requestId);
    }

    return err(requestId, 404, "Endpoint không tồn tại.");
  },
};

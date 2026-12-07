-- Migration 0001: tạo bảng tasks cho Task API MuseAI Co-work.
-- Đã chạy trên D1 muse-cowork-tasks (prod) và muse-cowork-tasks-dev (dev) ngày 2026-12-07.
-- KHÔNG sửa migration đã chạy; thay đổi sau này viết migration mới (0002, 0003...).
CREATE TABLE tasks (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  title TEXT NOT NULL,
  assignee TEXT NOT NULL,
  description TEXT,
  status TEXT NOT NULL DEFAULT 'đã giao' CHECK (status IN ('đã giao', 'đang làm', 'chờ duyệt', 'xong', 'hủy')),
  evidence TEXT,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
CREATE INDEX idx_tasks_status ON tasks(status);
CREATE INDEX idx_tasks_assignee ON tasks(assignee);

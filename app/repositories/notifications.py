from __future__ import annotations

import sqlite3
from typing import Any


class NotificationRepository:
    def __init__(self, conn: sqlite3.Connection):
        self.conn = conn

    def create(
        self,
        *,
        issue_id: str,
        channel: str,
        notification_type: str,
        message: str,
        created_at: str,
    ) -> dict[str, Any]:
        cursor = self.conn.execute(
            """
            INSERT INTO notifications(issue_id, channel, notification_type, message, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (issue_id, channel, notification_type, message, created_at),
        )
        row = self.conn.execute(
            "SELECT * FROM notifications WHERE id = ?",
            (cursor.lastrowid,),
        ).fetchone()
        assert row is not None
        return dict(row)

    def list_for_issue(self, issue_id: str) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT * FROM notifications WHERE issue_id = ? ORDER BY id ASC",
            (issue_id,),
        ).fetchall()
        return [dict(row) for row in rows]

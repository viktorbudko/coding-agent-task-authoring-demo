from __future__ import annotations

import sqlite3
from typing import Any

from app.utils.json_tools import to_json


class EventRepository:
    def __init__(self, conn: sqlite3.Connection):
        self.conn = conn

    def exists(self, event_id: str) -> bool:
        row = self.conn.execute("SELECT 1 FROM events WHERE event_id = ?", (event_id,)).fetchone()
        return row is not None

    def insert(
        self,
        *,
        event_id: str,
        issue_id: str,
        event_type: str,
        payload: dict[str, Any],
        occurred_at: str,
    ) -> None:
        self.conn.execute(
            """
            INSERT INTO events(event_id, issue_id, event_type, payload_json, occurred_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (event_id, issue_id, event_type, to_json(payload), occurred_at),
        )

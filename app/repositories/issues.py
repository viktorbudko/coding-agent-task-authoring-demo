from __future__ import annotations

import sqlite3
from typing import Any

from app.domain import DEFAULT_SLA_MINUTES, IssueStatus, Severity
from app.utils.clock import to_iso, utc_now


def _row_to_dict(row: sqlite3.Row | None) -> dict[str, Any] | None:
    if row is None:
        return None
    return dict(row)


class IssueRepository:
    def __init__(self, conn: sqlite3.Connection):
        self.conn = conn

    def get(self, issue_id: str) -> dict[str, Any] | None:
        row = self.conn.execute("SELECT * FROM issues WHERE id = ?", (issue_id,)).fetchone()
        return _row_to_dict(row)

    def create_from_event(
        self,
        *,
        issue_id: str,
        title: str,
        description: str,
        severity: str,
        source: str,
        occurred_at: str,
    ) -> dict[str, Any]:
        if severity not in {item.value for item in Severity}:
            raise ValueError(f"Unsupported severity: {severity}")
        self.conn.execute(
            """
            INSERT INTO issues (
                id, title, description, severity, status, owner, source,
                created_at, updated_at, resolved_at, sla_minutes, blocked_minutes, sla_score
            ) VALUES (?, ?, ?, ?, ?, NULL, ?, ?, ?, NULL, ?, 0, NULL)
            """,
            (
                issue_id,
                title,
                description,
                severity,
                IssueStatus.NEW.value,
                source,
                occurred_at,
                occurred_at,
                DEFAULT_SLA_MINUTES[severity],
            ),
        )
        issue = self.get(issue_id)
        assert issue is not None
        return issue

    def assign(self, *, issue_id: str, owner: str, occurred_at: str) -> dict[str, Any]:
        self.conn.execute(
            """
            UPDATE issues
            SET owner = ?, status = ?, updated_at = ?
            WHERE id = ? AND status != ?
            """,
            (owner, IssueStatus.IN_PROGRESS.value, occurred_at, issue_id, IssueStatus.RESOLVED.value),
        )
        issue = self.get(issue_id)
        if issue is None:
            raise KeyError(issue_id)
        return issue

    def block(self, *, issue_id: str, blocked_minutes: int, occurred_at: str) -> dict[str, Any]:
        self.conn.execute(
            """
            UPDATE issues
            SET status = ?, blocked_minutes = blocked_minutes + ?, updated_at = ?
            WHERE id = ? AND status != ?
            """,
            (
                IssueStatus.BLOCKED.value,
                max(0, blocked_minutes),
                occurred_at,
                issue_id,
                IssueStatus.RESOLVED.value,
            ),
        )
        issue = self.get(issue_id)
        if issue is None:
            raise KeyError(issue_id)
        return issue

    def resolve(self, *, issue_id: str, occurred_at: str, sla_score: int) -> dict[str, Any]:
        self.conn.execute(
            """
            UPDATE issues
            SET status = ?, resolved_at = ?, updated_at = ?, sla_score = ?
            WHERE id = ?
            """,
            (IssueStatus.RESOLVED.value, occurred_at, occurred_at, sla_score, issue_id),
        )
        issue = self.get(issue_id)
        if issue is None:
            raise KeyError(issue_id)
        return issue

    def seed_issue(
        self,
        *,
        issue_id: str,
        title: str = "Seed issue",
        severity: str = Severity.P2.value,
        status: str = IssueStatus.NEW.value,
        minutes_old: int = 0,
    ) -> dict[str, Any]:
        now = utc_now()
        created = to_iso(now)
        self.conn.execute(
            """
            INSERT INTO issues (
                id, title, description, severity, status, owner, source,
                created_at, updated_at, resolved_at, sla_minutes, blocked_minutes, sla_score
            ) VALUES (?, ?, '', ?, ?, NULL, 'test', ?, ?, NULL, ?, 0, NULL)
            """,
            (issue_id, title, severity, status, created, created, DEFAULT_SLA_MINUTES[severity]),
        )
        issue = self.get(issue_id)
        assert issue is not None
        return issue

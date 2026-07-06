from __future__ import annotations

import sqlite3
from typing import Any

from app.domain import EventType, Severity
from app.repositories.events import EventRepository
from app.repositories.issues import IssueRepository
from app.repositories.notifications import NotificationRepository
from app.services.notifications import create_resolution_notifications
from app.services.scoring import calculate_sla_score
from app.utils.clock import parse_datetime, to_iso


class WorkflowService:
    def __init__(self, conn: sqlite3.Connection):
        self.conn = conn
        self.issues = IssueRepository(conn)
        self.events = EventRepository(conn)
        self.notifications = NotificationRepository(conn)

    def ingest_event(
        self,
        *,
        event_id: str,
        issue_id: str,
        event_type: str,
        payload: dict[str, Any],
        occurred_at: str | None,
    ) -> dict[str, Any]:
        occurred = to_iso(parse_datetime(occurred_at))

        if self.events.exists(event_id):
            issue = self.issues.get(issue_id)
            if issue is None:
                raise KeyError(f"Duplicate event references missing issue {issue_id}")
            return {
                "event_id": event_id,
                "issue_id": issue_id,
                "accepted": False,
                "duplicate": True,
                "issue": issue,
                "notifications_created": 0,
            }

        try:
            if event_type == EventType.ISSUE_CREATED.value:
                issue = self._handle_created(issue_id=issue_id, payload=payload, occurred_at=occurred)
                notifications_created = 0
            else:
                issue = self.issues.get(issue_id)
                if issue is None:
                    raise KeyError(f"Issue {issue_id} must exist before {event_type}")

                if event_type == EventType.ISSUE_ASSIGNED.value:
                    issue = self.issues.assign(
                        issue_id=issue_id,
                        owner=str(payload.get("owner") or "unassigned"),
                        occurred_at=occurred,
                    )
                    notifications_created = 0
                elif event_type == EventType.ISSUE_BLOCKED.value:
                    issue = self.issues.block(
                        issue_id=issue_id,
                        blocked_minutes=int(payload.get("blocked_minutes") or 0),
                        occurred_at=occurred,
                    )
                    notifications_created = 0
                elif event_type == EventType.ISSUE_RESOLVED.value:
                    # Cross-module path: API -> event repository -> issue repository -> scoring -> notifications.
                    score = calculate_sla_score(issue, occurred)
                    persisted_issue = self.issues.resolve(
                        issue_id=issue_id,
                        occurred_at=occurred,
                        sla_score=score,
                    )
                    notifications = create_resolution_notifications(
                        notification_repo=self.notifications,
                        issue=persisted_issue,
                        occurred_at=occurred,
                    )
                    issue = persisted_issue
                    notifications_created = len(notifications)
                else:
                    raise ValueError(f"Unsupported event type: {event_type}")

            self.events.insert(
                event_id=event_id,
                issue_id=issue_id,
                event_type=event_type,
                payload=payload,
                occurred_at=occurred,
            )
            self.conn.commit()
            return {
                "event_id": event_id,
                "issue_id": issue_id,
                "accepted": True,
                "duplicate": False,
                "issue": issue,
                "notifications_created": notifications_created,
            }
        except Exception:
            self.conn.rollback()
            raise

    def _handle_created(self, *, issue_id: str, payload: dict[str, Any], occurred_at: str) -> dict[str, Any]:
        severity = str(payload.get("severity") or Severity.P2.value)
        title = str(payload.get("title") or "Untitled issue")
        description = str(payload.get("description") or "")
        source = str(payload.get("source") or "api")
        return self.issues.create_from_event(
            issue_id=issue_id,
            title=title,
            description=description,
            severity=severity,
            source=source,
            occurred_at=occurred_at,
        )

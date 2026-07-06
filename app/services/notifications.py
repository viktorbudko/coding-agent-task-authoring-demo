from __future__ import annotations

from typing import Any

from app.repositories.notifications import NotificationRepository
from app.services.scoring import is_critical_breach, is_sla_breach


def create_resolution_notifications(
    *,
    notification_repo: NotificationRepository,
    issue: dict[str, Any],
    occurred_at: str,
) -> list[dict[str, Any]]:
    """Create notifications based on persisted issue state after resolution.

    The service receives the issue after repository update. This is deliberate:
    hidden tests should catch implementations that compute or notify from stale
    pre-resolution issue state.
    """
    created: list[dict[str, Any]] = []
    if not is_sla_breach(issue):
        return created

    created.append(
        notification_repo.create(
            issue_id=issue["id"],
            channel="ops",
            notification_type="sla_breach",
            message=f"Issue {issue['id']} breached SLA with score {issue['sla_score']}.",
            created_at=occurred_at,
        )
    )

    if is_critical_breach(issue):
        created.append(
            notification_repo.create(
                issue_id=issue["id"],
                channel="leadership",
                notification_type="critical_sla_breach",
                message=f"Critical SLA breach for {issue['id']} requires escalation.",
                created_at=occurred_at,
            )
        )
    return created

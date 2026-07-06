from __future__ import annotations

from enum import StrEnum


class Severity(StrEnum):
    P0 = "P0"
    P1 = "P1"
    P2 = "P2"
    P3 = "P3"


class IssueStatus(StrEnum):
    NEW = "NEW"
    IN_PROGRESS = "IN_PROGRESS"
    BLOCKED = "BLOCKED"
    RESOLVED = "RESOLVED"


class EventType(StrEnum):
    ISSUE_CREATED = "issue.created"
    ISSUE_ASSIGNED = "issue.assigned"
    ISSUE_BLOCKED = "issue.blocked"
    ISSUE_RESOLVED = "issue.resolved"


DEFAULT_SLA_MINUTES: dict[str, int] = {
    Severity.P0.value: 30,
    Severity.P1.value: 120,
    Severity.P2.value: 24 * 60,
    Severity.P3.value: 3 * 24 * 60,
}

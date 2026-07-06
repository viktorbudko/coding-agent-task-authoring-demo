from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field

from app.domain import EventType, IssueStatus, Severity


class EventIn(BaseModel):
    event_id: str = Field(min_length=3)
    issue_id: str = Field(min_length=3)
    event_type: EventType
    payload: dict[str, Any] = Field(default_factory=dict)
    occurred_at: str | None = None


class IssueOut(BaseModel):
    id: str
    title: str
    description: str
    severity: Severity
    status: IssueStatus
    owner: str | None
    source: str
    created_at: str
    updated_at: str
    resolved_at: str | None
    sla_minutes: int
    blocked_minutes: int
    sla_score: int | None


class EventIngestionResult(BaseModel):
    event_id: str
    issue_id: str
    accepted: bool
    duplicate: bool
    issue: IssueOut
    notifications_created: int


class NotificationOut(BaseModel):
    id: int
    issue_id: str
    channel: str
    notification_type: str
    message: str
    created_at: str

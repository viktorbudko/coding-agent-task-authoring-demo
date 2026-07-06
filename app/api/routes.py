from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
import sqlite3
from typing import Iterator

from app.database import connect, run_migrations
from app.repositories.issues import IssueRepository
from app.repositories.notifications import NotificationRepository
from app.schemas.issue import EventIn, EventIngestionResult, IssueOut, NotificationOut
from app.services.workflow import WorkflowService

router = APIRouter()


def get_connection() -> Iterator[sqlite3.Connection]:
    conn = connect()
    run_migrations(conn)
    try:
        yield conn
    finally:
        conn.close()


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.post("/events", response_model=EventIngestionResult)
def ingest_event(event: EventIn, conn: sqlite3.Connection = Depends(get_connection)) -> dict:
    try:
        service = WorkflowService(conn)
        return service.ingest_event(
            event_id=event.event_id,
            issue_id=event.issue_id,
            event_type=event.event_type.value,
            payload=event.payload,
            occurred_at=event.occurred_at,
        )
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/issues/{issue_id}", response_model=IssueOut)
def get_issue(issue_id: str, conn: sqlite3.Connection = Depends(get_connection)) -> dict:
    issue = IssueRepository(conn).get(issue_id)
    if issue is None:
        raise HTTPException(status_code=404, detail=f"Issue {issue_id} not found")
    return issue


@router.get("/issues/{issue_id}/notifications", response_model=list[NotificationOut])
def get_notifications(issue_id: str, conn: sqlite3.Connection = Depends(get_connection)) -> list[dict]:
    if IssueRepository(conn).get(issue_id) is None:
        raise HTTPException(status_code=404, detail=f"Issue {issue_id} not found")
    return NotificationRepository(conn).list_for_issue(issue_id)

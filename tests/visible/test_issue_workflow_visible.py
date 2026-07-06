from __future__ import annotations


def test_create_assign_and_read_issue(client):
    created = client.post(
        "/events",
        json={
            "event_id": "evt-create-1",
            "issue_id": "ISS-100",
            "event_type": "issue.created",
            "occurred_at": "2026-01-01T10:00:00Z",
            "payload": {
                "title": "API latency regression",
                "description": "p99 latency doubled after release",
                "severity": "P1",
                "source": "pager",
            },
        },
    )
    assert created.status_code == 200
    assert created.json()["issue"]["status"] == "NEW"

    assigned = client.post(
        "/events",
        json={
            "event_id": "evt-assign-1",
            "issue_id": "ISS-100",
            "event_type": "issue.assigned",
            "occurred_at": "2026-01-01T10:05:00Z",
            "payload": {"owner": "backend-oncall"},
        },
    )
    assert assigned.status_code == 200
    assert assigned.json()["issue"]["status"] == "IN_PROGRESS"
    assert assigned.json()["issue"]["owner"] == "backend-oncall"

    fetched = client.get("/issues/ISS-100")
    assert fetched.status_code == 200
    assert fetched.json()["severity"] == "P1"

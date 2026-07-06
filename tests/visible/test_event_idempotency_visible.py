from __future__ import annotations


def test_duplicate_event_is_not_applied_twice(client):
    payload = {
        "event_id": "evt-create-duplicate",
        "issue_id": "ISS-200",
        "event_type": "issue.created",
        "occurred_at": "2026-01-01T11:00:00Z",
        "payload": {"title": "Duplicate webhook", "severity": "P2"},
    }

    first = client.post("/events", json=payload)
    second = client.post("/events", json=payload)

    assert first.status_code == 200
    assert second.status_code == 200
    assert first.json()["accepted"] is True
    assert second.json()["accepted"] is False
    assert second.json()["duplicate"] is True

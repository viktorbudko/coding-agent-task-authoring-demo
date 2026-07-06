from __future__ import annotations


def test_on_time_resolution_has_perfect_sla_score_and_no_notification(client):
    client.post(
        "/events",
        json={
            "event_id": "evt-create-sla-good",
            "issue_id": "ISS-300",
            "event_type": "issue.created",
            "occurred_at": "2026-01-01T12:00:00Z",
            "payload": {"title": "P1 regression", "severity": "P1"},
        },
    )
    resolved = client.post(
        "/events",
        json={
            "event_id": "evt-resolve-sla-good",
            "issue_id": "ISS-300",
            "event_type": "issue.resolved",
            "occurred_at": "2026-01-01T13:00:00Z",
            "payload": {},
        },
    )

    body = resolved.json()
    assert resolved.status_code == 200
    assert body["issue"]["status"] == "RESOLVED"
    assert body["issue"]["sla_score"] == 100
    assert body["notifications_created"] == 0

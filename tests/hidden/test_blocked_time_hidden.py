from __future__ import annotations


def test_blocked_minutes_are_excluded_from_sla_score(client):
    client.post(
        "/events",
        json={
            "event_id": "evt-create-blocked",
            "issue_id": "ISS-901",
            "event_type": "issue.created",
            "occurred_at": "2026-01-01T00:00:00Z",
            "payload": {"title": "Vendor outage", "severity": "P1"},
        },
    )
    client.post(
        "/events",
        json={
            "event_id": "evt-blocked",
            "issue_id": "ISS-901",
            "event_type": "issue.blocked",
            "occurred_at": "2026-01-01T01:00:00Z",
            "payload": {"blocked_minutes": 90},
        },
    )
    resolved = client.post(
        "/events",
        json={
            "event_id": "evt-resolve-blocked",
            "issue_id": "ISS-901",
            "event_type": "issue.resolved",
            "occurred_at": "2026-01-01T03:00:00Z",
            "payload": {},
        },
    )

    # P1 SLA is 120 minutes. Wall time is 180 minutes, but 90 blocked minutes are excluded.
    assert resolved.status_code == 200
    assert resolved.json()["issue"]["sla_score"] == 100
    assert resolved.json()["notifications_created"] == 0

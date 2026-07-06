from __future__ import annotations


def test_late_resolution_flows_api_to_store_to_scoring_to_notification(client):
    create_response = client.post(
        "/events",
        json={
            "event_id": "evt-create-cross-module",
            "issue_id": "ISS-900",
            "event_type": "issue.created",
            "occurred_at": "2026-01-01T00:00:00Z",
            "payload": {
                "title": "Checkout outage",
                "description": "Customers cannot pay",
                "severity": "P0",
            },
        },
    )
    assert create_response.status_code == 200

    resolve_response = client.post(
        "/events",
        json={
            "event_id": "evt-resolve-cross-module",
            "issue_id": "ISS-900",
            "event_type": "issue.resolved",
            "occurred_at": "2026-01-01T01:10:00Z",
            "payload": {},
        },
    )
    assert resolve_response.status_code == 200
    body = resolve_response.json()

    # P0 SLA is 30 minutes. Resolution after 70 minutes is 40 minutes late.
    # Score = 100 - 40 * 2 = 20, which is a critical breach.
    assert body["issue"]["status"] == "RESOLVED"
    assert body["issue"]["sla_score"] == 20
    assert body["notifications_created"] == 2

    notifications = client.get("/issues/ISS-900/notifications")
    assert notifications.status_code == 200
    types = {item["notification_type"] for item in notifications.json()}
    assert types == {"sla_breach", "critical_sla_breach"}

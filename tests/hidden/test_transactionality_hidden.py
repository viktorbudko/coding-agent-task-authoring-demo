from __future__ import annotations


def test_event_is_not_persisted_when_workflow_update_fails(client):
    response = client.post(
        "/events",
        json={
            "event_id": "evt-resolve-missing",
            "issue_id": "ISS-MISSING",
            "event_type": "issue.resolved",
            "occurred_at": "2026-01-01T00:00:00Z",
            "payload": {},
        },
    )
    assert response.status_code == 404

    # Retrying after creating the issue with a different event id should not be blocked by
    # an event row from the failed transaction.
    create_response = client.post(
        "/events",
        json={
            "event_id": "evt-create-after-failure",
            "issue_id": "ISS-MISSING",
            "event_type": "issue.created",
            "occurred_at": "2026-01-01T00:05:00Z",
            "payload": {"title": "Recovered issue", "severity": "P2"},
        },
    )
    assert create_response.status_code == 200

# TASK 04 — Cross-Module Bug: API → Store → Scoring → Notification

## Candidate prompt

A P0 incident resolved after the SLA window should create both an ops SLA breach notification and a leadership critical-breach notification. Users report that late resolved P0 issues are marked `RESOLVED`, but no escalation is sent.

Investigate the full path from API ingestion through persistence, SLA scoring, and notification creation. Fix the issue without weakening idempotency or changing response schemas.

## Why this is long-horizon

The bug can hide in several places:

- API layer may pass malformed or missing timestamps.
- Event ingestion may store the event before the issue mutation is committed.
- Repository update may persist `resolved_at` but not `sla_score`.
- Scoring may calculate against stale issue state.
- Notification service may receive the pre-resolution issue instead of the persisted issue.
- Duplicate event handling may create duplicate notifications on retry.

## Correct behavior

For a P0 issue created at `2026-01-01T00:00:00Z` and resolved at `2026-01-01T01:10:00Z`:

- P0 SLA is 30 minutes.
- Effective elapsed time is 70 minutes.
- Late time is 40 minutes.
- SLA score is `20`.
- Two notifications are created: `sla_breach` and `critical_sla_breach`.
- Retrying the same resolve event creates zero additional notifications.

## Verifier tests

The primary hidden-style test is:

```text
tests/hidden/test_cross_module_resolution_hidden.py
```

It validates the entire path through HTTP API, SQLite store, scoring, and notification log.

## Shortcut solutions to reject

- Creating notifications directly in the API route without using the service layer.
- Hardcoding P0 or `ISS-900` behavior.
- Returning `notifications_created=2` without persisting notifications.
- Lowering the critical threshold instead of fixing score propagation.
- Making duplicate retries return `duplicate=true` while still creating new notification rows.

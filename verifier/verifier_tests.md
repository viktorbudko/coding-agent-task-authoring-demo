# Verifier Test Strategy

## Visible tests

Visible tests are intentionally helpful. They tell the coding agent the normal product contract:

- create and assign an issue;
- duplicate event ingestion is idempotent;
- on-time resolution has score `100` and no notification.

## Hidden-style tests

Hidden-style tests validate the behavior that shortcut solutions often miss:

- late P0 resolution must flow through API → store → scoring → notification;
- blocked time must be excluded from SLA scoring;
- failed workflow operations must roll back event insertion;
- duplicate retries must not double-apply side effects.

## Why separate test folders exist

In this public demo, hidden tests are included for transparency. In a real AI-agent benchmark, `tests/hidden/` would not be shown to the agent. The grader would run both visible and hidden tests inside the container.

## Determinism rules

- Tests use fixed timestamps.
- Tests use SQLite with migrations reset per test.
- Tests validate persisted state, not just response bodies.
- Tests avoid sleeps, wall-clock dependencies, and network calls.

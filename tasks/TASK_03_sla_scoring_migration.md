# TASK 03 — Migration-Like SLA Scoring Change

## Candidate prompt

The product team wants SLA scoring to exclude time spent in `BLOCKED` status. Add a migration-like schema change and update the scoring logic so blocked minutes reduce effective elapsed time.

## Expected investigation path

A strong solution should inspect:

- `migrations/001_initial_schema.sql` and `migrations/002_add_notification_log.sql`.
- `app/repositories/issues.py` for blocked-time persistence.
- `app/services/scoring.py` for SLA calculation.
- `tests/hidden/test_blocked_time_hidden.py` for expected behavior.

## Correct behavior

- `issue.blocked` events add non-negative `blocked_minutes` to the issue.
- SLA score uses `resolved_at - created_at - blocked_minutes`.
- Blocked time cannot make elapsed time negative.
- Existing issue creation and resolution behavior remains compatible.

## Shortcut solutions to reject

- Returning score `100` for all blocked issues.
- Ignoring severity-specific SLA limits.
- Computing from wall-clock `now` instead of event timestamps.
- Removing notification creation to make tests pass.

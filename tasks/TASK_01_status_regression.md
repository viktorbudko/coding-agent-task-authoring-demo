# TASK 01 — Status Regression Across Event Workflow

## Candidate prompt

A customer reports that issues marked `RESOLVED` sometimes move back to `IN_PROGRESS` when a delayed assignment webhook arrives after resolution. Investigate the event workflow and fix the regression without changing the public API contract.

## Expected investigation path

A strong solution should inspect:

- `app/api/routes.py` for the `/events` entry point.
- `app/services/workflow.py` for event orchestration.
- `app/repositories/issues.py` for state transitions.
- Existing visible tests under `tests/visible/`.

## Correct behavior

- A resolved issue must stay resolved after delayed assignment or blocked events.
- Duplicate event handling must remain idempotent.
- The fix must not reject valid assignment events for unresolved issues.

## Verifier expectations

Visible tests should cover normal create/assign/read behavior. Hidden tests should create an issue, resolve it, then submit a delayed `issue.assigned` event and verify the final status remains `RESOLVED`.

## Shortcut solutions to reject

- Rejecting all assignment events globally.
- Hardcoding specific issue ids from tests.
- Editing tests instead of fixing transition logic.
- Removing the `owner` update for all assignments.

# Task Authoring Notes

## Goal of this demo

This repository demonstrates how I would author coding-agent evaluation tasks for long-horizon engineering work. The goal is not to show a production system. The goal is to show task design discipline: realistic bug surfaces, multi-file investigation, deterministic verification, and anti-shortcut grading.

## Why the app is structured in layers

The app is deliberately split across:

- API route layer;
- request/response schemas;
- service orchestration;
- repositories;
- scoring logic;
- notification logic;
- migrations;
- tests.

This gives a coding agent enough surface area to investigate. A trivial single-file bug is too easy for an advanced coding agent; a layered workflow forces the model to reason about how behavior moves across modules.

## Why SQLite was added

SQLite gives the demo a real persistence boundary without requiring an external database service. It enables migration-like tasks, transaction tests, idempotency checks, and persisted notification verification. This is stronger than an in-memory dictionary because hidden tests can catch fake response-only fixes.

## Why migrations are explicit SQL files

The role requires realistic engineering tasks such as migrations. The `migrations/` folder makes schema changes visible and reviewable. It also lets a task ask for a migration-like change without turning the demo into a heavy production stack.

## Why visible and hidden tests are separate

Visible tests define the public contract. Hidden-style tests catch shortcuts. For example, a coding agent might return `notifications_created=2` in the response without actually inserting notification rows. Hidden tests check persisted notifications through the public API.

## How the cross-module task is designed

`TASK_04` is the strongest task in the demo. It forces the candidate to follow the path:

```text
POST /events
  -> WorkflowService.ingest_event
  -> EventRepository / IssueRepository
  -> calculate_sla_score
  -> create_resolution_notifications
  -> NotificationRepository
  -> GET /issues/{id}/notifications
```

A weak agent can patch one layer and pass a narrow test. A stronger verifier checks the full path, including persistence and duplicate retry behavior.

## Reward-hacking patterns considered

The verifier explicitly rejects:

- hardcoded issue ids;
- hardcoded timestamps;
- fake response fields without database writes;
- deleting validation to avoid errors;
- disabling notifications globally;
- editing tests instead of fixing behavior;
- making all SLA scores `100` or all P0 scores critical.

## What a careful reviewer should look for

A good solution should preserve the boundaries between layers. API routes should not contain business logic. Scoring should stay deterministic. Repository methods should own persistence. Notifications should be based on persisted post-update issue state, not stale pre-update state.

## How I would extend this for a real private codebase

In a larger private codebase, I would use the same pattern but increase realism:

- seed a known regression from a real module boundary;
- provide visible tests that describe the expected user-facing behavior;
- keep hidden tests focused on side effects and regressions;
- run the verifier in Docker with a clean database;
- document the intended failure mode and likely shortcut attempts;
- grade both correctness and investigation quality.

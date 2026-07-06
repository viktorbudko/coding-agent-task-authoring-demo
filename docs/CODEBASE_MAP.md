# Codebase Map

## Entry point

`app/main.py` creates the FastAPI application and includes `app/api/routes.py`.

## API layer

`app/api/routes.py` exposes:

- `GET /health`
- `POST /events`
- `GET /issues/{issue_id}`
- `GET /issues/{issue_id}/notifications`

The API layer should parse inputs and map exceptions to HTTP responses. It should not contain scoring or notification business logic.

## Service layer

`app/services/workflow.py` owns event orchestration. This is where state transitions are coordinated.

`app/services/scoring.py` owns deterministic SLA scoring.

`app/services/notifications.py` owns notification creation decisions.

## Repository layer

`app/repositories/issues.py`, `events.py`, and `notifications.py` own SQLite persistence.

## Migrations

`migrations/` contains explicit SQL files applied by `app/database.py`.

## Test layers

`tests/visible/` captures the public contract. `tests/hidden/` captures verifier-only behavior and shortcut resistance.

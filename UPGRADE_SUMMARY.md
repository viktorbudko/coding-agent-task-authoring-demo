# v2 Upgrade Summary

This version strengthens the demo against the Advanced Coding Expert role requirements.

## Added

- SQLite persistence via explicit SQL migrations.
- Layered codebase structure: API routes, schemas, services, repositories, utilities, config.
- Migration-like task for blocked-time-aware SLA scoring.
- Makefile with visible, hidden, and full test commands.
- GitHub Actions CI workflow.
- Separate visible and hidden-style verifier tests.
- Cross-module task: API → store → scoring → notification.
- `TASK_AUTHORING_NOTES.md` explaining verifier design.
- `CODEBASE_MAP.md` for navigation.

## Verification

Local verifier command:

```bash
pytest -q tests
```

Expected result:

```text
6 passed
```

Docker command for a local machine with Docker installed:

```bash
docker compose build
docker compose run --rm app make test
```

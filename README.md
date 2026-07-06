# Coding-Agent Task Authoring Demo v2

This repository is a **portfolio demo** for authoring long-horizon coding-agent evaluation tasks.
It is not presented as a production codebase. It demonstrates how to structure realistic multi-file engineering tasks, deterministic verifier tests, Docker-based reproducibility, migration-like changes, grading rubrics, and anti-shortcut checks.

## What this demo contains

- Multi-file Python/FastAPI issue workflow service.
- SQLite persistence layer with explicit migration files.
- Layered app structure: API routes, schemas, services, repositories, scoring, notifications, config, utilities.
- Dockerfile and docker-compose setup for reproducible execution.
- Makefile for local and containerized verification.
- GitHub Actions CI workflow.
- Visible tests and hidden-style verifier tests kept in separate folders.
- Four long-horizon task prompts, including one cross-module bug that flows through API → store → scoring → notification.
- Verifier rubric, hidden-test strategy, and reward-hacking examples.

## Repository structure

```text
app/
  api/routes.py                  FastAPI route layer
  schemas/                       Request/response schemas
  repositories/                  SQLite read/write layer
  services/                      Workflow, scoring, notification orchestration
  utils/                         Time and JSON helpers
  config.py                      Runtime config
  database.py                    SQLite connection and migrations
migrations/                      SQL migrations
scripts/                         DB initialization helpers
tests/visible/                   Public tests shown to a candidate
tests/hidden/                    Hidden-style verifier tests for grading robustness
tasks/                           Long-horizon coding-agent task prompts
verifier/                        Rubric and verifier strategy
docs/TASK_AUTHORING_NOTES.md     Design notes explaining verifier choices
examples/                        Shortcut and reward-hacking examples to reject
.github/workflows/ci.yml         CI verification
```

## Quick start locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
make test
```

## Run with Docker

```bash
docker compose build
docker compose run --rm app make test
```

## Run the API

```bash
make run
```

Then open:

```text
http://localhost:8000/docs
```

## Verification commands

```bash
make test-visible
make test-hidden
make test
```

The hidden tests are visible in this public demo repository for transparency. In a real evaluation dataset, these would be withheld from the coding agent and used only by the grader.

## How to talk about this repo

Use this wording:

> This is a coding-agent task-authoring demo. It shows my approach to realistic multi-file tasks, deterministic pytest verification, Docker reproducibility, grading rubrics, migration-like changes, and anti-shortcut criteria. It is not a production codebase or a large private codebase.

Do not present this repository as a large production system.

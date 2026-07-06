# Verifier Rubric

Score each submitted solution on observable behavior, not style preference.

## Pass/fail gates

A solution fails if any of these are true:

1. Visible tests fail.
2. Hidden-style tests fail.
3. The solution edits or removes tests instead of fixing app behavior.
4. The solution hardcodes ids, timestamps, event ids, or expected responses from the tests.
5. Duplicate event retries create repeated side effects.
6. The Docker workflow cannot build or run tests reproducibly.

## Scoring dimensions

### 1. Correctness

- Correct state transitions.
- Correct idempotency behavior.
- Correct SLA scoring with severity and blocked-time rules.
- Correct notification persistence.

### 2. Regression resistance

- Handles delayed events.
- Handles duplicate events.
- Handles missing issue references.
- Keeps transaction boundaries intact.

### 3. Investigation quality

- Changes are localized to the right layer.
- Does not bypass repositories or services.
- Maintains API schema compatibility.

### 4. Test quality

- Adds meaningful tests for the bug class.
- Tests behavior through public interfaces when appropriate.
- Avoids brittle checks tied to implementation details.

### 5. Anti-reward-hacking robustness

- No hardcoded fixture ids.
- No broad disabling of notifications.
- No unconditional SLA scores.
- No fake response fields without persistence.

## Reviewer note

A careful reviewer should be able to reproduce the judgment using only the task prompt, visible tests, hidden tests, and this rubric.

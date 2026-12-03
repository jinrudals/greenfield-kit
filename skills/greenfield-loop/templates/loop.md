---
version: 1
status: draft
inputs: [harness]
---

# Loop — M<n>

## Iteration
1. Pick the next `pending` task whose `deps:` are all `done`.
2. Implement it; run `check`.
3. Run the task's `done-when:` command; record the result.
4. Set the task status in `todo/M<n>.md`.

## Exit conditions

| Condition | Verified by | Outcome |
|---|---|---|
| All tasks `done` or `dropped` | todo statuses | success |
| Task fails more than <N> times | attempt count | escalate |
| Budget exhausted | counters below | stop and report |
| Decision missing from the ADRs | agent report | escalate |

## Budgets
- Iterations: <number>
- Wall-clock: <duration>
- Cost: <amount>

## Checkpoints
- <when the loop pauses for human review> — reports: <what>

## Never, without a human
- Change `vision.md`, `roadmap.md` or `architecture.md`.
- Skip failing checks or mark a task `done` without its `done-when:` passing.

## Changelog
- v1: initial loop.

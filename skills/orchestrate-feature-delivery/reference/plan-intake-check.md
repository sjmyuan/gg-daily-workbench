# Plan Intake Check

Backs the **planned** transition — the orchestrator's gate between a planner's return and an executor dispatch.

## What it is, and is not

- **Is**: a mechanical contract read of one plan file (≤120 lines), six rows, one verdict.
- **Is not**: a design review. The approach belongs to the planner (**plan-rubric**); the outcome belongs to **verify-cell**. Never re-derive the spec, never rewrite the plan.

## The six checks

| # | Check | A fail means |
|---|---|---|
| 1 | The file exists at the recorded path | There is no plan |
| 2 | Header complete: `Type` (or `Mode` on a rework), `Branch`, `Test strategy`, `Gate` (three commands), `Baseline`, `Autonomy` | The executor guesses commands or cadence |
| 3 | `## Scope Boundary` carries `May change` + `Must not change`, behavior-based; `Protected zones` stated | The boundary is unenforceable |
| 4 | `## Risk` names an assumption with the step that tests it, plus `Expected to break first` | Risk is unfalsifiable |
| 5 | Step 1 = environment with a `Baseline` receipt or its proof; last step = Exit gate; every step carries its six fields | The gate cannot go green |
| 6 | The plan answers the brief's done-means and cites the governing ADR without contradicting it | Right work, wrong outcome |

## Verdicts

**goal-priority applies**: a failing row blocks only when the executor cannot run, or the goal cannot be verified, without it — no plan, no gate commands or exit step to prove it, no boundary at all, done-means unanswered, or a stale ADR. Any other fail is a **recorded defect**, never a queue jump.

| Verdict | Action |
|---|---|
| **Pass** | Record **planned**; dispatch the executor |
| **Pass — defects** | Only non-blocking rows failed: record `plan-intake: pass — defects: rows <n>` in `## Notes`, dispatch the executor, and hand the failed rows to the **planner** for its next touch of the plan; execution hitting one → **agent-recovery** rung 3 |
| **Fail** | A goal-blocking row failed: return the failed rows to the **planner** as an amendment of the same file; never dispatch |
| **Fail twice on one plan** | Recovery rung 3: re-brief with both row sets and the corrected intake field, recorded in `## Notes`; a third fail → **blocked** with the trail |

- A missing file is **failed**, never **planned**.
- A gate narrowed, invented, or unratified is a row-2 fail — never a waiver.
- A row-6 contradiction blocks: nothing runs on a stale decision.
- Record `plan-intake: pass` in the cell's `## Notes` only when a row was arguable.
- A pass is not an endorsement: the plan's quality is graded by the planner's rubric, and the diff by the gate.

Worked example: **examples/plan-intake-check.md** — a returning plan with non-blocking defects on rows 2 and 5: recorded, executor dispatched, defects amended at the planner's next touch.

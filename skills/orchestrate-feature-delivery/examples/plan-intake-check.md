# Example: A Plan That Fails Its Intake Check

**Scenario**: `order-service/F4` (order-wallet-integration, wave 2) becomes develop-ready once F2 and F3 are **planned**.
Planner D returns `deliveries/wallet-migration/order-service/order-wallet-integration/plan.md`; **plan-intake-check** decides only whether the executor must wait — a goal-blocking fail.

**Applies**: **plan-intake-check** → **update-delivery-index**

## 1. Read the six rows — mechanically, never a design review

| # | Check | Verdict | Evidence |
|---|---|---|---|
| 1 | File exists at the recorded path | pass | `.../order-wallet-integration/plan.md` |
| 2 | Header complete: `Type`, `Branch`, `Test strategy`, `Gate` (three commands), `Baseline`, `Autonomy` | **fail** | `Gate` names build and test only — `lint-type` is missing |
| 3 | `## Scope Boundary` carries `May change` + `Must not change`; `Protected zones` stated | pass | `Protected zones: none added` |
| 4 | `## Risk` names an assumption with the step that tests it, plus `Expected to break first` | pass | "F3's route table may drop the wallet header → step 4" |
| 5 | Step 1 = environment with a `Baseline` receipt or proof; last step = Exit gate; six fields per step | **fail** | step 3 has no `Source`; the last step is titled `Step 6: Final review` |
| 6 | Answers the brief's done-means and cites the governing ADR without contradicting it | pass | cites `adr-wallet-01`; no contract change proposed |

The approach — unit shape, order, how the client is stubbed — is the planner's. This read only asks whether the contract is complete.

## 2. Verdict: pass — defects. The executor proceeds

Rows 2 and 5 fail, but neither is goal-blocking: build and test commands are present, the last step still runs the gate commands (its title aside), the boundary is stated, and the done-means are answered — the goal is provable without fixing either row (**goal-priority**).

- Record `plan-intake: pass — defects: rows 2, 5` in the index `## Notes`.
- Dispatch the executor per **orchestrate-delivery**; the cell turns **planned** now — the goal never waits on a cosmetic defect.
- Hand rows 2 and 5 to planner D for its next touch of the plan — a rework or amendment; no executor wait, no new plan folder, no rework file (nothing has run).

## 3. The amendment — at the planner's next touch (same path, nothing else touched)

```markdown
**Gate**: build=`./gradlew build` · test=`./gradlew test` · lint-type=`./gradlew spotlessCheck detekt`   (excerpt — evidence cited per command)
```

```markdown
### Step 3: Map wallet errors to order states ⏳   (excerpt)
**Source**: edit · n/a · behavior-equal
```

```markdown
### Step 6: Exit gate ⏳   (excerpt — was "Final review")
```

`plan.md` keeps its step numbers; the Exit gate takes the last position and the six fields.

## 4. Index — planned, executor dispatched

Record **planned** with the agent, branch, and plan location; the executor dispatches on the pass — the `## Notes` defect line is the planner's queue, not the executor's blocker.

| Cell | Branch | PR | Commit | Status | Agent | Plan location |
|---|---|---|---|---|---|---|
| order-service/F4 | 1234-f4 | — | — | planned | planner-D | deliveries/wallet-migration/order-service/order-wallet-integration/ |

## 5. The goal-blocking verdicts this gate returns

| Situation | Action |
|---|---|
| No file at the recorded path | **failed**, never **planned** — re-dispatch the planner |
| Gate narrowed, invented, or unratified | Goal-blocking row-2 fail — never a waiver |
| No boundary at all | Goal-blocking row-3 fail — back to the planner, never dispatch |
| Row 6 contradicts the ADR | Blocks: nothing runs on a stale decision |
| Two goal-blocking fails on the same plan | Recovery rung 3: re-brief with both row sets and the corrected intake field — never a third round on the same brief; a third fail stops **blocked** |
| Execution hits a recorded defect | **agent-recovery** rung 3: re-brief with the amended plan |

## 6. What the gate is not

- Not a quality grade: the plan's approach is graded by the planner's rubric, the diff by **verify-cell**.
- Not a rewrite: the orchestrator returns rows, never edits `plan.md` — planner-owned.
- Not a re-plan: a failed row is amended in place, so the cell's identity, branch, and plan location never change.
- Not a nit hunt: a defect the goal can survive is recorded and the executor proceeds (**goal-priority**).

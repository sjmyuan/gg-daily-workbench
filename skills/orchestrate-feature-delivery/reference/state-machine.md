# Delivery State Machine

Canonical statuses and transitions for every cell in `orchestrate-feature-delivery`.
The delivery index is the single source of truth; **update-delivery-index** and **reference/orchestration-guide.md** apply these transitions.

## Cell statuses

| Status | Meaning |
|---|---|
| **unplanned** | No plan files yet |
| **planned** | `plan.md` + `context.md` exist and pass **plan-intake-check** |
| **in-progress** | Execution running or complete, awaiting PR / merge |
| **done** | PR merged (recorded head commit included), or user-confirmed |
| **failed** | Agent error (reason recorded) |
| **blocked** | Cannot proceed — a gap the record cannot settle, or a blocker with no next step; never a dependency or merge wait, never a cause the recovery ladder can clear |
| **superseded** | Replaced by another cell's outcome, or a delivered cell the user declines to merge |

## Transitions

`unplanned → planned → in-progress → done`, plus recoverable `failed` / `blocked`.

- **in-progress** covers execution running or complete, and stays until the PR merges or the user confirms.
- A recovered **failed** cell returns to **in-progress** on the recovery dispatch; a stop — a gap the record cannot settle — is what makes it **blocked**.
- A cell waiting on a dependency's plan or merge keeps its own status — **blocked** is never a wait state.
- **done** requires the merged PR to include the recorded head commit, or the user's explicit confirmation. There is no separate review stage.
- A cell that takes a pre-merge rework stays **in-progress** and re-enters execution on the rework file.
- A cell the user declines to merge becomes **superseded**, with the reason in `## Notes`.
- A replaced cell is **superseded**.
- A plan-time split replaces a **planned** cell with its slices; each slice starts **unplanned** and turns **planned** only when its own plan passes **plan-intake-check** (see **reference/pr-size-slicing.md**).

## Readiness predicates

| Predicate | Condition |
|---|---|
| **develop-ready** | All dependency cells are **planned** (contracts agreed) |
| **execute-ready** | Cell is **planned** AND its plan passed **plan-intake-check** |
| **merge-ready** | Cell is **in-progress** AND the active plan or rework file shows every step ✅ or ⏭ with the `## Execution` handoff recorded AND all dependency cells are **done** |

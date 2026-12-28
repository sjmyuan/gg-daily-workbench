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
| **blocked** | Cannot proceed — a gap the record cannot settle, or a blocker the one **blocker-resolver** dispatch could not clear; never a dependency or merge wait, never a cause the recovery ladder can clear |
| **superseded** | Replaced by another cell's outcome, or a delivered cell the user declines to merge |

## Transitions

`unplanned → planned → in-progress → done`, plus recoverable `failed` / `blocked`.

- **in-progress** covers execution running or complete, and stays until the PR merges or the user confirms.
- A recovered **failed** cell returns to **in-progress** on the recovery dispatch; a stop — a gap the record cannot settle — is what makes it **blocked**.
- A `RESOLVED` blocker verdict returns the cell to **in-progress** on the executor re-dispatch; an `UNRESOLVABLE` verdict routes by its cause first, and makes it **blocked** only when no rung owns the cause; a repeated cause ends at **blocked** for the user.
- A user decision recorded in `## Notes` unblocks a **blocked** cell and routes by the gap: plan → **planner**, decision → **handle-adr-change** / **triage-issue**, execution → **executor**; it returns to **planned** or **in-progress** on that dispatch, and without the recorded decision stays **blocked**.
- A cell waiting on a dependency's plan or merge keeps its own status — **blocked** is never a wait state.
- **done** requires the merged PR to include the recorded head commit, or the user's explicit confirmation. There is no separate review stage.
- A cell that takes a pre-merge rework stays **in-progress** and re-enters execution on the rework file.
- A cell the user declines to merge becomes **superseded**, with the reason in `## Notes`.
- A replaced cell is **superseded**.

## Blocker recovery

- **Before dispatch** — record the cell branch's head; the resolver commits atop it inside the plan's `## Scope Boundary` and the brief boundary, never pushes.
- **Verify `RESOLVED`** — returned commit above the recorded head, changed files inside both boundaries, acceptance check passes (re-run when read-only, else one independent check per `question-everything`); a failed verification ends recovery, no second **blocker-resolver**.
- **Re-dispatch the executor** — brief carries root cause, files changed, commit, old→new head; update the index `Commit`; cell stays **in-progress**.
- **Classify `UNRESOLVABLE`** — decision gap → **handle-adr-change** / **triage-issue**; plan defect → **planner** amendment; access, credentials, cost, environment, or out-of-epic scope → **blocked** with the trail, options with cost, one recommendation, and the cells or waves it freezes.

## Readiness predicates

| Predicate | Condition |
|---|---|
| **develop-ready** | All dependency cells are **planned** (contracts agreed) |
| **execute-ready** | Cell is **planned** AND its plan passed **plan-intake-check** |
| **merge-ready** | Cell is **in-progress** AND the active plan or rework file shows every step ✅ or ⏭ with the `## Execution` handoff recorded AND all dependency cells are **done** |

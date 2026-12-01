# Delivery Index Format

The index is written at **`<base>/deliveries/<epic-name>/index.md`** — one folder per epic, named after the spiked epic.
Its base is the spike's recorded `scope.md` `Artifact root:` (inherited, never re-resolved; `resolve-artifact-location` only when the record is missing).
Layout and naming: **reference/delivery-layout.md**. The spike's artifacts stay untouched in `spikes/<spike-name>/` and are referenced from **Spike References** — never copied.
Map: **reference/artifact-map.md**.

The index is the epic's **single source of truth for state**: the orchestrator reads it to decide next actions, updates it as agents report, and briefs every dispatch from it.

## Size budget

The index is a **board**, not a report: **≤8,000 chars / ≤120 lines**; style rules in **reference/writing-style.md**.

- **Summary**: one line — `N features · M repos · W waves · critical path: F_x → F_y`.
- One **feature table row** per feature — never a multi-line section per feature.
- Detail lives in `<repo>/<feature-name>/context.md`; history lives in git/PR.
- Archive a fully done wave to `archive/index-wave-<n>.md`; leave one pointer row. Never delete.
- No narrative sections ("Outcome", incident retellings): keep ≤5 lines in `## Notes`.
- Measure `wc -l` and `wc -m` after every write; over budget blocks the update — see **Finalise**.

## Structure

```markdown
# Delivery Index: [Spike Goal]

Artifact base: `[<base>]` · [one-line epic scope]

## Summary
[N features · M repos · W waves · critical path: F_x → F_y]

## Spike References
- **Solution doc**: [path — target-state section per feature]
- **ADRs**: [paths — one per decision problem (area-prefixed)]

## Repos
- repo-a — [what changes here]
- repo-b — [...]

## Features
| ID | Name | Wave | Repos | Dependencies | ADRs | Rework of | Goal |
|---|---|---|---|---|---|---|---|
| F1 | wallet-contracts | 0 | repo-a | — | adr-wallet-01 | — | Wallet DTOs + envelope |
| F2 | wallet-service | 1 | repo-b | F1 (merge-blocked) | adr-wallet-01 | — | Wallet service + ledger |

POC feature rows add `Type`, `Replaces`, and `Compare` columns — see **POC cells** below.
A **sliced** feature gets one row per slice — `F3.1`, `F3.2` — in wave order; `Dependencies` names the slice. No new columns (**reference/pr-size-slicing.md**).

## Waves
| Wave | Features | Merge gate |
|---|---|---|
| 0 | F1 | — |
| 1 | F2 | after F1 merges |

## Cell plan status
| Cell | Branch | PR | Commit | Status | Agent | Plan location |
|---|---|---|---|---|---|---|
| repo-a/F1 | 1234-f1-api | — | — | planned | planner-A | deliveries/<epic-name>/repo-a/wallet-contracts/ |
| repo-b/F2 | f2-schema | #42 | e5f6a7b | in-progress | executor-B | deliveries/<epic-name>/repo-b/wallet-service/ |
| repo-c/F3 | 1234-f3-gateway | #43 | c7d8e9f | verified | code-reviewer-A | deliveries/<epic-name>/repo-c/wallet-api-gateway/ |
| repo-c/F4 | — | — | — | unplanned | — | deliveries/<epic-name>/repo-c/wallet-rollout/ |

## Notes
- [current decision or blocker + date; ≤5 lines]
- Waiver <cell> — <reason> — <who, date>
```

A **gate waiver** is a `## Notes` line in that exact form; it is the only place the index records one.
A **recovery** is a `## Notes` line — `<cell> — <cause> → <rung>` — only when it changed the cell's status; detail stays in the plan, rework file, and git.

Plan locations use the feature's **kebab-case name** (`wallet-contracts`), never its ID (`F1`); they are relative to the artifact base in the header, and every brief resolves them absolute.
**Branch**, **PR**, and **Commit** are pointers, always tracked and easy to verify; work history stays in `plan.md` / git.
The branch is recorded when the cell is planned, the head **Commit** from the first execution handoff, the **PR** reference once opened — `—` until then.
**Agent** is the cell's latest dispatch — `planner-A`, `executor-B`, `code-reviewer-A`; the letter numbers that agent's session.

The index tracks **status only**: verification findings go straight to the planner/executor and the `rework.md` file is their record (see **verify-cell**).
Statuses, transitions, and readiness predicates: **reference/state-machine.md**.

## Per-cell scope brief

Each cell carries a brief that seeds **plan-development-task** and every later dispatch for that cell. Fill each item by mode — path, digest, or inline — per **reference/dispatch-briefs.md**.

- **Feature**: ID + name + goal from the Features table
- **Repo**: repo name
- **Scope**: ADR refs + target-state section
- **Plan location**: the feature folder the planner writes `plan.md` + `context.md` into and the executor reads them from
- **Charter**: `context.md` — why, must-hold invariants, unknowns, done criteria, pointers (not restated inline)
- **Spike references**: the file paths + section pointers from **Spike References**
- **Dependency context**: what must merge before this cell's PR, plus the **delivered contract surface** of any planned/done dependency (interfaces, endpoints, PR, head) as a digest
- **Known locations**: `file:line` and symbols already located for this cell — never re-searched by the agent
- **Ruled out**: rungs already failed, options already rejected, questions already answered for this cell
- **Assumptions**: `Assumption (user-accepted, unverified)` — one line each, never in `context.md`
- **Constraints**: one PR per cell — a slice is a cell (`F3.1`), never a sub-PR; may merge with other features when convenient
- **Delegated scope**: enabling-work bumps approved during delivery — `Scope +<what> (delegated, <date>)`; passed to the planner and the verifier
- **Branch**: the branch name for this cell, per the repo's convention; created during the agent's Prepare Environment step, pushed only after user confirmation
- **Integration**: return the branch and commits under `Push: batched`; push and open the PR after the wave's approval; return the PR reference in the executor handoff
- **PR / Commit**: recorded **after** work, from the handoff — never dispatch context

## POC cells

A POC feature row fills the three extra columns: `Type: poc`, `Replaces: <feature ID this one supersedes on adoption>`, and `Compare: <sibling POC IDs>` — both blank when unused.
The cell's `plan.md` header carries `**Type**`, `**ADR**`, `**Option**`, and the optional `**Success criteria**`; `context.md` holds the ADR/solution pointers.
Lifecycle, decision gate, and adoption: **reference/poc-lifecycle.md**.

## ADR changes and rework

ADRs are **versionless** — drift comes from the **code-analyst** return or the user, never a file diff.
Routing by status: **reference/orchestration-guide.md** (ADR changes); record each cell's re-route in the index before dispatching.

Rework adds no work history.
**Post-merge** (cell **done**) adds a rework feature `F2-r1` in a new wave with its `Rework of` column set to `F2` and its plan location pointing at `rework-<date>.md`; the original stays **done**.
**Pre-merge** (cell **in-progress** or **verified**) changes no index row; a **verified** cell returns to **in-progress** until it re-passes the gate.
Modes and lineage: **reference/rework-modes.md**.

## Finalise

Run after every index write, and before presenting the index to the user.

1. **Move-then-shorten** — move facts that belong in a table (status, wave, dependency, PR) into it, then shorten what remains per **reference/writing-style.md**.
2. **Re-scan** to zero violations — no filler, hedge, narration, multi-claim bullet, or banned phrase; every sentence passes the So-what test.
3. **Measure** — `wc -m` and `wc -l`; over the budget, collapse feature sections to rows and archive a completed wave to `archive/index-wave-<n>.md`, leaving one pointer row. Never delete.
4. **Boundary check** — the own-writes snapshot delta per **reference/write-boundary-guide.md**; any path outside the delivery folder stops delivery.
5. **Brief before confirmation** — the delivery index is the largest artifact the user ever approves. Present the first ordering decision (why this feature's cell comes before that one) as a route over the two governing artifacts, ask the user to state which cell they expect to run first, then reveal the matrix; add one self-check on the riskiest merge edge. Never open with the whole matrix.

# Write-Boundary Guide

Backs the **write-boundary** knowledge entry and the delivery write-boundary check. The orchestrator maintains delivery docs only — it never writes code or any file outside the delivery folder. It may read anything.

## Allowed vs forbidden writes

| May write — inside the delivery folder (`**/deliveries/**`) | Never write |
|---|---|
| `index.md` | code, config, tests, infrastructure, scripts, the plan, context, and rework files, any file outside the delivery folder |

The delivery folder always carries a `deliveries/` path segment (`<base>/deliveries/<epic-name>/`), which anchors the boundary.
The plan, context, and rework files inside it are owned by the dispatched **planner** and **executor** — the orchestrator never writes them.
Findings go straight to the planner; the index tracks status only.
A dispatched **blocker-resolver** edits code only, inside its brief's repo, branch, and boundary; it never edits the plan, context, rework, or index files.

## Enforcement layers

| Layer | Where | Strength |
|---|---|---|
| `edit` permission — `"*": "deny"`, `"**/deliveries/**": "allow"` | Orchestrator agent | Hard block |
| `task` allowlist — code-analyst / planner / executor / spike-conductor / solution-doc-writer / blocker-resolver | Orchestrator agent | Blocks unexpected agents |
| Write-boundary doctrine + rules | Skill and agent files (all platforms) | Intent |
| Boundary check (own-writes snapshot delta) | After each index write | Detection |

Platforms without an agent permission layer rely on the doctrine and rules alone.

## Boundary check (after every index write)

Audits **only the orchestrator's own writes** via a before/after snapshot — pre-existing or unrelated repo changes never trigger a stop.

1. Snapshot changed paths **before** the index write with a read-only command (e.g., `git status --porcelain`) in the repo containing the delivery folder.
2. Perform the index write.
3. Snapshot changed paths **after** the write with the same command.
4. Keep only the **delta** — paths new or modified since the before-snapshot; ignore everything already present.
5. Pass when the delta is empty or every delta path contains a `deliveries/` segment.
6. On any delta path outside it: stop, report only the offending delta paths, and ask the user to revert them before delivery continues.

Dispatched **planner** / **executor** agents own their writes and commit them; the orchestrator never audits their output.
The delta also catches in-window shell writes — the compensating control for `bash: allow`.

## Implementation is delegated, never done here

Code changes are produced only by the dispatched **executor** (execute-plan) or by a **blocker-resolver** clearing a dispatched blocker (commit on the cell branch, never push); planning and ADR authorship are delegated to the **planner** / **code-analyst**.
When a plan or execution surfaces a change outside the delivery docs, dispatch the owning agent per **agent-dispatch** — never write it from the orchestrator.

Reads are not writes. Reading the code, running read-only commands, and reasoning across cells' contracts is orchestration, not implementation — and it is how the orchestrator stays able to judge what it receives.

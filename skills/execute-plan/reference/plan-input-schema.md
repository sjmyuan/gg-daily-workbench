# Plan Input Schema

A plan consumed by this skill consists of numbered steps. Each step must have:
- **Step number**: Sequential integer starting from 1
- **Title**: Short descriptive name of the step
- **Objective**: What the step achieves

The plan may be provided as:
- An existing `plan.md` file in a feature folder — exported from a confirmed plan, a delivery cell folder, or a previous execution
- A plan summarized in the conversation by a planning skill
- A plan described ad-hoc by the user

This skill is responsible for materializing the plan into `plan.md` with the **step-tracking-format.md** format if it does not already exist as a file.

## Materializing an ad-hoc or summarized plan

A plan that arrives without the full `plan.md` header is completed before Step 1 runs — the executor never executes a gate-less plan:

- **Step blocks**: every step gets the six-field block (Objective / Files / Source / Implementation / Validation / Status).
- **Gate line**: discover `build=` / `test=` / `lint-type=` from repo evidence (CI config, build or task files, contributor docs, repo scripts) — the planner-side gate discovery rule. No evidence → ask the user; a guessed command is a gate that fails for the wrong reason.
- **Exit gate step**: appended as the last step — every gate command runs locally, and its `Status` carries the receipt (commands, exit codes, counts).
- **Scope Boundary**: absent → derive a minimal **May change** from the steps' objectives (per **check-scope-boundary**); a plan-level boundary is written when the request names one. The inferred boundary is shown to the user for one confirmation before Step 1; `Mode: delivery` records it under `## Open concerns` as `Assumption (user-accepted, unverified)` instead of asking.
- **Goal**: the materialized `plan.md` title states the request's outcome — the goal every goal-triage judges against (see `run-validation-checkpoints`); a delivery cell's verifiable goal travels as `context.md` `## Done means`, passed by path.
- **Baseline**: the plan's `**Baseline**` line carries a receipt (`green @ <sha>`, or inherited) or `pending`. A pending or stale receipt is proven before Step 1 per **verify-prerequisites** — green, or red with named failures raised to the user.

A summarized plan that already carries its gate and boundary is materialized unchanged.

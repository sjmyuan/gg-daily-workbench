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

A plan that arrives without the full `plan.md` header is completed before Step 1 runs:

- **Header metadata**: complete `# Plan: <feature> — <outcome>`, `**Type**`, `**Branch**`, `**Test strategy**`, and `**Autonomy**`. Derive `Test strategy` from the steps when absent — behavior change → `test-first`, behavior-preserving refactor → `characterization-first`, config/type/docs → `type/config-only`, restore/port → `none (mechanical)` — and state it with the boundary confirmation.
- **Step blocks**: every step gets the six-field block (Objective / Files / Source / Implementation / Validation / Status) — each `Validation` local and scoped; for a test-first step it records the failing run before the change and the passing run after.
- **Scope Boundary**: absent → derive a minimal **May change** from the steps' objectives (per **check-scope-boundary**); a plan-level boundary is written when the request names one. The inferred boundary is shown to the user for one confirmation before Step 1; `Mode: delivery` records it under `## Open concerns` as `Assumption (user-accepted, unverified)` instead of asking.
- **Risk**: carry or derive at least one assumption with the step that tests it and **Expected to break first**; accepted gaps are named without a step (six lines maximum).
- **Goal**: the materialized `plan.md` title states the request's outcome — the goal every goal-triage judges against; a delivery cell's verifiable goal travels as `context.md` `## Done means`, passed by path.

No **Gate** line, **Baseline** receipt, **Prepare environment** step, or **Exit gate** step is added.

A summarized plan that already carries its header metadata, boundary, and Risk is materialized unchanged.

# Mirror Pairs

Inventory of doctrine mirrored between `plan-development-task` and `execute-plan`. Scoped copies are deliberate — the planner owns the doctrine; execution keeps the slice its steps need. Drift between a pair's shared rules is a defect.

## Pairs

| Pair | Planner side | Executor side | Stays identical |
|---|---|---|---|
| Provenance | `provenance-first.md` | `provenance-proof.md` | Source table, ladder, proof commands, defaults |
| Scope boundary | `scope-boundary.md` | `scope-boundary-check.md` | Materiality test, incidental list, zone semantics |
| Exit gate | `exit-gate.md` | `run-validation-checkpoints` (SKILL.md) | Gate line, baseline receipt and invalidation, same-tree adoption, no-narrowing, waiver, flaky re-run, repair-commit rule |
| Step format | `plan-file-format.md` | `step-tracking-format.md` | Six fields, order, status semantics, frozen `Implementation` |
| TDD loop | `tdd-guardrails.md` (Iron Law section) | `execute-step` (SKILL.md) | Three-beat loop, fold-not-drop, skip justification, behavior change → new unit |
| Writing style | `writing-style.md` | `writing-style.md` | BLUF rule, core caps, banned phrases |

## Check procedure

Run when editing any file above, on either side:

1. Open both files of the pair; read the shared rule in each.
2. Compare what the pair's "Stays identical" column names — wording may differ (scoped slice), rule content may not.
3. A divergence is a defect: pick the canonical rule, apply it to both in the same change, and note the pair in the change record.
4. A new mirrored rule lands in both files in the same change — never one side with a promise to sync.

## Rationalizations to reject

| Excuse | Reality |
|---|---|
| "I only changed the executor side" | The planner doctrine now says something else; fix both |
| "The wording differs anyway" | Wording may differ; the rule it encodes may not |
| "Sync can happen later" | Later never comes; land both in one change |

# Example: Triage an Issue Before Dispatching

**Scenario**: Epic `wallet-migration` is in delivery. Cell `order-service/F2` is **done** and merged. The user raises five issues in sequence; issues 1–4 each land one rung higher than the last, and Issue 0 never takes one.
Every issue passes `clarify-request`'s gate first; issues 1–3 restate to zero inferences and pass at once, so the gate is shown once — at Issue 4, where it changes the outcome.

**Applies**: **triage-issue** → **handle-post-implementation-issue**

## Issue 0 — "The merged F2 diff has a stray trailing-whitespace line"

**Goal gate — defer, no rung.**

The complaint touches no done means, no delivered contract, and no governing decision, and it blocks nothing — taste, not goal. The orchestrator records `Deferred: trailing whitespace in F2 diff (goal-irrelevant, non-blocking)` in the index `## Notes`, answers in one line, and continues the wave; it is fixed-or-dropped at the epic integration review unless the user elevates it or it starts blocking.

## Issue 1 — "Why does the wallet retry three times?"

**Rung L0 — Answer from the record.**

The orchestrator checks the index, `context.md`, the governing ADR, and `plan.md`:

| Source | Fact |
|---|---|
| `adr-wallet-01-payment-failure-handling.md` | Retry up to 3 times, exponential backoff |
| `context.md` §Open concerns | Retry cap hard-coded during F2; flagged Minor |
| `plan.md` step 4 | Implemented retry policy |

**Answer**: "Three attempts was the ADR decision; F2 hard-coded the cap and flagged configurability as a deferred Minor. No dispatch, no artifacts."

## Issue 2 — "Is the cap actually three in production config?"

**Rung L1 — One evidence check.**

A code fact is missing, and the answer sits in one file. The orchestrator reads it itself — a bounded read needs no brief and no round-trip. A repo-wide hunt would have gone to **code-analyst**.

**Answer**: "`wallet-service/retry.ts:41` uses `maxAttempts = 3`; the Helm value is ignored. The record was stale — L0 could not settle this."

No spike artifacts; the delivery index is unchanged.

## Issue 3 — "The cap should be configurable — the fixed-3-times decision is wrong"

**Rung L2 — Direct ADR revision.**

The finding contradicts exactly one decision. The orchestrator dispatches **code-analyst** (`adr-rewrite`) to revise the ADR in place; no scope map, findings pair, or solution rebuild.
The target state does not change, so **solution-doc-writer** is not dispatched.

**Answer**: ADR revised: the cap is configured per environment with a 3-attempt default. One independent pass verifies the new `file:line` claim.
A sibling `rework-<date>.md` is planned and executed by the normal planner/executor flow — F2 is **done**, so the rework is post-merge.

## Issue 4 — "Maybe our whole failure-handling approach is wrong across payment and wallet"

**Intake gate — `clarify-request`, admit-and-proceed.** Restatement: "In your words: the failure-handling decision may be wrong across payment and wallet.
Inferred: (i) both services are in scope; (ii) a recorded decision is suspect, not the code."
Both inferences have defensible readings, so each is admitted and carried, not asked:

- (i) Scope → **B — both services**: the retry ADR governs wallet and the payment failure-handling ADR governs payment, and both share the gap → `Assumption (user-accepted, unverified): both services in scope`
- (ii) Goal → **A — incident-driven**: the retry miss surfaced the question; a design-only comparison follows if the evidence is thin → `Assumption (user-accepted, unverified): incident-driven`

Gate state `ACCEPTED`; both assumptions travel in the spike brief and the next update.
A reading the record could not support would stop (**blocked**) instead of asking.

**Rung L3 — Spike, with a stated trigger.**

Trigger: the admitted scope assumption names **two decisions/areas** (payment failure handling and wallet retry) and the ask needs option evaluation.
The orchestrator dispatches **spike-conductor** with a delta brief — original `scope.md`, both evidence docs, and the governing ADRs by path.

**Answer**: The spike investigates only the delta and updates the affected ADR and solution section; unaffected findings are reused, not rebuilt.

## Rung summary

| Issue | Rung | Dispatches | Artifacts |
|---|---|---|---|
| 0 | Goal gate — deferred | 0 | index `## Notes` line |
| 1 | L0 Answer | 0 | none |
| 2 | L1 Evidence | 0 | none |
| 3 | L2 Decision | 1 | ADR update; rework cell follows |
| 4 | L3 Spike | ≥3 | delta spike artifacts |

**Checks**: Issue 0 was deferred by the goal gate before any rung; Issue 4 was gated and its inferences admitted before a rung was chosen.
Its L3 trigger came from the answered scope, not the wording; every rung was stated with its justification; no artifact was written at L0/L1.

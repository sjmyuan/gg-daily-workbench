# Example: Re-Challenging After Investigation Contradicts an Accepted Claim

**Scenario**: The checkout spike was accepted, then the checkout area's evidence map contradicted a constraint the user had accepted. The gate re-opens on the affected claims only — never on the whole scope.

Applies **re-challenge-the-ask**.

## Input / Context
- **Accepted in round 1**: goal = reduce first-token latency on web checkout; scope = one repo, one area; constraint = "no queue in the checkout path".
- **Evidence map**: `CheckoutQueue.kt:41` already publishes to an internal queue; `CheckoutService.kt:88` awaits it synchronously before rendering.
- **Trigger named**: evidence contradicts a stated constraint.

## Findings, affected claims only
| # | Dimension | Finding | Material? |
|---|---|---|---|
| 1 | Conflict | A queue exists and is awaited — "no queue" is false as written | Yes — changes which options are compared |
| 2 | Ambiguity | "no queue" may have meant "no *new* queue" | Yes — decides whether the queue options survive |
| 3 | Scope | The other two areas are untouched by this evidence | No — settled, do not re-open |

## Output — narrowed round 2

**Q1 · Conflict · blocking** — the constraint does not match the code.
  A) Read it as "no *new* queue" — the existing awaited queue stays, options unchanged
  B) Drop the constraint — queue-based options re-enter the comparison
  C) Constrain the outcome instead — any option may use the existing queue, none may add infrastructure
Recommendation: C — the recorded tickets point at first-token cost, and the awaited queue is that cost; C keeps your real limit without hiding the cause.
Default if unanswered: none — a constraint belongs to the user, never to the agent's reading.

## User response
"Q1: C, that's what I meant."

## Result — acceptance record (summary)

| Field | Value |
|---|---|
| Restatement | Checkout spike; the queue constraint is corrected |
| Inferred | None new — affected claims only |
| Questions | 1 asked — Q1 blocking and answered |
| Gate state | `ACCEPTED` |
| Accepted assumptions | A1 carried unchanged from round 1 — target is p95 first-token under 300ms; the corrected constraint is user-stated, not an assumption |

Restated constraint: "No new infrastructure; the existing awaited queue may be changed".
Artifact update: `scope.md` receives only the corrected constraint — rewritten in place under the accepted request; git holds the history, and the record itself stays in the session.
Unaffected claims: not re-opened — round 1 answers stand.
Rounds used: 2, within the gate's budget.

Validation:
- The trigger was named before re-opening.
- Only the two affected claims were re-opened.
- One question was asked, narrower than round 1.
- The corrected constraint replaces the old one rather than being appended.
- Round 1's admitted assumption A1 is still carried — nothing in this round settled it.

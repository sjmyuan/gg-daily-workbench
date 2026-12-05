# Example: Challenging a Vague Request Before Accepting a Spike

**Scenario**: A user opens a spike with one sentence and expects investigation to start. The choice of metric changes the area split, so the gate runs before `scope.md` exists.

Applies **clarify-the-ask**.

## Input / Context
- **Request**: "Our checkout is slow, spike what we should do."
- **Stakes**: the spike's area split depends on which latency the user means.
- **Known**: three open tickets mention waiting on the first token; none mention query time.

## Restatement
"In your words: checkout is slow and you want a spike on options."

**Inferred** — shown back before any work starts:
1. The goal is user-perceived speed, not infrastructure cost.
2. The surface is web checkout.
3. "Slow" is one latency path, not all of them.

Three inferences → the gate cannot pass privately; round 1 runs.

## Findings before filtering
| # | Dimension | Finding | Material? |
|---|---|---|---|
| 1 | Ambiguity | "slow" — first byte, query, or paint? | Yes — changes the split |
| 2 | Scope | Web checkout, mobile, or both? | Yes — changes the repos |
| 3 | Goal | Driver is user complaints or infrastructure cost? | Closed by inference 1 — shown back, not asked |
| 4 | Constraints | Is adding a cache or queue allowed? | No — the repo answers it |
| 5 | Success criteria | No target latency stated | Yes — changes the done criteria |

Findings 3 and 4 close without a question: 3 by inference 1, shown back; 4 by the repo's acceptance criteria.

## Output — batched gate, round 1

**Q1 · Ambiguity · blocking** — "slow" names three different measurements.
  A) First-token latency — the spike covers streaming and buffering
  B) Query latency at p95 — the spike covers indexing and caching
  C) Time to interactive — the spike covers bundle and render path
Recommendation: A — all three open tickets mention waiting on the first token; none mention query time.
Default if unanswered: none — blocking.

**Q2 · Scope · non-blocking** — "checkout" is one surface or three.
  A) Web checkout only — one repo, one area
  B) Web plus mobile — two repos, contract-first edge
  C) All checkout surfaces including POS — three areas
Recommendation: A — every ticket is web; expand later if mobile reports appear.
Default if unanswered: A.

**Q3 · Success criteria · non-blocking** — no target is stated.
  A) p95 first-token under 300ms — measurable now
  B) Any improvement users notice — measure, no target
Recommendation: A — a decision ADR needs a falsifiable target.
Default if unanswered: A.

## User response
"Q1: A. Q2: just web for now. Take the defaults on the rest."

## Result — acceptance record (summary)

| Field | Value |
|---|---|
| Restatement | "Checkout is slow and you want a spike on options." |
| Inferred | 3 — goal = perceived speed; surface = web checkout; "slow" = one latency path |
| Questions | 3 asked — Q1 blocking and answered; Q2 answered; Q3 defaulted |
| Gate state | `ACCEPTED-WITH-ASSUMPTIONS` |
| Accepted assumptions | A1 `Assumption (user-accepted, unverified)` — target is p95 first-token under 300ms, per the Q3 default |

Handed to the calling skill:
- The record stays in the session; `scope.md` receives only the outcome.
- Outcome: goal = reduce first-token latency on web checkout; boundaries = one repo, one area.
- A1 goes to `scope.md` under `## Accepted assumptions`.
Round 2: not due — no re-challenge trigger.

Validation:
- The inference list was shown before any question.
- Three questions carried options and an evidence-backed recommendation; the two non-blocking ones carried a default.
- One blocking question held the gate until answered.
- The batch meets the question quality bar.

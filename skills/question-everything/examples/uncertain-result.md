# Example: Verification Cannot Settle a Claim (UNCERTAIN)

**Scenario**: A sub-agent reported that a legacy batch job "emails a report to the finance team every night".
The claim feeds a compliance area, so the verification loop runs before it enters the findings doc.

Applies **verify-sub-agent-results** — the **question-the-result** → verify → compare loop.

## Input / Context
- **Original sub-agent result**: "The nightly job emails the finance report — `NightlyReportJob.kt:23` builds a recipient list."
- **Stakes**: compliance; the claim decides whether finance data leaves the system by email.

## Questioning (question-the-result)
1. **Correctness** — Does the cited line build a recipient list, or a different list? Is the email step reachable?
2. **Evidence** — The recipient source may live in an external config system the repo does not hold.

Prioritized challenges:
- **C1 (Correctness, high)** — `NightlyReportJob.kt:23` builds a recipient list: the line may build an internal distribution list, and the send step may be gated by an external flag.
  Satisfactory answer: confirm the line's data source and the send step's reachability.
- **C2 (Evidence, medium)** — The recipient list is "the finance team": the addresses may come from an external config system not in the repo.
  Satisfactory answer: name the config source, or show the addresses are in the repo.

## Verification (new code-reading verifier)
The evidence is code, so a NEW read-only code-reading agent (not the original instance) is dispatched with the protocol brief (abridged — full schema in `reference/verification-protocol.md`):
- The original claim and C1–C2.
- Established evidence: the producer's cited `NightlyReportJob.kt:23`.
- Open claims: the send step's gating flag; the recipient source.
- Searched-negatives: report-sending call sites already enumerated.
- Scope slice: the compliance claim this result feeds.

## Comparison (verdicts vs. result)
- **C1** — AGREE: the line builds the recipient list; the send step is reachable and ungated.
- **C2** — UNCERTAIN: the recipient addresses load from an external config service at runtime; the repo cannot show what it returns.

An UNCERTAIN verdict is valid: **no further round is dispatched.**

## Outcome
- C1 is accepted as verified.
- C2 is tagged **unverified** in the findings doc's evidence table, with what is missing: "recipient source is an external config service; needs a runtime check or an owner's confirmation".
- The gap is surfaced to the user; the loop stops here — it never chases convergence with another verifier round.

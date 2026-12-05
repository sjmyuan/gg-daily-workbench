---
name: conduct-spike
description: Run decision-first spikes that investigate just enough and produce template-conformant ADRs passing an acceptance gate, with an architecture overview only for a named consumer. Prefer the project's own equivalent when one exists. Use when running, scoping, continuing, or re-investigating a spike, or deciding a question that reasoning alone cannot settle.
---

<when-to-use-this-skill>
- Run a spike when reasoning alone cannot settle the question — feasibility, a measurement, a comparison, a dependency
- Offer a bounded spike when an ADR or decision rests on an unverified claim — never adopt on assertion
- Scope a spike into areas holding its decision problems ("How to …") before investigating
- Decide a one-off technical question that needs code evidence — the fast path, one ADR
- Continue a prior spike into unresolved areas, or turn pre-existing investigation notes into ADRs
- Re-investigate a decided ADR after implementation revealed a problem
- Produce an architecture overview that has a named consumer
- Do NOT load for one code fact (`investigate-code`), and do NOT re-run a spike for a settled ADR — rewrite it via **continue-spike** step 4
- Do NOT load to build an implementation or deliver a feature (`orchestrate-feature-delivery`)
</when-to-use-this-skill>
<knowledge>

<spike-definition>
A spike settles decisions; documents are a by-product. Investigate only until the decision is credible, then stop.

| Artifact | Required | Rule |
|---|---|---|
| ADR per problem | Always | Passes **adr-acceptance**; the primary output |
| `scope.md` | When ≥2 problems or a continuation is likely | The fast path keeps the scope in the ADR's Context |
| Architecture overview (`solution.md`) | Optional | Only for a named consumer; references ADRs, never mirrors them |

Never write production code, config, or tests — a spike ends at decisions.
</spike-definition>
<spike-layout>
`<base>/spikes/<spike-name>/` holds `scope.md`, `adrs/`, and optional `solution.md`.
Writes stay inside `**/spikes/**`; unresolved root → `resolve-artifact-location`. Detail: **reference/consumer-artifacts.md**.
</spike-layout>
<adr-contract>
Every ADR follows `draft-adr`'s template and passes the **adr-acceptance** gate before presentation or adoption.
Gate essentials: template order · `Option N` labels reused · `HC n`/`SP n` drivers with metric and threshold.
Also: every option against every driver · decision-flipping claims cited or **unverified** · the ADR stands alone.
A short ADR that passes beats a long one that does not. Checks: **reference/adr-acceptance.md**.
</adr-contract>
<evidence-sufficiency>
Enough evidence: every claim that could flip the chosen option is verified against a primary source.

- Cite `file:line` at the claim; no separate ledger is required.
- Confidence is a tag, not a document: **verified** / **inferred** / **unverified** with what would settle it.
- Verify only what the decision turns on; never present inference as fact.
Detail and anti-patterns: **reference/evidence-sufficiency.md**.
</evidence-sufficiency>
<scale-routing>
Default: run in-session. Dispatch only when areas ≥2, or one area's reading would crowd the orchestrator's context.

- One area session investigates, writes its ADRs, and returns once; never split its phases across agents.
- Verify a return on an independent seat only when the decision is cross-area or load-bearing.
- Never dispatch scope definition or the ADR review.
- Resolve each role before its first dispatch — project agent, else the named one, else the default with the role's skill.
Thresholds and brief: **reference/scale-and-dispatch.md**.
</scale-routing>
<spike-lifecycle>
Propose → scope gate → decide → ADR review → optional artifacts → handoff.
Problem `open` → `decided`; area status is derived, never stored; one review per ADR set.
Scope model: **reference/spike-scope-guide.md**.
</spike-lifecycle>
<review-pacing>
The ADR set is the one artifact review: each chosen option, its winning drivers, its cost, what stays unverified.
When the set is large (≥4 ADRs) or code-dense, brief first: a route over the ADRs that carry the decision, one prediction, one self-check; a smaller set gets the route and the decision request only.
Brief fields: route — the 2–3 rows that carry the decision; prediction — the claim the reviewer is most likely to challenge; self-check — the one check that would have invalidated the set had it failed.
</review-pacing>
<adr-uncertainty-signals>
Offer a spike when a decision hinges on what reasoning alone cannot settle:
- **unverified assumption** · **unknown feasibility** · **missing measurement**
- **undecidable comparison** · **uninvestigated dependency** · **reviewer disagreement**
</adr-uncertainty-signals>
<context-loading-guide>

| Load when | Provides | File |
|---|---|---|
| First read — the whole skill on one fast-path decision, with a gate-passing ADR | Single-decision walkthrough and decision spine | [examples/single-decision-spike.md](examples/single-decision-spike.md) |
| Two or more areas, or a decision to dispatch | Dispatch, area return, ADR set, review | [examples/multi-area-spike.md](examples/multi-area-spike.md) |
| Resume, pre-existing notes, or a reversal | Re-investigate and rewrite an adopted ADR | [examples/continue-spike.md](examples/continue-spike.md) |
| An ADR rests on an unverified claim | Offer, scope, and decide a bounded spike | [examples/suggest-spike.md](examples/suggest-spike.md) |
| Judging an ADR ready to present or adopt | The acceptance gate and its failure modes | [reference/adr-acceptance.md](reference/adr-acceptance.md) |
| Deciding how much investigation is enough | Sufficiency test, confidence tags, verification depth | [reference/evidence-sufficiency.md](reference/evidence-sufficiency.md) |
| Scoping, decomposing, or continuing a spike | `scope.md` skeleton, area/problem split, statuses | [reference/spike-scope-guide.md](reference/spike-scope-guide.md) |
| Choosing in-session work or a dispatch | Thresholds, probe fan-out, role resolution, area brief, return contract | [reference/scale-and-dispatch.md](reference/scale-and-dispatch.md) |
| Someone asked for an architecture overview | Consumer test, overview brief, handoff map | [reference/consumer-artifacts.md](reference/consumer-artifacts.md) |
</context-loading-guide>
</knowledge>
<capabilities>

<define-spike-scope>
**Objective**: Get the question and its drivers accepted before any investigation; keep the fast path small.
1. Restate the question and its open inferences; propose `How to …?` problems, grouped into areas at ≥2.
2. Run `clarify-request`'s intake gate once: ≤3 questions plus each problem's drivers and metrics.
3. Record goal, boundaries, drivers, problems in `scope.md` or the ADR's Context; the transcript stays in the session.
**Gate**: the question and drivers are settled — by the user's acceptance, or, when the request already states both with zero open inference, by the recorded drivers. A problem without a driver is not ready to investigate.
</define-spike-scope>
<decide-spike-problems>
**Objective**: Settle each problem with an ADR that passes the gate.
1. Investigate to sufficiency — trace only what the options need and verify what could flip the choice.
2. Draft one ADR per problem with `draft-adr` from the accepted drivers; never infer a driver.
3. Each option gets a target-state view — its own when the topology changes, the shared topology plus a `Δ` for a substitute; the winner's changes carry `file:line`, diff, confidence, verify, rollback.
4. Run **adr-acceptance** on each ADR; fix the ADR, not the checklist.
5. Return the ADR set with its gate result, each unverified claim, and the options the evidence ruled out.
**Gate**: every ADR passes **adr-acceptance**; an unverified decision-flipping claim blocks adoption unless the user accepts the risk.
</decide-spike-problems>
<accept-adrs>
**Objective**: Get the decisions reviewed and adopted.
1. Present the ADR set per **review-pacing**.
2. On feedback, revise the ADR in place and re-run the gate on the changed sections only. After 2 revise rounds on one ADR, put the divergence (the driver or option in dispute) to the decider instead of rewriting again.
3. Set `Status: adopt`, mark each problem `decided`, and record an implementation need as one handoff line.
**Gate**: each ADR is accepted or explicitly waived, and every adopted ADR passes the gate.
</accept-adrs>
<continue-spike>
**Objective**: Add, re-investigate, or reverse decisions without redoing settled work.
1. Load the existing ADRs; treat `verified` claims and adopted decisions as settled.
2. Re-investigate only the delta; re-open the scope gate only when the question itself changes.
3. Rewrite the ADR in template form with options re-evaluated against the new evidence; re-run **adr-acceptance**.
4. When nothing new is known and only the ADR text must change, dispatch `code-analyst` with `Output: adr-rewrite` and the settled digest — no re-investigation, no reopened scope.
5. Update each artifact that already cites the changed ADR; produce a new one only if a consumer now exists.
**Gate**: changed ADRs pass the gate; no settled claim is re-verified without new evidence.
</continue-spike>
<produce-optional-artifact>
**Objective**: Produce an architecture overview only when a consumer needs it.
1. Name the consumer and what they will do with the artifact. No consumer → produce nothing, and say so.
2. Apply `write-solution-doc`, citing decisions, never mirroring them.
3. Link the artifact from the handoff; never let it become a second decision record.
**Gate**: a named consumer exists, and no decision is restated as new content.
</produce-optional-artifact>
<suggest-spike>
**Objective**: Offer a focused spike when a decision rests on unverified evidence.
1. Detect a signal in **adr-uncertainty-signals**, name the uncertainty, offer the spike; never start unconfirmed.
2. Accepted → **define-spike-scope** with that uncertainty as the problem; declined → tag the claim **unverified**.
**Gate**: the user accepted or declined before the ADR is adopted.
</suggest-spike>
</capabilities>
<rules>
<rule>When reasoning cannot settle a question, run **define-spike-scope**, **decide-spike-problems**, **accept-adrs**.</rule>
<rule>Before presenting any ADR set, apply **review-pacing**; the ADR review is the only artifact checkpoint.</rule>
<rule>Before an architecture overview, apply **produce-optional-artifact** — a named consumer or nothing.</rule>
<rule>When the user resumes, supplies notes, a fact changes, or only a settled ADR must be rewritten, apply **continue-spike**.</rule>
<rule>Dispatch only per **scale-routing**; never split an area's phases across agents.</rule>
<rule>A dispatch names the resolved agent and its role skill; never resolve a role silently.</rule>
<rule>When an ADR hinges on unverified evidence, apply **suggest-spike** before adopting it.</rule>
<rule>When an ADR must change, apply `draft-adr` — never hand-edit — and gate the result here.</rule>
<rule>Keep every write inside the spike folder per **spike-layout**; stop and report on any outside path.</rule>
<rule>When the artifact base root is unresolved, apply `resolve-artifact-location` before the first write.</rule>
</rules>

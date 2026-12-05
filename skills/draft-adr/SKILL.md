---
name: draft-adr
description: Guide users through drafting well-structured ADRs sized to the decision's blast radius — a light record for reversible decisions, full per-option tech details and implementation plan for one-way doors. Prefer the project's own equivalent when one exists. Use when creating, drafting, or authoring an ADR, documenting decisions, evaluating options, compiling a record from raw notes or spike evidence, or recording a reversible decision quickly.
---

<when-to-use-this-skill>
- User wants to create, draft, or author an ADR
- User needs to document an architectural or technical decision
- User wants to evaluate and compare architecture options
- User wants each option evaluated by its technical implementation (diagrams + diffs + implementation plan) — the heavy tier
- User wants a quick decision record for a reversible, low-blast-radius decision — the light tier
- User wants to structure rough notes or raw discussion points into an ADR
- A decision problem with drivers and cited evidence needs its options evaluated and drafted into an ADR
</when-to-use-this-skill>

<knowledge>
<seeded-brief>
A seeding brief supplies the problem, decision drivers, candidate and rejected options, cited `file:line` evidence, and sibling constraints — settled intake. Run headlessly: never re-derive, re-ask, or search beyond the brief; read a cited region only to copy diff lines. Return the ADR at `draft`, the choice marked a recommendation — the caller's human ratifies `adopt` — plus relied-on evidence, assumption-based decisions, and missing constraints. Headless, skip presenting: return the route, prediction, and self-check; the caller records the state.
</seeded-brief>

<adr-weight-triage>
Triage the record's weight once the problem is confirmed. Heavy (one-way door): reversal costs a data migration, a published contract, new infrastructure, or spans teams. Light (two-way door): a reversible in-service substitution — rollback is a revert. State the reversibility fact and confirm the tier; never silently downgrade a one-way door. Light skips **detail-options-tech** and the plan; a one-way driver found later upgrades the tier.
</adr-weight-triage>

<option-labeling>
Label each option `Option N: <name>` once in **define-considered-options** — numbers only, never letters or bare names. Reuse the exact label in every later section, table, diagram, and plan change IDs.
</option-labeling>

<diagram-content>
Judge a diagram by what it carries, never by node count. Contract, including one view per option: **reference/diagram-contract.md**.
</diagram-content>

<context-loading-guide>

| Load when | Provides | File |
|---|---|---|
| Compiling the final ADR (**compile-adr** step 3) | ADR markdown template with placeholders | [reference/adr-template.md](reference/adr-template.md) |
| After `scripts/check_adr.py` passes (**compile-adr** step 7) | Judgment-item checklist; fix the ADR, not the checklist | [reference/adr-quality-checklist.md](reference/adr-quality-checklist.md) |
| Prompting for decision drivers or brainstorming options | Driver categories and option prompts | [reference/prompting-guide.md](reference/prompting-guide.md) |
| Writing an option card or detailing its tech implementation | Concreteness test, change-set format, grounding contract | [reference/option-tech-details-guide.md](reference/option-tech-details-guide.md) |
| Drawing or reviewing any ADR diagram | Label, delta, failure-path, per-option vs shared, anti-patterns | [reference/diagram-contract.md](reference/diagram-contract.md) |
| Writing or reviewing any ADR prose | BLUF, caps, detail carriers, banned phrases | [reference/writing-style.md](reference/writing-style.md) |
| Full walkthrough from a well-formed problem statement | Heavy-tier walkthrough of all capabilities | [examples/database-selection.md](examples/database-selection.md) |
| The finished ADR document for that walkthrough | Full template instance: cards, matrix, plan | [examples/database-selection-adr.md](examples/database-selection-adr.md) |
| Structuring partial notes or rough ideas into an ADR | Auth walkthrough from unstructured input | [examples/from-rough-notes.md](examples/from-rough-notes.md) |
| Recording a reversible, low-blast-radius decision | Light-tier walkthrough: triage, baseline, light compile | [examples/lightweight-adr.md](examples/lightweight-adr.md) |
| Mid-session corrections; diagrams must stay current | **sync-diagrams** walkthrough | [examples/diagram-sync.md](examples/diagram-sync.md) |
| Per-option tech details with diagrams and code diffs | Worked example for one area | [examples/option-tech-details-example.md](examples/option-tech-details-example.md) |

</context-loading-guide>

</knowledge>

<capabilities>

<define-problem>
1. Ask the user to describe the decision in 2–3 sentences.
2. If vague, ask follow-ups to clarify scope, stakeholders, and systems involved.
3. Resolve ambiguous terms and implicit assumptions.
4. Restate the problem as a structured summary and ask: "Does this accurately capture the problem?" — brief first when it carries unchecked claims: a route into the code, one prediction, one self-check.
5. Iterate until the user confirms.
6. Triage the ADR's weight per `<adr-weight-triage>` and confirm the tier with the user before evaluating.
7. Draw the C4 context per **reference/diagram-contract.md**, zooming to a flowchart or sequence where one flow decides.
</define-problem>

<define-decision-drivers>
1. Ask: "What are the key factors, constraints, or priorities that will influence this decision?"
2. If the user struggles, suggest categories from **reference/prompting-guide.md**.
3. Classify each driver as a hard constraint (knock-out) or a soft preference, tagged `HC n` / `SP n`.
4. Give each driver a metric, a threshold, and how it is measured — "low cost" becomes "≤ $400/month, invoiced cost".
5. Summarize one fact per bullet and ask the user to confirm or reorder by priority.
</define-decision-drivers>

<define-considered-options>
1. Ask: "What options have you already considered for addressing this problem?"
2. If only one option, brainstorm alternatives per **reference/prompting-guide.md** — always offering the status quo as the baseline when viable: it prices every other option's migration cost.
3. Ensure each option names a distinct mechanism — a different vendor of the same mechanism is not a distinct option.
4. Cap the list at 3–4 distinct options — if more remain, ask the user which 3–4 to evaluate and park the rest.
5. Assign each a stable `Option N: <name>` label, present the list, and ask the user to confirm before evaluating.
</define-considered-options>

<evaluate-options>
1. For each option, ask its strengths and the risks this mechanism introduces — never a generic risk list.
2. Heavy tier only: apply **detail-options-tech** to every option whose code is accessible — do not wait to be asked; apply its no-access branch otherwise.
3. Draft the option's card per **reference/adr-template.md**, passing the **Concreteness test** in **reference/option-tech-details-guide.md** — rewrite failing sentences first. Heavy tier, present it with its target-state view; confirm.
4. Fill the driver-impact table per driver: the mark, the measured value, the evidence reference, and the confidence.
5. After all options, fill the comparison matrix table; add a matrix diagram or elimination tree only per **reference/diagram-contract.md**.
6. Ask which option best satisfies the drivers; when leaders split on soft preferences, apply the user-confirmed priority order and name the deciding `SP n`.
</evaluate-options>

<detail-options-tech>
1. Determine the evidence base: investigation notes or citations (e.g., from a spike's ADR) and code accessibility.
2. If no evidence but code is accessible, build an evidence map via `investigate-code`: entry points, key locations with `file:line`, call chains.
3. Number every required change `C1`, `C2`, … per option; reuse the numbers in the option card and the plan.
4. Draw each option's target-state view and build its change set per **reference/option-tech-details-guide.md** — grounded to the evidence map, confidence-tagged **verified / inferred / unverified**; never invent APIs, symbols, or files.
5. If no evidence and no code access: show each change's added-only diff, mark locations **unverified**, and recommend a `conduct-spike` spike.
6. Present each option's tech details and ask whether any need correction or deeper investigation.
</detail-options-tech>

<compile-adr>
1. Gather confirmed outputs: problem statement, drivers, options, evaluations, change sets.
2. Prompt for metadata: title, owners, status (draft | adopt | declined | superseded); headless, fix status `draft` per `<seeded-brief>`.
3. Load **reference/adr-template.md** and populate it — the recommended option in `**Chosen:**` with a synthesized justification; heavy adds each option's `#### Tech Details`, light takes the template's light variant.
4. Heavy: build the `## Implementation Plan` — ordered change IDs, prerequisites, verify and rollback lines per change; reference the diffs, never restate them.
5. Heavy: draw the target-state view per **reference/diagram-contract.md** and embed it with the session's diagrams.
6. Fill Consequences from the evaluated pros/cons and risks; set `**Revisit when:**` to the change that reopens it.
7. Run `python3 scripts/check_adr.py <adr-file>`; fix every `finding:` line (exit 1). Then load **reference/adr-quality-checklist.md** and pass every judgment item.
8. Brief first — a route over the cards and the chosen option's anchors, one prediction, one self-check — then present: "Adjust any section before saving?" Record `reviewed`, or `waived` if the user declines to read.
</compile-adr>

<sync-diagrams>
1. After a confirmed correction or new finding, apply `draw-mermaid-diagrams` (**sync-diagram-set**) to the session's diagrams per **reference/diagram-contract.md**.
2. Restate each delta in ADR terms: which option card, driver, or section the updated diagram supports.
3. Cross-check the ADR: no driver, option verdict, or chosen outcome is contradicted by a diagram.
4. Present updated and new diagrams with the revised ADR content, noting which changed.
</sync-diagrams>

</capabilities>

<rules>
<rule>Run the linear pipeline with confirmation between steps: **define-problem** → **define-decision-drivers** → **define-considered-options** → **evaluate-options** → **compile-adr**, at the weight triaged in **define-problem**.</rule>
<rule>Overturning a published decision: draft a new ADR carrying `Supersedes:`; the old ADR gets only `superseded` status plus a `Superseded by:` link — never rewrite its history.</rule>
<rule>When a seeding brief supplies the intake, run the flow headlessly per **seeded-brief**.</rule>
<rule>If the user adds an option mid-evaluation, apply **evaluate-options** to assess it, then **sync-diagrams** to update the ADR's matrix and diagrams.</rule>
<rule>If the user revises the problem or drivers, re-apply the affected downstream capabilities, then **sync-diagrams** to update every affected diagram.</rule>
<rule>After each user confirmation, update any in-progress ADR draft so nothing is lost.</rule>
<rule>When the user corrects confirmed content or reveals new context, apply **sync-diagrams** to update affected diagrams and add new ones.</rule>
<rule>When explaining context or a solution, draw the matching diagram without being asked — mechanics via `draw-mermaid-diagrams`, content per **reference/diagram-contract.md**.</rule>
<rule>Heavy tier, never present an option without its mechanism flow, target-state view, and — code accessible — a change set whose every entry carries a real diff; no guard, retry, or timeout without the driver or failure it answers.</rule>
<rule>When the problem restatement or the completed ADR goes for confirmation, apply the owning step's brief first — never present a large artifact cold.</rule>
</rules>

# Pipeline Integration

The findings doc pair sits upstream of ADRs and the solution doc, and is seeded by investigation.

## Position

`investigate-code` (evidence) → **findings doc pair** → `draft-adr` (decisions) → `write-solution-doc` (target state)

## Handoff

| Point | Rule |
|---|---|
| Upstream input | Verified investigation results for one area, with an evidence map (`file:line`, call chains, confidence). |
| Embedding session | A seeding brief for one area, or a standalone findings writer, loads this skill to author or update a per-area pair. |
| Seed (spike) | One investigation result per area seeds one pair; this skill owns the format and IDs. |
| Output path | `<spike-folder>/docs/findings-<area>.md` plus `<spike-folder>/docs/evidence-<area>.md` inside a spike; a user-provided path otherwise. |
| Downstream | `draft-adr` grounds options in the evidence doc; `write-solution-doc` cites IDs for the current-state baseline. |
| Diagram layer | Topic diagrams are drawn and validated by `draw-mermaid-diagrams`; this pair owns the question framing and `file:line` annotations. |

## Return contract

When seeded by an orchestrator, return:
- The saved paths `docs/findings-<area>.md` and `docs/evidence-<area>.md`.
- The derived question list, when the brief replaced user confirmation.
- Evidence gaps (❓) and any ⚠️ inconsistencies found in the source results.
- Cross-area constraints that reference the other area's pair.

## Seeded brief acceptance

A spike dispatch brief carries more than paths. When it supplies any of the following, treat the item as settled input:

| Item | Behaviour |
|---|---|
| Investigation results (inline) | Record faithfully — summary, evidence map, search log. Never re-investigate. |
| Known locations (digest) | Use the `file:line` as given; never re-open the file to confirm it. |
| Already searched (digest) | Carry into searched-negatives; never repeat the query. |
| Intake record (system, scope, depth, consumer) | Adopt it; never explore to discover where the scope or the pair belongs. |
| Question list (derived topics) | Derive topics from the brief's scope and intake record; the brief stands in for user confirmation — include the derived list in the return. |
| Absolute artifact paths | Write there directly; never search the filesystem for the artifact folder. |

Guard: a claim arriving with no location and no verdict is not silently dropped — flag it in the return contract so the orchestrator can re-brief that unit.

## Shared schema

Consumers rely on five stable elements:
- Fixed human-doc section order
- Evidence-doc section order
- Scope-slug IDs
- `file:line` evidence
- 5-tag confidence model

## Publishing

The human doc is self-contained — no claim IDs, confidence tags, ledger, or evidence-doc link — so it publishes to any external system unchanged. The evidence doc stays repo-only.

## Guard

| Do not load for | Route to |
|---|---|
| Target-state architecture, solution docs, decision records | `write-solution-doc`, `draft-adr` |
| Mermaid mechanics, diagram validation, or diagram sync | `draw-mermaid-diagrams` |
| Unverified investigation output | `investigate-code` first |

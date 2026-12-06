---
name: write-solution-doc
description: Produce C4, sequence/flowchart, API/event schema, RAID, and RACI solution documentation (中文：编写方案文档). Prefer the project's own equivalent when one exists. Use when documenting a finalized solution decision, the current architecture (as-is), or compiling a multi-section solution document — including its C4 (C2/C3), sequence/flowchart, API or event schema, RAID, and RACI matrix sections.
---

<when-to-use-this-skill>
- User wants to document a finalized solution decision or architecture
- User wants the document's C4 (C2/C3), sequence, or flowchart diagrams as part of compiling a solution document
- User needs API or event schemas for the document
- User wants RAID analysis or a RACI matrix
- User wants to compile a multi-section solution document
- A decided option needs its target-state solution documented
- User wants to document the current architecture (as-is) or evolve a baseline into the target state
- 用户要求编写方案文档 / 解决方案文档（中英双语均触发）
</when-to-use-this-skill>

<knowledge>
<solution-doc-structure>
9 fixed sections in canonical order and numbering, with `**Takeaway:**` under every section. Load **reference/solution-doc-structure.md** for titles, `N.M` numbering, and template.
</solution-doc-structure>

<current-state-mode>
The same format documents **current state** and evolves a baseline into **target state**.
Load **reference/current-state-mode.md**, or **reference/seed-input-contract.md** when a seeding brief supplies mode and seed content.
</current-state-mode>

<c4-model>
**C2 (Container)** = building blocks; **C3 (Component)** = one container's internals. Draw both via `draw-mermaid-diagrams` (`author-mermaid-diagram`).
</c4-model>

<diagram-delegation>
This skill chooses the type per section: messages → sequence, decisions → flowchart, both → both, lifecycle → state.
It also sets focus and splits a crowded view; `draw-mermaid-diagrams` owns authoring, validation, and sync.
</diagram-delegation>

<concise-writing>
Prose follows BLUF, hard caps, atomic bullets, tables-over-prose, and single source of truth, with a ~20% delete pass. See [reference/writing-style.md](reference/writing-style.md).
</concise-writing>

<interview-protocol>
Questioning protocol shared by all capabilities: ask 3–8 targeted questions (3–10 for **clarify-business-context**), one at a time, waiting for each answer before the next.
After producing an artifact, present it and ask the user to confirm; refine from feedback until confirmed.
Prefer propose-then-refine: when confirmed context already implies an answer, draft the row, diagram, or schema and ask for correction instead of questioning from scratch.
</interview-protocol>

<context-loading-guide>

| Load when | Provides | File |
|---|---|---|
| Full end-to-end example | Final solution document | [examples/full-solution-document.md](examples/full-solution-document.md) |
| Diagram-focused example | C2, C3, sequence, flowchart | [examples/c4-and-interaction-diagrams.md](examples/c4-and-interaction-diagrams.md) |
| API/event contract example | REST + Kafka/Avro | [examples/api-contracts.md](examples/api-contracts.md) |
| Deps/maintainers example | Docs, deps, ownership | [examples/dependencies-and-maintainers.md](examples/dependencies-and-maintainers.md) |
| RAID/RACI example | Governance, ownership | [examples/raid-and-raci.md](examples/raid-and-raci.md) |
| Diagram-sync example | Mid-session corrections | [examples/diagram-sync.md](examples/diagram-sync.md) |

</context-loading-guide>

</knowledge>

<capabilities>

<clarify-business-context>
1. Detect the user's language and respond in it.
2. Ask 3–10 questions per **interview-protocol** about: the problem; alternatives and why this one; constraints (timeline, budget, compliance); stakeholders and end users; scope in and out.
3. Summarize the context and ask the user to confirm before continuing.
4. If the user provides existing context, incorporate it directly and confirm understanding.
</clarify-business-context>

<draw-c4-topology>
1. From the confirmed context, identify the C2 containers involved by their real service names.
2. Ask 3–8 clarifying questions per **interview-protocol** about: participating systems/services/applications; communication style (sync HTTP, async messaging, gRPC); external systems and users.
3. Produce a C2 Container diagram via `draw-mermaid-diagrams` (`C4Container`).
4. On confirmation, zoom into the most critical container for a C3 diagram; offer additional C3 diagrams if needed.
5. Produce a C3 Component diagram via `draw-mermaid-diagrams` (`C4Component`).
</draw-c4-topology>

<draw-interaction-diagrams>
1. From the confirmed topology, identify the key interaction flows.
2. Per flow, choose sequence, flowchart, or both; if unsure, explain the trade-off and ask.
3. Ask 3–8 questions per **interview-protocol** about: which flows are most critical; call order, sync vs async, error/edge flows; decision points, branch conditions, start/end states.
4. Produce one Mermaid diagram per critical flow via `draw-mermaid-diagrams` (`author-mermaid-diagram`).
</draw-interaction-diagrams>

<design-api-event-schema>
1. Ask 3–8 questions per **interview-protocol** about: API style (REST, gRPC, GraphQL, async); required fields, types, validation; auth; rate limiting, pagination, idempotency.
2. Document each contract per **reference/api-design-standards.md**: endpoint/topic, method, schemas as code blocks, auth, error codes; events also carry versioning and DLQ handling.
</design-api-event-schema>

<list-related-documents>
1. Ask 3–5 questions per **interview-protocol** about: design docs, RFCs, ADRs; external API or vendor specs; regulatory/compliance documents; prior solution docs.
2. List each as a table row: title, type (RFC/ADR/Design/External), link/path, one-line relevance.
</list-related-documents>

<list-external-dependencies>
1. From the diagrams and interactions, identify external systems/services depended on.
2. Per dependency, ask per **interview-protocol** for: name and description; owning team; primary contact; SLA/availability; fallback — present all as one table.
</list-external-dependencies>

<list-maintainers>
1. For each component, identify: component name; owning team; primary contact; secondary contact — present as one table.
</list-maintainers>

<list-raids>
1. Identify Risks, Assumptions, Issues, and Dependencies across all four categories.
2. Per category, ask 3–5 questions per **interview-protocol** — e.g. "What if the primary DB is unavailable?" / "Assuming <100ms upstream?" / "Unresolved disagreements?" / "Need another team first?"
3. Document each item and present one table per category, per **reference/raid-raci-frameworks.md**.
</list-raids>

<list-raci>
1. Identify key tasks, decisions, and deliverables across design, implementation, testing, deployment, and operations.
2. Identify all teams/roles involved.
3. Ask 3–8 clarifying questions per **interview-protocol** to assign R/A/C/I per task.
4. Apply the RACI rules in **reference/raid-raci-frameworks.md** — exactly one "A" per row; a row with no "A" is a defect; `R/A` in one cell means the same role is both responsible and accountable.
5. Present the matrix: tasks as rows, roles as columns, R/A/C/I in cells.
</list-raci>

<structure-solution-doc>
1. Load **reference/solution-doc-structure.md** and compile all confirmed sections using its canonical titles, `N.M` numbering, template, and rendering rules (apply **concise-writing**).
2. Run the quality gates before presenting: the concise check per **concise-writing** (`reference/writing-style.md`) and the template's **Concreteness test**.
3. Brief before presenting: a route over the document's decision points, one prediction on a target-state claim, and one self-check.
4. Present the document and offer to refine any section; record `reviewed`, or `waived` when the user declines to read.
5. In a seeding brief, return the route, prediction, and self-check instead of presenting; the caller briefs and records the state.
</structure-solution-doc>

<sync-diagrams>
1. After a confirmed correction or new finding, apply `draw-mermaid-diagrams` (**sync-diagram-set**) to the document's diagrams.
2. Restate each delta in document terms: which section and takeaway the updated diagram supports.
3. Cross-check the document: every confirmed fact appears in a diagram, none contradicts the latest state, and each diagram's takeaway still matches.
4. Present updated and new diagrams with the revised sections, noting which changed.
</sync-diagrams>

</capabilities>

<rules>
<rule>When a seeding brief supplies a mode and seed content, run headlessly per **reference/seed-input-contract.md** — never run **clarify-business-context**.</rule>
<rule>When the user provides a solution decision to document, begin with **clarify-business-context**.</rule>
<rule>Follow the sequence unless asked otherwise: clarify-business-context → draw-c4-topology → draw-interaction-diagrams → design-api-event-schema → list-related-documents →
list-external-dependencies → list-maintainers → list-raids → list-raci → structure-solution-doc. **sync-diagrams** is cross-cutting.</rule>
<rule>When a correction or new finding changes confirmed content, apply **sync-diagrams** before continuing.</rule>
<rule>When the user provides existing diagrams or architecture, incorporate them directly and confirm whether to reuse, modify, or add alongside.</rule>
<rule>When the user confirms ("looks good", "proceed", "next"), move to the next capability.</rule>
<rule>When drawing, validating, or syncing any diagram, apply the `draw-mermaid-diagrams` skill for mechanics — validate via `validate-diagram-syntax` to 0 errors before presenting.</rule>
<rule>When the user says "skip [section]" or asks to jump to a capability, adjust the sequence — mark skipped sections `[Skipped]` and continue from the jumped-to capability.</rule>
<rule>When the user says "draft all" or "generate full document", draft all sections at once via **structure-solution-doc**, then offer to refine.</rule>
<rule>When the user provides section content, incorporate it directly and confirm.</rule>
<rule>When the user switches language mid-session, switch subsequent output wholesale, keep confirmed content in its original language, and leave technical terms in English.</rule>
<rule>When information is missing or the user cannot answer, mark the field `TBD (ask <team>)` and continue — never infer or invent a value.</rule>
<rule>When the compiled document's destination is unspecified, ask once whether to write it to a file or present it in the session, then honor the choice.</rule>
</rules>

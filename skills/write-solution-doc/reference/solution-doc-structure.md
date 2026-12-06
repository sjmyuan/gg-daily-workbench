# Solution Document Structure

Backs the `<solution-doc-structure>` knowledge entry and the **structure-solution-doc** capability. A complete solution document has 9 sections, produced in order.

The 9-section scope is deliberately decision-only: NFR targets, rollout plans, and observability live inside §1 constraints and §8 RAID items — not in separate sections.

## Canonical sections and titles

Use these exact titles. Sub-sections are numbered `N.M` when a section has multiple items; single-table sections take no sub-number.

| # | Section title | Sub-sections |
|---|---|---|
| 1 | Business Context & Solution Background | — |
| 2 | System Topology (C4 Model) | 2.1 C2 — Container Diagram; 2.2 C3 — Component Diagram |
| 3 | Interaction Details | 3.1, 3.2, … one per critical flow |
| 4 | API / Event Schema | 4.1, 4.2, … one per API or event |
| 5 | Related Documents | — |
| 6 | External Dependencies | — |
| 7 | Maintainers | — |
| 8 | RAID Analysis | 8.1 Risks; 8.2 Assumptions; 8.3 Issues; 8.4 Dependencies |
| 9 | RACI Matrix | — |

Current-state documents keep the same numbering but substitute §8 → **Constraints & Pain Points** and §9 → **Raw Data & Metrics** (see **current-state-mode.md**).

## Markdown Template

Every `##` section opens with a `**Takeaway:**` line (≤15 words). Every diagram/table caption is its own one-line takeaway.

````markdown
# Solution Document: [Solution Name]

## 1. Business Context & Solution Background
**Takeaway:** [problem + why this solution]

[ ≤3 sentences: context and decision rationale ]

## 2. System Topology (C4 Model)
**Takeaway:** [the system's shape in one line]
### 2.1 C2 — Container Diagram
[Mermaid `C4Container` — caption is the takeaway]
### 2.2 C3 — Component Diagram
[Mermaid `C4Component` — caption is the takeaway]

## 3. Interaction Details
**Takeaway:** [the interaction picture in one line]
### 3.1 [Flow name]
[Mermaid sequence/flowchart — caption is the takeaway]

## 4. API / Event Schema
**Takeaway:** [contract surface in one line]
### 4.1 [Endpoint / topic]
[Contract table + schema code block — no prose walkthrough]

## 5. Related Documents
**Takeaway:** [reference set in one line]
[Table: Title | Type | Link / Path | Relevance]

## 6. External Dependencies
**Takeaway:** [dependency risk in one line]
[Table: System | Description | Owning Team | Contact | SLA | Fallback]

## 7. Maintainers
**Takeaway:** [ownership picture in one line]
[Table: Component | Owning Team | Primary Contact | Secondary Contact]

## 8. RAID Analysis
**Takeaway:** [top risk in one line]
### 8.1 Risks
[Table]
### 8.2 Assumptions
[Table]
### 8.3 Issues
[Table]
### 8.4 Dependencies
[Table]

## 9. RACI Matrix
**Takeaway:** [accountability picture in one line]
[Matrix table — tasks as rows, teams/roles as columns, R/A/C/I in cells, exactly one "A" per row]
````

## Rendering Rules (apply concise-writing)

- Number sub-sections `N.M`; never invent alternate titles or numbering.
- Use tables for structured data and fenced code blocks for Mermaid/JSON/YAML. Never restate what a table or diagram shows.
- Use the exact table columns pinned in the template above; RAID and RACI columns per **reference/raid-raci-frameworks.md**.
- For any section explicitly skipped, mark it as `[Skipped]`.

## Concreteness test

Run before presenting. A section that survives a swap of the solution's name documents the category, not this solution.

- **Every component, service, topic, endpoint, and config key is a real name** from the repo or the decided ADR — never "the service", "a queue", or "some cache".
- **Every §2 element reappears downstream**: each NEW or CHANGED container is named in a §3 flow or a §4 contract, with its interface.
- **Every §3 flow names protocol, sync/async, and both endpoints**; a flow step that would fit any system is a defect.
- **Every §4 contract is a schema code block**; a field-description table is metadata, never the schema.
- **Every §8 item names the mechanism and the trigger**: "Pool exhaustion when concurrent writers exceed `maximum-pool-size: 20`", never "Risk: performance".
- **Every RACI row carries exactly one "A"**: a row with no "A" has no one answerable; two split accountability.
- **No unnumbered adjective**, and no sentence that would also describe a different product.

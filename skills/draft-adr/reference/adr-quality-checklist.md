# ADR Quality Checklist

Loaded by **compile-adr** step 7 after `scripts/check_adr.py` passes — labels, marks, statuses, and plan rows are machine-checked there. These are the judgment items the script cannot grade; fix the ADR, never the checklist.

## Decision

- [ ] Problem statement is clear, scoped, unambiguous, ≤3 sentences in SCQA order, ending at the question
- [ ] Context and Problem Statement names no option, verdict, or outcome; the answer appears only in `## Decision Outcome`
- [ ] Every driver has a metric, a threshold, and a measurement, tagged `HC n` / `SP n`
- [ ] Hard constraints and soft preferences are separated
- [ ] The chosen option's justification names the drivers it wins on
- [ ] No chosen option rests on a driver that never received a measured value

- [ ] The record's tier matches its blast radius — light carries no Tech Details and no Implementation Plan; heavy carries both
- [ ] `**Revisit when:**` names the driver change that reopens this decision
- [ ] A superseding record links the old one both ways; the superseded record keeps its history

## Options

- [ ] At least 2 distinct mechanisms were evaluated; near-duplicates merged or parked
- [ ] Every option card has Verdict, What it is, How it works, Driver impact, Concerns, Pros, and Cons
- [ ] "How it works" is an ordered flow a reader can follow without reading the source code
- [ ] Every option card's Driver impact lists every driver, with the evidence and confidence
- [ ] Every quantitative claim carries a number and its evidence reference
- [ ] Every pro and con names the driver it moves
- [ ] Drivers knocked out by a hard constraint say which constraint, on the option's own row

## Concreteness

- [ ] Every "What it is" and "How it works" names repo symbols or named technologies; swapping in a competitor's name does not leave a true sentence
- [ ] Every flow step names the symbol it enters and the symbol it leaves
- [ ] No unnumbered adjective ("scalable", "simple", "robust") survives
- [ ] Every change carries a diff of real code — no `...`, placeholder, or prose inside a fence
- [ ] Every `-` line exists at its `file:line`; every `+` line is code, not a comment about code
- [ ] New files and config/DDL changes carry diffs too; a new file gets an added-only diff
- [ ] A change with no read code is `unverified` with the check that closes it — never a fabricated diff
- [ ] No guard, retry, timeout, or validation enters a diff without a driver or a failure the option introduces

## Diagrams

- [ ] Every topology-changing option has its own target-state diagram; a substitute carries the shared topology's `Δ`, never a copied diagram
- [ ] The context diagram names volumes, protocols, and external systems
- [ ] Every diagram satisfies **reference/diagram-contract.md**
- [ ] No diagram only re-encodes a table or list already in the ADR
- [ ] Every Mermaid block validates with 0 errors via `draw-mermaid-diagrams`
- [ ] No diagram contradicts a driver, a verdict, or the chosen option

## Implementability

- [ ] The chosen option has an ordered `## Implementation Plan` with change IDs
- [ ] Every change names `file:line` + symbol, its real diff, and its confidence
- [ ] New files, config keys, dependencies, and data migration are listed
- [ ] An engineer who did not join the session can start at `C1` without asking a question

## Prose

- [ ] A bolded one-line takeaway opens every section
- [ ] No sentence exceeds 20 words; no banned phrases
- [ ] Detail sits in carriers — tables, numbered flows, diagrams, diffs — not in prose
- [ ] Single source of truth: no fact restated across sections, tables, diagrams, or diffs
- [ ] Captions carry the takeaway; prose does not restate them
- [ ] Metadata (title, owners, status) is populated
- [ ] Delete-by-default pass run on prose only (~20% cut); carriers left intact

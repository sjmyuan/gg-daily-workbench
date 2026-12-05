# ADR Template

When producing the final ADR document, use the exact structure below. Wrap placeholders in `{{ }}` and fill them in based on the discussion with the user. Apply **reference/writing-style.md** — BLUF takeaway under every heading, prose capped, detail carried by tables, diagrams, and diffs. Every diagram satisfies **reference/diagram-contract.md**. For a reversible two-way-door decision, apply the **Light variant** section at the end of this file instead of the full structure.

````markdown
# {{YYYY-MM-DD}}-{{TITLE}}

* Status: {{STATUS:draft | adopt | declined | superseded}}
* Area: {{AREA}} <!-- optional; required for spike ADRs, matching scope.md -->
* Owners: [ Who started and drives the ADR ]
* Consultees: [ optional — who was consulted ]
* Supersedes: {{ADR-REF}} <!-- optional: the record this one replaces -->
* Superseded by: {{ADR-REF}} <!-- optional: set on the replaced record, never rewrite it -->
* Date: {{DATE}}

## Context and Problem Statement

**Problem:** [ one-line takeaway — the question this ADR answers, stated without its outcome — ≤15 words ]

[ ≤3 sentences, SCQA up to the Question: Situation → Complication → Question. Stop at the question — no chosen option, verdict, or result here; the answer belongs only to `## Decision Outcome`. Never lead with background. ]

![Context diagram: system(s) in scope, actors, volumes, and external dependencies]({{DIAGRAM:context}}) <!-- embed the define-problem context view plus any zoom-in; C4 Models: https://c4model.com -->

## Decision Outcome

**Chosen:** "[ Option N: <name> ]" — [ 1-sentence justification tied to specific drivers, e.g. "meets `HC 1` (ACID); best on `SP 2` & team expertise" ].
**Start here:** [ `C1` — the first change in the Implementation Plan, for the reader who came to implement ]
**Revisit when:** [ the driver change that reopens this decision, e.g. "volume > 10× today" ]

![C4/flowchart: target state with the chosen option integrated into the context]({{DIAGRAM:solution}})

## Consequences

[ 1-line trade-off takeaway, e.g. "**Trade-off:** self-managed ops for lower cost." ]

### Positive Consequences <!-- optional -->

* [ one claim per bullet, ≤10 words, no justification ]

### Risks <!-- optional -->

* [ one claim per bullet, ≤10 words ]

### Dissent <!-- optional -->

* [ who — objection, and why it was overridden ]

### Security

* [ one claim per bullet, ≤10 words ]

## Decision Drivers

* `HC 1` [ driver — metric, threshold, and measurement. One fact per bullet; ≤6 drivers ]
* `SP 1` [ driver — metric, threshold, and measurement ]

## Considered Options

Label each option per the skill's `<option-labeling>` entry; reuse the exact label everywhere below — `scripts/check_adr.py` enforces it.

* Option 1: <name>
* Option 2: <name>

![Option comparison matrix: drivers × options with knock-out highlights]({{DIAGRAM:comparison-matrix}}) <!-- optional: omit when the table below carries the numbers -->

| Driver | Option 1: <name> | Option 2: <name> |
|---|---|---|
| `HC 1` <driver + threshold> | ✅ [ measured value ] — [ evidence ] | ❌ [ measured value ] — [ evidence ] |
| `SP 1` <driver + threshold> | ⚠️ [ measured value ] — [ evidence ] | ✅ [ measured value ] — [ evidence ] |

## Evaluation of the Options <!-- required -->

Repeat the block below once per option, in `Option N` order.

### Option N: <name>

#### Verdict

[ one line: recommended / dropped + which driver decides — ≤15 words ]

#### What it is

[ 1–2 sentences — the runtime shape: components, data store, protocol, deployment unit. Name this repo's classes, tables, topics, and deployment units; a sentence that would also fit a competitor is a defect ]

#### How it works

1. [ real symbol → real symbol, naming the protocol and the element it creates, e.g. `processPayment` → `kafkaTemplate.send("payment-commands", …)` ]
2. [ next step of the flow ]
3. ...  <!-- 3–7 steps: the flow, not prose; every step names a symbol, never "the service" -->

#### Driver impact

| Driver | Mark | Measured value | Evidence | Confidence |
|---|---|---|---|---|
| `HC 1` <driver> | ✅ / ⚠️ / ❌ | [ number ] | [ link or `file:line` ] | verified / inferred / unverified |

Mark rule: ✅ meets the threshold with ≥10% headroom; ⚠️ meets it with <10% headroom, or rests on an `unverified` number; ❌ misses it. Thresholds come from the user-confirmed driver, never the option author.

#### Concerns

| Concern | This option |
|---|---|
| New infrastructure | [ what must be provisioned ] |
| Interfaces touched | [ endpoint, event, queue + payload shape ] |
| Data and consistency | [ store, transaction scope, read model ] |
| Failure behaviour | [ the failure or timeout this option introduces; `none new` when it introduces none ] |
| Operational load | [ who runs it, alerts, on-call impact ] |
| Cost model | [ number + unit ] |
| Migration cost | [ steps, downtime, reversible? ] |

#### Pros and Cons

| Driver | Mark | Mechanism in this repo | Failure or limit it introduces | Evidence |
|---|---|---|---|---|
| `SP 1` <driver> | ✅ / ⚠️ / ❌ | [ repo symbol or named tech + the number it moves ] | [ threshold or condition under which it breaks; `none` only if verified ] | [ `file:line`, benchmark, or link ] |

Each row is one fact: name the driver it moves and the mechanism that moves it. A row that reads true for a competitor is a defect.

#### Tech Details <!-- heavy tier; include for every option whose code is accessible -->

[ Target-state view per **reference/diagram-contract.md** — its own C4 delta (NEW / CHANGED / REMOVED) + failure-path sequence, the shared topology's `Δ` strip for a substitute, or `none new` ]

**Code changes** — one entry per change, using the IDs the Implementation Plan orders:

1. **`C1` — `file:line` symbol** (confidence: verified / inferred / unverified)
   - Current: [ the real lines at that location ]
   - Diff: [ the real lines, as a git-style diff — contract and rejected forms: **reference/option-tech-details-guide.md**; never a summary, placeholder, `...`, or English sentence inside the fence ]
   - How: [ 1–2 sentence instruction to make the change ]

## Implementation Plan

<!-- Heavy tier only. The change set and its order; step-level TDD planning belongs to the delivery plan. -->

**Order:** [ `C1` → `C2` → `C3`; the safe stop point, e.g. "safe to stop after C2" ].

**Prerequisites:** [ infrastructure provisioned, config keys set, feature flag created, migration applied ]

| ID | Change | Location | Depends on | Verify | Rollback |
|---|---|---|---|---|---|
| `C1` | [ what changes ] | `file:line` symbol | — | [ command or assertion that proves it ] | [ revert or flag-off step ] |
| `C2` | [ what changes ] | `file:line` symbol | `C1` | [ command or assertion ] | [ revert step ] |

**New files:** [ name — purpose; its content appears as an added-only diff under its `C` id ]

## References <!-- optional -->
````

## Light variant (two-way doors)

For a reversible, low-blast-radius decision, keep every section above except: no `#### Tech Details` in any option card, and no `## Implementation Plan`. Everything else stays — drivers, matrix, Verdict / What it is / How it works / Driver impact, Consequences with `**Revisit when:**`: a light record still shows its work; it skips only the change set.

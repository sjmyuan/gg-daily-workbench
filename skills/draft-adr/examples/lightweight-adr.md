# Example: Lightweight ADR — JSON-Logging Library (light tier)

**Scenario**: The user wants a decision recorded quickly for a reversible choice. Demonstrates the tier triage in **define-problem**, the status-quo baseline, the `SP` tie-break, and the light compile — no **detail-options-tech**, no Implementation Plan.

---

## Capability: define-problem

**User input**:
> We keep arguing about whether to use logback's JSON encoder or switch to logstash-logback-encoder for our order service. Can you just record the decision? It's not a big deal either way.

**Agent output**:
> **Problem Statement**: Choose the JSON encoder for the order service's structured logs.
>
> Does this accurately capture the problem?

**User confirms**: Yes.

**Agent output**:
> Triage: this is a **two-way door** — single service, drop-in encoder swap, rollback is a revert of one dependency and one config block. I'll draft the **light tier**: drivers, options, evaluation, consequences — no per-option diffs or implementation plan. OK?

**User confirms**: Light tier is right.

---

## Capability: define-decision-drivers

**Agent output**:

| Tag | Driver | Threshold | Measured by |
|---|---|---|---|
| `HC 1` Log volume fit | 100% of fields map to JSON without custom code | Encoder doc check |
| `SP 1` Zero migration cost | Same `logback.xml` skeleton works | Config diff dry-run |
| `SP 2` Stack-trace fidelity | Stacks render as structured arrays, verified | 10-sample test run |

> Reorder or adjust?

**User confirms**: Order is fine — `SP 1` beats `SP 2`; we're mid-migration and config churn hurts most.

---

## Capability: define-considered-options

**Agent output**:
> Three options, including the baseline:
>
> * Option 1: logback built-in JsonEncoder — status quo
> * Option 2: logstash-logback-encoder — drop-in dependency swap
> * Option 3: Custom layout subclass — own the mapping code

**User confirms**: Those three.

---

## Capability: evaluate-options

*(Each option evaluated against the three drivers; no tech details — light tier.)*

| Driver | Option 1: logback built-in JsonEncoder | Option 2: logstash-logback-encoder | Option 3: Custom layout subclass |
|---|---|---|---|
| `HC 1` Log volume fit | ⚠️ custom converters per field | ✅ 100% out of the box | ✅ by construction |
| `SP 1` Zero migration cost | ✅ nothing changes | ⚠️ one dependency + config block | ❌ layout rewrite |
| `SP 2` Stack-trace fidelity | ⚠️ flat text | ✅ structured arrays | ⚠️ hand-rolled |

> Option 3 is out on `SP 1`. Options 1 and 2 split on soft preferences — you ranked `SP 1` first, but Option 1 keeps failing `HC 1`'s no-custom-code threshold while Option 2 clears it with a one-time block swap. Recommendation: **Option 2** — the deciding fact is `HC 1`, and `SP 1`'s cost is one-time.

**User confirms**: Option 2.

---

## Capability: compile-adr

**Agent output**:
> Metadata: title, owners, status?

**User input**:
> "JSON Logging for the Order Service"; Priya; draft — I'll take it to the team.

**Agent runs `python3 scripts/check_adr.py adr.md` (0 findings), then loads reference/adr-quality-checklist.md and passes the judgment items.**

**Agent output** (light variant — no `#### Tech Details`, no `## Implementation Plan`; option cards abridged to Verdict here — the light variant keeps What it is / How it works / Driver impact per **reference/adr-template.md**):

```markdown
# 2026-12-05-JSON-Logging-for-Order-Service

* Status: draft
* Owners: Priya
* Consultees: order-service team
* Date: 2026-12-05

## Context and Problem Statement

**Problem:** Which JSON encoder serves the order service's structured logs?

The order service ships structured logs through logback's built-in encoder, but every non-standard field needs a custom converter. Which encoder fits our log volume without custom code? (Context diagram omitted in this abridged demo; the real record embeds the C4 context view.)

## Decision Outcome

**Chosen:** "Option 2: logstash-logback-encoder" — clears `HC 1` out of the box; `SP 1` costs one dependency and one config block.
**Revisit when:** a log-forwarding change makes stack-trace structure (`SP 2`) the binding driver — the trade flips.

## Consequences

**Trade-off:** one-time config churn for zero custom converter code.

### Risks

* One more dependency to keep patched

## Decision Drivers

* `HC 1` Log volume fit — 100% of fields map without custom code
* `SP 1` Zero migration cost — same `logback.xml` skeleton
* `SP 2` Stack-trace fidelity — structured arrays, verified

## Considered Options

* Option 1: logback built-in JsonEncoder
* Option 2: logstash-logback-encoder
* Option 3: Custom layout subclass

| Driver | Option 1: logback built-in JsonEncoder | Option 2: logstash-logback-encoder | Option 3: Custom layout subclass |
|---|---|---|---|
| `HC 1` Log volume fit | ⚠️ custom converters per field | ✅ 100% out of the box | ✅ by construction |
| `SP 1` Zero migration cost | ✅ nothing changes | ⚠️ one dependency + config block | ❌ layout rewrite |
| `SP 2` Stack-trace fidelity | ⚠️ flat text | ✅ structured arrays | ⚠️ hand-rolled |

## Evaluation of the Options

### Option 1: logback built-in JsonEncoder

#### Verdict

Dropped — `HC 1` fails: custom converters per field.

### Option 2: logstash-logback-encoder

#### Verdict

Chosen — clears `HC 1`; `SP 1` cost is one-time.

### Option 3: Custom layout subclass

#### Verdict

Dropped — `SP 1` fails: layout rewrite mid-migration.
```

> The full record lives in `docs/decisions/`. Would you like to adjust any section before saving?

# Plan Prerequisites

Used by **plan-prerequisites**, **plan-feature-implementation**, **plan-bug-fix**,
and **plan-refactor**.

Every plan opens with a **Prepare Environment** step (Step 1): it leaves the tree ready and the
baseline resolved. Cheap checks run every round; the gate suite runs once per baseline key per feature lineage and is inherited afterwards. Under `Mode: delivery`, the brief carries the branch, base, gate commands, and the
epic's baseline receipt when one exists; a missing one returns `NEEDS_CONTEXT` instead of asking.

| Check | When | Not ready → |
|---|---|---|
| Feature branch exists, based on the correct base, named per the **repo's branch convention** (detect from branches / git config / team docs, or ask — never assume a prefix) | every round | Ask for the branch name and base; create the branch in Step 1 |
| No uncommitted changes overlapping the plan's work | every round | Ask before proceeding; leave unrelated changes untouched |
| Dependencies and toolchain resolve for the plan's commands | every round | Stop and raise: request install or confirmation |
| Gate commands identified from repo evidence (`build` / `test` / `lint-type`) | every round | Ask; never invent or narrow a command |
| Baseline proven for this key — `green`, or `red` with named failures | only when no valid receipt | Adopt the receipt; else run the commands once and record one |

**Baseline receipt** — one plan-header line: `**Baseline**: green @ <base sha> — <gate set> — proven <date>`, or `red — <command>: <named failures>`.
A round that adopts it writes `green @ <sha> (inherited from <plan path | epic index repo row>)`.
The receipt is reusable only while all four keys hold: repo + module set, base sha, gate command set, dependency/toolchain state.
Execution fills a `pending` receipt after the proof — one header line, never a step — so the next round inherits a live key.

Re-prove when any holds:
- the base sha, the gate command set, or the dependency manifest/lock or toolchain changed since the proven base;
- the branch was recreated or rebased onto a new base;
- the work moves to a different repository.

An earlier round that failed or was blocked does not invalidate the receipt — the base tree is unchanged.

A green receipt is inherited as-is. A red receipt is re-triaged against the current goal before adoption; when the triage cannot name every failure goal-irrelevant, re-prove.

Amendments and reworks never add a numbered Prepare Environment step: they inherit the receipt and re-check only branch and dependency state.
A rework whose key changed proves the baseline through **execute-plan**'s pre-step check and records the receipt in its own header — never as a new step.
A post-merge rework never re-runs the base suite when the key still holds.

The planner never runs the gate commands at plan time: it writes the receipt it can inherit, or `pending — Step 1 proves it`.
A red baseline at Step 1 is triaged per **exit-gate**.
Unrelated dirt and unrelated failures are noted, not blocking; never stash, revert, or commit the user's unrelated changes.
An unnamed red baseline does not pass — it silently disables the gate.

The branch, base, gate commands, and baseline receipt live in the plan header so **export-plan** persists them to `plan.md`; `index.md` mirrors the branch as cell state.

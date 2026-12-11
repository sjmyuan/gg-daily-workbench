# Exit Gate

Every plan ships a green-only **exit gate**: recorded commands, a baseline receipt, one final step,
and a receipt. The plan is the contract — the gate is never the executor's discretion.
Execution keeps its own copy in execute-plan's **run-validation-checkpoints**; rule changes sync both (pair inventory: **reference/mirror-pairs.md**).
Under `Mode: delivery`, every "ask the user" below returns as `NEEDS_CONTEXT` instead — the planner never blocks on the user.

## 1. Gate commands (plan time)

Discover the commands from repo evidence; never invent them and never accept "run the tests".

| Evidence | Example |
|---|---|
| CI config | `.github/workflows/*.yml` `run:` steps |
| Build or task file | `Makefile`, `pom.xml`, `build.gradle`, `package.json` scripts, `pyproject.toml` |
| Contributor docs | `CONTRIBUTING.md`, README build section |
| Repo scripts | `scripts/ci/*.sh`, `tox.ini`, `justfile` |

Record one header line: `**Gate**: build=<cmd> · test=<cmd> · lint-type=<cmd>`, each with its
`file:line`. Monorepos list one row per module or package — every row must pass.
An optional `bench=` (or `audit=`) slot appears only when the request names performance (or
security) as a goal, under the same evidence and baseline rules. A slot the request does not
name is speculative hardening.

**All gate commands run locally in the worktree.** The gate never polls, waits for, or delegates
to a remote pipeline; a CI config is read only to discover the canonical command.

No evidence found → ask the user. A guessed command is a gate that fails for the wrong reason.

## 2. Baseline and its receipt (Step 1)

Run those exact commands on the base commit **once per baseline key** — repo/module set, base sha,
gate command set, dependency/toolchain state — and record the receipt per **plan-prerequisites**.
A later round in the same lineage — plan, amendment, or rework — adopts it while all four keys hold;
a changed key, or no receipt in hand, re-proves it. The planner writes the receipt it can inherit, or
`**Baseline**: pending — Step 1 proves it`; it never runs the suite at plan time. Execution fills a
pending receipt after the proof — one header line, never a step.

| Baseline | Action |
|---|---|
| `green` | Proceed; later rounds inherit the receipt |
| `red` — tooling missing | Stop and ask: install or provision |
| `red` — pre-existing failures | **Goal triage**: the goal is the plan title's outcome plus `context.md` `## Done means` — read both before judging. Failures the plan's work cannot mask — outside **May change**'s behavior and every done-means surface — become a **recorded exclusion** naming each (`Excluded (goal-irrelevant): <failures>`), reported in the next update; any other failure still takes a **Restore baseline** step or a user-ratified exclusion |
| `red` — unknown cause | Stop and ask |

Rule: `baseline: green` or `baseline: red — <command>: <named failures>`. A gate that cannot be
green at the base is not a gate; it is a step that will be skipped. A receipt whose key no longer
holds is stale — re-prove it, never cite it.

Unrelated failures outside the gate commands stay noted, not blocking — but they never shrink the
gate's scope.

A recorded goal-irrelevant exclusion rides into the gate step's `Validation` — `all green except <named failures>` — and is **not a waiver**: no ratification, no narrowed commands, and it is void the moment a named failure touches the plan's work.

## 3. The Exit Gate step

Last step in `## Steps`, after cleanup:

```markdown
### Step N: Exit gate ⏳
**Objective**: Prove the build, full suite, and static checks are green.
**Files**: none
**Source**: no-op · n/a · n/a
**Implementation**: Adopt a same-tree full-gate receipt when one exists; otherwise run every gate command on the final tree; repair reds in place.
**Validation**: `<build>` && `<test>` && `<lint-type>` — all exit 0, zero failures.
**Status**: ⏳ Pending
```

- Red → repair (maximum 2 attempts) → still red: `❌` or `🚫` and ask the user. Never `✅`.
- A repair commits as a follow-up bound to the failing step, recorded in that step's `Status` line; the gate step itself stays `no-op` and never commits.
- A red allows exactly one verbatim re-run, both results recorded. One-red-one-green is still red — a flaky exclusion goes through the waiver, never a silent rerun.
- `✅` requires a receipt in the `Status` line: command, exit code, counts
  (`build=0 · test=412 passed, 0 failed · lint=0`).
- Placement is last. Any later change invalidates the receipt — re-run the gate. An amendment inserts before it; the gate never moves.

**Same-tree adoption** — a full-gate run an earlier step already made may stand as the gate's receipt only when all hold:

- every command in `Gate` ran, full scope — never a subset;
- the command set matches `Gate`;
- the tree is unchanged since that run — same `HEAD^{tree}`, no tracked modification, no later repair or edit. A commit that only records the validated tree is not a change.

The gate's `Status` then records `adopted from Step N — <command>: <exit code, counts> @ tree <sha>`; otherwise the gate runs every command itself. Adoption is a receipt, never a waiver: a changed tree, command, or scope re-runs the gate.

## 4. No narrowing

Forbidden in the `Gate` line and in the gate step's `Validation`:

| Phrase | Why it fails |
|---|---|
| "affected tests only", "subset", "smoke" | Misses cross-module compile and contract breaks |
| "if available", "optional", "when practical" | Makes the gate droppable at run time |
| "or one consolidated gate" as a choice | A planning-time option becomes a run-time skip |
| "CI will catch it" | The gate is local and blocking; a pipeline runs later and never proves this plan |
| "Only CI can run it" | Run the same command locally; a gate that cannot run locally is not a gate |

The gate is one scope: full build, full suite, static checks. The cost is paid once, at the end — a
full-gate run on the same tree is adopted, never repeated.

## 5. TDD interaction

RED steps are supposed to fail. Only two things must be green: a step's post-implementation
`Validation`, and the Exit Gate. Never weaken the gate to accommodate a failing step — a red at the
gate means the work is not done, whatever the earlier steps claim.
TDD proves the unit; the gate proves the tree. A green step is not a green repository — cross-module compile, untouched tests, and static checks are the gate's own.

## 6. Waiver

The only escape, and only with the user:

```markdown
**Gate waiver**: <scope> — <excluded command and named failures> — ratified by <user> on <date>
```

- Scope-named and item-named. Blanket waivers ("the suite is flaky") are rejected.
- An agent-written waiver without user ratification is a plan-quality failure, not a waiver.
- Surface the waiver in the `context.md` `## Execution` handoff and the delivery index cell.

## 7. Rationalizations to reject

| Excuse | Reality |
|---|---|
| "Too small to need a build" | Small edits break compilation in other modules |
| "The suite is slow" | Pay it once; a red merge costs more |
| "Only config and docs changed" | Config breaks startup — waive it explicitly if truly inert |
| "The failures are unrelated" | Name them and goal-triage: a recorded exclusion only when the goal cannot mask them — else ratify or fix |
| "It was green before my last edit" | The exit gate proves the final tree; a baseline receipt never substitutes for it |
| "The last step already ran the suite" | Adopt only on the same tree, same commands, full scope; any later change re-runs it |
| "We proved the baseline last round" | Cite the receipt and its key; a changed key re-proves it — a stale receipt is not a pass |
| "The test is flaky" | One verbatim re-run, both results recorded; still red is red — exclusion via waiver |
| "CI is the real gate" | The gate is local and blocking; CI runs later and never substitutes for it |

## 8. Checklist

- [ ] `Gate` line present, evidence-backed, one row per module
- [ ] Baseline receipt present — proven or inherited — with a key that still holds; a red baseline resolved by a step, a ratified exclusion, or a recorded goal-irrelevant exclusion naming each failure
- [ ] Exit Gate is the final step, with a pass rule and a receipt requirement
- [ ] A same-tree adoption, if used, names the step, the tree, and the full command set
- [ ] Every gate command runs locally; no remote pipeline status is required or awaited
- [ ] No forbidden narrowing phrase anywhere in the gate
- [ ] Optional `bench=`/`audit=` slot, if any, names a goal the request named
- [ ] Waiver, if any, is scope-named, item-named, dated, and user-ratified

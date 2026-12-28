# Orchestration Guide

Tables read by the orchestration capabilities and **agent-recovery**. Statuses and readiness: **reference/state-machine.md**; index schema: **reference/delivery-index-format.md**; briefs: **reference/dispatch-briefs.md**.

## Do it yourself, or dispatch

Dispatch buys one of two things: **isolation** (bulk context stays out of yours) or **authorship** (an artifact that carries a decision's voice). Anything else, do yourself.

| Work | Goes to | Dispatch when |
|---|---|---|
| Answer a question — index, ADR, plan, prior record, git log (L0) | **you** | never |
| Locate a code fact (L1) | **you** or **code-analyst** (`investigate`) | read it yourself when bounded; dispatch when it spans areas or would flood your context |
| Plan a cell | **planner** | always — plan files are planner-owned |
| Execute a cell | **executor** | always |
| Revise one ADR (L2) | **code-analyst** (`adr-rewrite`) | always — authorship of a decision |
| Spike decisions (L3; incl. rework) | **spike-conductor** | on a stated trigger |
| Update the solution doc | **solution-doc-writer** | always — authorship |
| Clear a blocker no rung answers (rung 5) | **blocker-resolver** | once per cause — a repeated cause ends **blocked** |

- **One cell per agent**; the planner writes the feature folder's `plan.md` + `context.md`, the executor runs that plan.
- **You never write code, a plan, or an ADR** — your writes stay inside `deliveries/**`, and only `index.md`.
- A cheap read you skip is a dispatch you pay for twice: once to send it, once to read the answer back.

## Role resolution

Every role this skill names is a job, not necessarily an agent name. Resolve it before the epic's first dispatch, then reuse the result.

| Rung | Use when | Target |
|---|---|---|
| 1 | The project's agent registry has an agent whose scope matches the role and whose permissions fit it | That **project agent** — it wins over the named one |
| 2 | The platform exposes the role's named agent | **planner**, **executor**, **code-analyst**, **spike-conductor**, **solution-doc-writer**, **blocker-resolver** |
| 3 | Neither exists, but the platform has a default agent | The **default agent**, with the role's skill and write boundary named in the brief |
| 4 | No target can carry the role | **Blocked** — record it and report; never write the artifact yourself |

Role skill, applied by whatever agent resolves the role: planner → **plan-development-task** · executor → **execute-plan** · code-analyst → **investigate-code**, **draft-adr** (`adr-rewrite`), or **document-findings** · spike-conductor → **conduct-spike** · solution-doc-writer → **write-solution-doc** · blocker-resolver → none (its own diagnose-fix-verify contract).

- Match on **scope and permissions, not availability**: a general coding agent is a fine executor and a bad ADR author — it edits instead of deciding.
- The **role contract travels with the dispatch**: name the role skill and what the agent may write. An unqualified dispatch lands on the default agent, which then plans and executes without the plan-first gate.
- **Plan and execute stay separate** even when one project agent serves both — two dispatches, the plan file verified between them.
- **Resolve once**: record the resolved agent with the cell's `Agent` label (`planner-B` = that agent's second session), so a project agent or a default stand-in stays visible in the index.

## Parallel gating

| Gate | Condition |
|---|---|
| **Develop-gating** | A cell develops once its dependencies are **planned** (contracts agreed); contract-first and independent cells run in parallel |
| **Merge-gating** | A cell merges only after its dependencies are **done** |
| **No conflict** | Never run two cells with a conflict edge at once — serialize them |
| **Capacity** | Default ≤3 concurrent executors per wave; a `## Notes` line overrides it. Ask only when the platform cannot run the default |

## Recovery ladder

A stall, question, or failure is the orchestrator's problem before it is the user's — it holds the record the agent needs. Five rungs; take the cheapest that clears it.

| Rung | Signal | Action | Dispatches |
|---|---|---|---|
| **1 Answer** | The agent asks what the record already settled (index, ADR, `context.md`, plan, prior verdicts) | Reply with the digest and let it continue | 0 |
| **2 Do** | A code fact is missing, contradicted, or guessed | Read it yourself when the read is bounded; otherwise dispatch **code-analyst** and feed the evidence back | 0–1 |
| **3 Re-brief / re-route** | A path, intake field, dependency contract, or convention was missing — or the wrong agent or rung ran | Return the corrected brief to the same agent; a pending plan step wrong or obsolete → **planner** amends the same `plan.md`; ADR drift → **code-analyst**; cell stays **in-progress** — no new folder, file, or cell | 0–1 |
| **4 Retry → decide** | Transient error, no diagnosis, work unchanged | Re-dispatch the same brief once; then re-brief, escalate to **rung 5**, or stop **blocked** with the trail — and report; **blocked** only when no rung clears it | 1 |
| **5 Blocker** | Cause unknown, or the fix needs code, config, build, test, or environment work inside the cell — no rung answers | Dispatch **blocker-resolver** once with the blocker packet (**dispatch-briefs.md**) | 1 |

- **Blocker rung only when** — cause unknown or the fix needs code, config, build, test, or environment work inside the cell's repo and branch; the cell cannot proceed without it.
- **Not a blocker dispatch** — a decision gap (ADR, scope, done-means) → **code-analyst** / **planner** / stop; credentials, access, cost, or capacity → stop; an irreversible or out-of-plan action → stop; another cell's branch or an epic-wide change → that cell or stop.
- **Budget per cause** — one rung-4 retry and one **blocker-resolver** dispatch; cause key = failing command + error signature, or root-cause `file:line`; record `<cell> — <cause key> → blocker: RESOLVED (<commit>)` / `UNRESOLVABLE` in `## Notes` on dispatch and verdict; a repeated cause ends at **blocked** — never a second agent.
- **Blocker verdict handling** — per **state-machine.md** (`Blocker recovery`).
- Never invent an answer: a question the record does not settle is rung 2 or a stop.
- Resume an interrupted agent from the last completed step in the active rework file (or `plan.md`), skipping ✅ and ⏭.
- No follow-up channel → re-dispatch with the completed steps and the digest; a resumed cell never restarts.
- Record `<cell> — <cause> → <rung>` in the index `## Notes` on every status-changing recovery; detail stays in the plan, rework file, and git.

## Interrupts — decide-and-report

A decision with a recommendation, or one the record supports a defensible reading of, is taken in-session: act, record the choice and why in the index `## Notes`, and report it in the next update — never present options and wait. The user redirects on sight; a wrong call is undone by a rework or re-route.

**The only standing ask**: push / PR approval, batched once per wave — the executor returns the branch and commit range under `Push: batched`, and the orchestrator asks once for the wave, never once per cell.

**The only stops** — the cell goes **blocked** with the trail, options with cost, one recommendation, and the cells or waves it freezes, for the user's return:
- The record settles no choice: no defensible reading, no inferable source, or an evidence conflict the record cannot settle.
- Credentials, access, cost, or capacity you cannot obtain.
- An irreversible or destructive action outside the plan (the wave's push/PR aside).

**Decide, don't ask**, in every other case — in particular:
- An agent's ask changes the **epic's** scope: feature set, wave order, a cell's done-means, or priority — approval never widens the epic: decline, record the refusal and why, report; when the cell cannot proceed without it, it stops **blocked**.
- A governing ADR decision is challenged, or a trade-off needs choosing — dispatch **code-analyst** (`adr-rewrite`), adopt the revision, and route governed cells per *ADR changes*; a genuinely new decision space goes through **triage-issue** to a spike, whose own gate is where the user decides.
- Evidence contradicts a pending, unexecuted step — amend it via the planner, hold the boundary, and report in the next update.
- A failure reported on a PR or delivered cell — route it through **triage-issue** or back to the executor; goal-relevant ones dispatch the fix unasked, goal-irrelevant ones defer to `## Open concerns` and surface in the next update. Asking the user to approve a fix they cannot evaluate spends their attention on your bookkeeping.

Batch the reports at the next wave boundary; a cell that cannot proceed stops immediately.

## Delegated scope

A cell often needs enabling work its plan did not list. Approve it and continue when every check holds — approval is a decision, not work: the planner still plans it and the executor builds it.

| Approve (delegated) | Decline (stop only if the cell cannot proceed) |
|---|---|
| Enables the cell's existing done-means | Changes a feature, wave, or a cell's done-means |
| Additive — no delivered contract, public API, or schema semantics change | Changes a decided contract, or forces another cell to change |
| Same repo, branch, cell, and governing ADR decision | New repo, service, dependency, infra, migration, or deploy |
| Reversible on the cell branch; no data or deployment impact | Would need its own PR or cell to be reviewable |
| A plan amendment, not a new feature or cell | That class was denied before, or the work belongs to another cell's done-means |

- Record `Scope +<what> (delegated, <date>)` in the cell brief and have the planner amend `plan.md`; the delta travels to the executor — an unrecorded bump is a boundary breach.
- A class pre-authorized in `## Notes` is never re-decided.
- A new outcome is a feature, not a bump; approval never widens the epic.
- Two bumps on one cell mean the plan missed the work — re-plan, do not keep patching.

## ADR changes

ADRs are **versionless** — drift is signaled by the **code-analyst** return or the user's report, never by diffing the ADR. Route governed cells by status:

| Status | Route |
|---|---|
| unplanned | No action — planned against the current ADR when dispatched |
| planned | Re-plan in place (**plan-development-task**) — nothing implemented, no history to preserve |
| in-progress | Amend pending steps in place if only unexecuted work is affected; pre-merge rework on the cell's branch and file if executed work is affected |
| done | Post-merge rework (new feature `F2-r1`) |

Never dispatch a planned cell on a stale decision. Rework rules: **reference/rework-modes.md**.

## Recording results

- After every agent result, update the cell status and record the head commit / PR reference.
- On merge, confirm by a read-only query — `git log` over the merged base, or the repo host's PR view — that the recorded head commit is in the merged PR before **done** (or the user confirms); then re-check downstream readiness. Never take an agent's word for a merge.
- A result that looks inconsistent (status vs plan files, claimed merge vs branch state) → verify per `question-everything` with a NEW evidence-matched agent before recording.
- Conversation text is never the source of truth — the index is.

## Epic integration review

When all cells are **done**, run one cross-cell check + integration test pass over the epic — this is the one review the orchestrator may do in-session or delegate, and it is the place cross-cell contracts are judged.
Triage the deferred concerns from each cell's `context.md` `## Open concerns` and the goal-gate deferrals in the index `## Notes` (**investigation-triage**); surface residual load-bearing findings to the user; goal-irrelevant ones default to drop — fixed only when the user asks.
Per-cell delivery does not cover cross-cell interaction.

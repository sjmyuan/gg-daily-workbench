# Example: One Orchestration Round with Parallel Agents

**Scenario**: The delivery index from **multi-repo-feature-decomposition** exists — 4 features, 3 waves, 5 cells, all **unplanned**. The user says: "Start delivering — dispatch agents."

**Applies**: **orchestrate-delivery** → **update-delivery-index**

## 1. Assess state

- **Wave 0**: `shared-contracts/F1` — ready (no deps, unplanned)
- **Wave 1**: `order-service/F2`, `api-gateway/F3` — wait for F1 (not yet ready)
- **Wave 2**: `order-service/F4`, `api-gateway/F4` — wait for F2 + F3

## 2. Dispatch — Phase 1 (planners only)

> **Roles resolved once**: planner → `planner`, executor → `executor`. No project agent matches these roles in this epic; one that did would win and carry the role skill in its brief.
> Labels like **Planner A** are sessions of the resolved agent, not separate agents.

- **Planner A** → plan `shared-contracts/F1` (plan-development-task)
  - Inventory first: the ask and its gate record, the F1 index row, the ADR already read at decompose time, the branch convention detected in `shared-contracts`, and the absolute epic path.
  - Brief (excerpts; contract in `reference/dispatch-briefs.md`):
    ```
    Cell: shared-contracts/F1 — wallet-contracts · repo shared-contracts · wave 0
    Plan location (path): /work/acme/deliveries/wallet-migration/shared-contracts/wallet-contracts/
    Governing ADR (path + digest): /work/acme/spikes/wallet-migration/adrs/adr-wallet-01-payment-failure-handling.md
      — decided: retries + idempotency keys at the client; contract-first, no server change
    Solution doc (path): /work/acme/spikes/wallet-migration/solution.md §2 System Topology · §3 Interaction Details (wallet section)
    Spike evidence (digest): evidence-wallet#c1 failure paths (PaymentOrchestrator.java:88),
      #c4 no circuit breaker — settled, do not re-investigate
    Intake record: type feature · expected behavior: shared DTOs + envelope · triggering input:
      consumer call sites in order-service · done criteria: solution §3 contract satisfied
    Branch convention (inline): <ticket>-<slug> in this repo · base: main
    Gating (inline): wave 1 cells wait on F1's contract; no conflict constraint
    Mode: delivery · Push: batched
    ```
  - The planner starts from the decided contract instead of re-reading the ADR, the evidence doc, and the repo.

> **Brief budget**: this is a delta over F1's index row. `plan.md`, `context.md`, the ADR, and the solution doc are opened by path — never restated in the brief.

> **Plan-first gate**: no executor may touch `F1` until Planner A's `plan.md` exists and passes **plan-intake-check**. The gate forbids the reverse order — never implement first and back-fill a plan.

## 3. Verify the plan intake + update index

- Planner A returns: `deliveries/wallet-migration/shared-contracts/wallet-contracts/plan.md` exists and passes **plan-intake-check** (six rows) → `F1` turns **planned**.

| Cell | Branch | PR | Commit | Status | Agent | Plan location |
|---|---|---|---|---|---|---|
| shared-contracts/F1 | 1234-f1-contracts | — | — | **planned** | planner-A | deliveries/wallet-migration/shared-contracts/wallet-contracts/ |

F2 and F3 become develop-ready (F1 planned; contract-first allows planning in parallel).

F1 is the first cell in `shared-contracts`, so the orchestrator appends that repo's conventions digest — `- shared-contracts — wallet DTOs + envelope schema · conventions: <ticket>-<slug> · base: main` — recorded once; every later brief for this repo reads the row and never re-detects.

## 4. Dispatch — Phase 2 (executors + planners, gated)

- **Executor A** → execute `shared-contracts/F1` (execute-plan) — plan file verified
- **Planner B** → plan `order-service/F2`
- **Planner C** → plan `api-gateway/F3`

> **Authorship rule in action**: when a plan or execution surfaces a solution-doc or ADR change, the orchestrator dispatches a **solution-doc-writer** / **code-analyst** — those artifacts carry a decision's voice, not a status edit.
> The orchestrator never writes them, and never writes code.

## 4b. Unblock without interrupting

| Signal from an agent | Rung | Orchestrator action |
|---|---|---|
| Executor A asks whether the envelope version may bump | **1 Answer** | Solution-doc §3 fixes the contract as additive; reply with the digest and let it continue — no re-plan, no user |
| Planner B searched the repo for F1's envelope contract surface | **3 Re-brief** | The brief omitted F1's dependency digest; send the contract surface and base ref back; Planner B keeps its drafted plan |
| Executor A cannot locate the envelope codegen entry point | **2 Do** | The orchestrator greps for it — one bounded read — and replies with `file:line`; Executor A resumes at the failed step. A repo-wide hunt would be dispatched instead |
| Executor A needs a serializer helper beside the planned DTOs | **Delegated** (not a rung) | Enabling, additive, same repo and ADR — approve; the planner amends `plan.md` and the delta joins the executor's brief |
| Planner C asks to fold the ledger migration into F3 | **Decide** | It widens F3's scope and agreed done means — decline with the reason, record it in `## Notes`, and report in the next update; only if F3 could not proceed without it would the cell stop **blocked** |
| Executor A reports `BLOCKED`: the pinned schema codegen CLI rejects the repo's runtime version | **5 Blocker** | Record the pre-dispatch head, then dispatch **blocker-resolver** once with the blocker packet — statement, reproduction, expected versus actual, attempts already tried, acceptance check, boundary, test command. A `RESOLVED` verdict whose commit sits above the recorded head inside the plan boundary, with the check passing, re-dispatches Executor A (brief carries root cause, files, commit, old→new head); an `UNRESOLVABLE` verdict routes by its cause first |
| Executor B reports `BLOCKED`, and blocker-resolver returns `UNRESOLVABLE`: the fix would change the agreed envelope contract | **Route, not stop** | The diagnosis is a decision gap → **handle-adr-change** reviews the governing ADR; only an access, cost, environment, or out-of-epic cause stops the cell **blocked** with the trail |

No rung restarted a cell or re-ran a completed step; the helper was recorded as `Scope +serializer helper (delegated)` and the scope ask was declined per the no-widening mandate — no user interrupt.
The blocker rung spent its one blocker-resolver dispatch: the resolver committed the fix, Executor A resumed, and `## Notes` recorded `F1 — codegen CLI runtime mismatch → blocker: RESOLVED (c1a2b3c)` — unconditional, since the cell stayed **in-progress**; the index `Commit` moved to `c1a2b3c`.
Status-changing recoveries were recorded in `## Notes` as `<cell> — <cause> → <rung>`.

## 5. Execution completes → record the handoff

Executor A returns F1: every step ✅ or ⏭, `context.md` `## Execution` carries the latest handoff — status, commit range, PR reference, one-line validation summary, one-line self-check.
The index records the head commit and PR; F1 stays **in-progress** until the PR merges. There is no separate review stage.

## 6. Push approval + merge + update index

Per **delivery-layout**'s branch conventions, the executor returns the branch under `Push: batched`; the orchestrator asks once for the wave — the only standing ask — and the PR follows; a read-only query confirms the recorded head is in the merged PR, and F1 becomes **done**.

| Cell | Branch | PR | Commit | Status | Agent | Plan location |
|---|---|---|---|---|---|---|
| shared-contracts/F1 | 1234-f1-contracts | #1 | a1b2c3d | **done** | executor-A | deliveries/wallet-migration/shared-contracts/wallet-contracts/ |
| order-service/F2 | 1234-f2-wallet | — | — | **planned** | planner-B | deliveries/wallet-migration/order-service/wallet-service/ |
| api-gateway/F3 | 1234-f3-gateway | — | — | **planned** | planner-C | deliveries/wallet-migration/api-gateway/wallet-api-gateway/ |
| order-service/F4 | — | — | — | unplanned | — | deliveries/wallet-migration/order-service/order-wallet-integration/ |
| api-gateway/F4 | — | — | — | unplanned | — | deliveries/wallet-migration/api-gateway/order-wallet-integration/ |

## 7. Next actions

Verify F2 + F3 plan files, then execute both in parallel (develop-ready, no conflict); record each handoff as it returns. With F1 **done**, F2 and F3 are no longer merge-blocked — each becomes merge-ready once its handoff is recorded.
F4 cells remain wave-2 until F2 + F3 merge. All status changes landed in the index before the next round was dispatched.

# Example: Resuming an Interrupted Epic

**Scenario**: Delivery of the wallet-migration epic was interrupted (context reset / new session). The delivery index shows mixed statuses. The user says: "Continue where we left off."

**Applies**: **resume-delivery** → **orchestrate-delivery** → **update-delivery-index**

## 1. Load and assess (current index state)

- `shared-contracts/F1` — **done** (merged)
- `order-service/F2` — **in-progress** (plan.md steps 1–3 ✅, step 4 🔄)
- `api-gateway/F3` — **failed** (compile errors; reason recorded)
- `order-service/F4` — **unplanned** (wave 2, waits F2 + F3)
- `api-gateway/F4` — **unplanned** (wave 2, waits F2 + F3)
- **ADR currency**: assumed current from the record — no **code-analyst** return and no user report of drift; flagged in the resume report.

## 2. Resume decisions

| Cell | Decision | Rationale |
|---|---|---|
| shared-contracts/F1 | **skip** | done |
| order-service/F2 | **resume** | continue execution from step 4 in plan.md, skipping ✅ and ⏭ |
| api-gateway/F3 | **amend** | failed — compile errors from a missing planned step; rung 3 (re-route): planner amends the same plan, no new folder |
| order-service/F4 | **wait** | wave 2 — develops once F2 and F3 are planned; stays **unplanned** |
| api-gateway/F4 | **wait** | wave 2 — develops once F2 and F3 are planned; stays **unplanned** |

## 3. Dispatch

- **Executor A** → resume `order-service/F2` from step 4 (execute-plan), working from `plan.md` + `context.md`.
  Spike references are embedded; a step needing more detail reloads the ADR or solution doc from the index's Spike References.
- **Planner B** → amend `api-gateway/F3`'s existing `plan.md` (insert the missing step, mark obsolete pending steps ⏭) — same path, no second plan
- **Executor B** → resume F3 at the first ⏳ step after the amendment (execute-plan), same cell
- **Agent C** (`solution-doc-writer` / `code-analyst`) → update solution-doc §2 System Topology and §3 Interaction Details (wallet section), plus the ADR if F2's execution surfaces artifact changes.
  The orchestrator never edits them itself.
- Both F4 cells wait

## 4. Update index

| Cell | Branch | PR | Commit | Status | Agent | Plan location |
|---|---|---|---|---|---|---|
| shared-contracts/F1 | 1234-f1-contracts | #1 | a1b2c3d | done | executor-B | deliveries/wallet-migration/shared-contracts/wallet-contracts/ |
| order-service/F2 | 1234-f2-wallet | — | d4e5f6a | in-progress | executor-A | deliveries/wallet-migration/order-service/wallet-service/ |
| api-gateway/F3 | 1234-f3-gateway | — | — | in-progress | planner-B | deliveries/wallet-migration/api-gateway/wallet-api-gateway/ |
| order-service/F4 | — | — | — | unplanned | — | deliveries/wallet-migration/order-service/order-wallet-integration/ |
| api-gateway/F4 | — | — | — | unplanned | — | deliveries/wallet-migration/api-gateway/order-wallet-integration/ |

Both F4 cells stay **unplanned** — a pending dependency merge is a wait, never **blocked**; **blocked** is reserved for a cell that cannot proceed.
F2 resumes at step 4; F3's execution follows the amendment under executor-B.
No cell is **blocked** here. A blocked cell would be reported with its `## Notes` trail and recorded options, never treated as a wait; it returns to **planned** or **in-progress** only after the user's decision is recorded in `## Notes` and routed — plan → planner, decision → handle-adr-change / triage-issue, execution → executor.

## 5. Reported to the user

Resumed F2 from step 4 · skipped F1 (done) · amended F3's existing plan in place (no new plan file) · both F4 cells wait for F2 + F3. Completed work was never redone; ADR currency assumed current — flag any changed decision.

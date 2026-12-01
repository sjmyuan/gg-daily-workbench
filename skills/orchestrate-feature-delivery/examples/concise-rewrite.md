# Example: Concise Rewrite of Index Prose

**Scenario**: An orchestration round just ran for the wallet-migration epic. Agents reported; the index update drifted wordy — it narrates the process and buries facts in prose.
The user asks for the updated index.

**Applies**: **produce-delivery-index** step 5 — the index **Finalise** checklist (move-then-shorten, re-scan)

## Input (wordy draft)

```markdown
## Summary
It is important to note that we now have 4 features across 3 repos, and the critical path goes from F1 to F2 and F3, and then to F4, in order to complete the epic.

## Cell plan status
I dispatched agent-A to plan shared-contracts/F1, and it was successful, so F1 is now planned.
Agent-B reported that order-service/F2 is in-progress and it might possibly finish tomorrow, but in general we cannot merge it until F1's contract merges first.
As mentioned above, api-gateway/F3, order-service/F4, and api-gateway/F4 are still unplanned.
```

## Rewritten output

```markdown
## Summary
4 features · 3 repos · 3 waves · critical path: F1 → F2/F3 → F4

## Cell plan status
| Cell | Branch | PR | Commit | Status | Agent | Plan location |
|---|---|---|---|---|---|---|
| shared-contracts/F1 | 1234-f1-contracts | — | — | planned | planner-A | deliveries/wallet-migration/shared-contracts/wallet-contracts/ |
| order-service/F2 | 1234-f2-wallet | — | d4e5f6a | in-progress | executor-B | deliveries/wallet-migration/order-service/wallet-service/ |
| api-gateway/F3 | — | — | — | unplanned | — | deliveries/wallet-migration/api-gateway/wallet-api-gateway/ |
| order-service/F4 | — | — | — | unplanned | — | deliveries/wallet-migration/order-service/order-wallet-integration/ |
| api-gateway/F4 | — | — | — | unplanned | — | deliveries/wallet-migration/api-gateway/order-wallet-integration/ |
```

## What moved

| Wordy draft | Rewritten | Rule |
|---|---|---|
| "It is important to note that we now have 4 features…" | `4 features · 3 repos · 3 waves · critical path: F1 → F2/F3 → F4` | Delete filler; compress to the one-line Summary |
| "I dispatched agent-A to plan… it was successful, so F1 is now planned" | Row: F1 `planned` · planner-A | Process narration → state; fact moves to the table |
| "Agent-B reported that F2 is in-progress and it might possibly finish tomorrow" | Row: F2 `in-progress` · executor-B | Narration + hedge → state; drop the forecast (no fact) |
| "in general we cannot merge it until F1's contract merges first" | F2's `Dependencies` cell in the Features table: `F1 (contract-first)` | Fact belongs in the dependency column, not prose |
| "As mentioned above, F3 and F4 are still unplanned" | Rows: F3, F4 `unplanned` | Banned phrase deleted; fact moves to the table |

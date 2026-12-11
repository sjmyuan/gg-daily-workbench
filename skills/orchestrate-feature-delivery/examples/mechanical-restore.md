# Example: Routing a Revert as a Mechanical Restore

**Scenario**: `order-service/F2` is **done** (PR #42 merged, head `d4e5f6a`); its first rework `F2-r1` (**examples/post-implementation-rework.md**) has since merged.
Days later the user reports that checkout now retries ledger writes, then says:
"Put the wallet retry back the way main was — don't write new code for it."

**Applies**: **handle-post-implementation-issue** (mechanical restore) → **update-delivery-index**

## 1. Name the cell, the decision, and the trigger

- Cell `order-service/F2` — **done** · ADR `adr-wallet-01-payment-failure-handling.md` · folder `deliveries/wallet-migration/order-service/wallet-service/`
- Expected vs actual: the ADR decided retries on the client call; the delivered gateway client also retries the ledger write.
- Trigger, quoted verbatim: "put the wallet retry **back** … don't write new code".

## 2. Classify mechanical vs behavioral

| The same ask, a different verb | Route |
|---|---|
| "put it back", "undo the retries", "take it from PR #42" | mechanical — `Source: port`, revert the commits |
| "same as main", "sync the path with the base" | mechanical — `Source: base` |
| "leave the ledger alone", "don't touch it" | mechanical — `Source: no-op` |
| "make the retry cap 2 attempts" | **behavioral** — a normal bug-fix plan, no rework file |

The verb decides, not the noun: this request is mechanical.

## 3. The planner writes the rework file — never the original plan

Post-merge, so a new sibling `rework-2026-09-02.md`; `plan.md` stays frozen. `Source`, `Ref`, and `Equality` are the planner's (see **reference/mechanical-restore.md**):

```markdown
# Rework 2026-09-02 — revert the ledger retries
**Mode**: post-merge · **Cell**: order-service/F2-r2
**Branch**: `1234-f2r2-revert-retries` off `main`
**Test strategy**: none (mechanical) — equality, not new behavior
**ADR focus**: `adr-wallet-01-payment-failure-handling.md`
**Gate**: inherited from `plan.md`
**Baseline**: pending — proved before Step 1 (post-merge base)
**Autonomy**: `checkpoint`

## Scope Boundary
**May change**: nothing — the reverted paths must equal `b7e2c10`
**Must match**: `wallet-service/retry/` + `wallet-service/integration/PaymentGatewayClient.java` @ `b7e2c10`
**Must not change**: the ledger and wallet service delivered by F2
**Protected zones**: none added

## Done means
| Criterion | Verification | Pass rule |
|---|---|---|
| Retry paths equal `b7e2c10` | `git diff --exit-code b7e2c10 -- <paths>` | empty |
| Build, suite, static checks green | Exit gate | every command exits 0 |

## Risk
- A retry commit may also carry a ledger fix → split the revert per commit
- **Expected to break first**: step 1 — a conflict in `RetryPolicy.java`

## Steps
1. Revert the retry commits — `git revert -n c9a1f20 d4e5f6a`, then the equality diff (port · `b7e2c10` · path-limited equality).
2. Exit gate — every gate command exits 0.
```

*(Steps abridged — each becomes a full six-field block per **plan-file-format**. Branch and baseline are not steps: `verify-prerequisites` creates the branch off `main`, confirms a clean tree, and fills the pending receipt.)*

- `Ref` is the pinned SHA `b7e2c10` (F2's base in `plan.md`), never `main`: a branch moves, so the target state would drift.
- The equality diff is **path-limited**, so reverting the retry commits leaves the ledger F2 delivered intact.

## 4. Execute, gate, record

- **Executor** runs only `rework-2026-09-02.md` on `1234-f2r2-revert-retries`, records the equality proof and the receipt in `## Execution`; original steps are never re-run.
- **verify-cell** still runs — tier **Full**, because the diff restores a contract F4 consumes. "It is only a revert" is not a waiver.
- Index: `F2-r2` in a new wave with `Rework of: F2-r1`; `F2` stays **done**.

| Cell | Branch | PR | Commit | Status | Agent | Plan location |
|---|---|---|---|---|---|---|
| order-service/F2 | 1234-f2-wallet | #42 (merged) | d4e5f6a | done | code-reviewer-A | deliveries/wallet-migration/order-service/wallet-service/ |
| order-service/F2-r2 | 1234-f2r2-revert-retries | — | — | unplanned | — | deliveries/wallet-migration/order-service/wallet-service/rework-2026-09-02.md |

## 5. What keeps it mechanical

- **No regenerated code**: the plan names a git operation and an equality proof, never "re-implement the old retry".
- **No refactor after restore**: the result must equal the ref; tidying it leaves the ref and becomes behavioral work.
- **No moving ref**: `main` is rejected as `Ref`; the pinned SHA is the contract.
- **No skipped validation for `no-op`**: "leave the ledger alone" still runs the receipt and the tests.

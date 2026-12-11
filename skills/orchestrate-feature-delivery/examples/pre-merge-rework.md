# Example: Pre-Merge Rework — Sibling Rework File on an Unmerged Cell

**Scenario**: `order-service/F4` is **in-progress** — **execute-plan** finished the implementation and committed locally.
The branch is not yet pushed and no PR is open (**delivery-layout**'s branch conventions).
Reviewing the unmerged diff, the team finds a defect: the checkout flow maps a payment-gateway timeout to the wrong error code — an implementation bug, not a flawed decision.
The user says: "We found a bug in the unmerged checkout work — fix it before we push."

**Applies**: **handle-post-implementation-issue** → **update-delivery-index**

**What makes this distinct**: the same rework discipline as **examples/post-implementation-rework.md**, but on an **unmerged** cell and in the reusable `rework.md`.
The mode line, cell branch, and index handling change, and no new feature or wave appears.
The full rework-file shape and step format are shown there; this example shows only the pre-merge differences.

## 1. Identify scope + status

- Affected cell: `order-service/F4` — status **in-progress** (implemented, not pushed/merged)
- Governing decision: `adr-wallet-01-payment-failure-handling.md` — **not challenged**; only the timeout error mapping is wrong
- Mode: **pre-merge rework** (see **rework-modes**) — append-only within the round; the rework stays on this cell and reuses `rework.md`

## 2. Write the sibling rework file (never modify the original)

`plan-development-task` writes a new sibling `deliveries/wallet-migration/order-service/order-wallet-integration/rework.md` — `plan.md` is the frozen original and never gains a section.
Same shape as `examples/post-implementation-rework.md` §4, with these differences:

```markdown
# Rework 2026-08-08 — checkout timeout error mapping
**Mode**: pre-merge · **Cell**: order-service/F4
**Branch**: `1234-f4` (existing cell branch)
**Test strategy**: inherited from `plan.md`
**ADR focus**: `adr-wallet-01-payment-failure-handling.md`
**Gate**: inherited from `plan.md`
**Baseline**: inherited — green @ `9c1e40a` from `plan.md`
**Autonomy**: inherited from `plan.md`
**Gate findings**: F-1 design — timeout maps to the wrong error code

## Scope Boundary
**May change**: checkout timeout → error-code mapping behavior in the unmerged F4 work
**Must not change**: other ADR decisions, other modules

## Done means
| Criterion | Verification | Pass rule |
|---|---|---|
| Timeout maps to the documented error code | checkout timeout test | pass |

## Risk
- A second timeout path may map to the same wrong code → step 1's test
- **Expected to break first**: step 2 — the mapping edit

## Steps
1. Write the failing timeout test (generate) — reproduce the wrong error code.
2. Fix the mapping (edit) — `CheckoutErrorMapper.java`.
3. Exit gate (no-op) — every gate command exits 0.
```

*(Steps abridged — each becomes a full six-field block per **plan-file-format**.)*

The rework file carries only the delta — trigger, Scope Boundary, Done means, Risk, changed steps. It inherits the cell's charter by reference and never creates a second `context.md`.

`context.md` gains a `## Reworks` manifest row:

```markdown
## Reworks
| Date | Mode | Cell | Trigger | File | Status |
|---|---|---|---|---|---|
| 2026-08-08 | pre-merge | F4 | checkout timeout error mapping | rework.md | ⏳ |
```

Original `plan.md` steps 1–N remain byte-for-byte unchanged.

## 3. Execute the rework file

- Dispatch the **executor** (**execute-plan**) to run **only** `rework.md` on the unmerged branch; original steps are never re-run or modified.
- No push/PR — the branch stays local until the user approves.

## 4. Update the index

| Cell | Branch | PR | Commit | Status | Agent | Plan location |
|---|---|---|---|---|---|---|
| order-service/F4 | 1234-f4 | — | e8f9a0b | in-progress | executor | deliveries/wallet-migration/order-service/order-wallet-integration/ |

`F4` keeps its identity and **in-progress** status — no `F4-r1`, no new wave, no index change.
The sibling `rework.md` (listed in the `context.md` manifest) is the only record.

## 5. Next actions

The executor returns the branch and commits under `Push: batched`; the orchestrator asks once for the wave (per **delivery-layout**'s branch conventions) and opens the PR; after the rework + original work merge, `F4` → **done** and its downstream cells unlock.

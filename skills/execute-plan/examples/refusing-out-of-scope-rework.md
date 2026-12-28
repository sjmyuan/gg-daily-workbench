# Example: Refusing a Recovery Fix That Exceeds the Plan Boundary

**Scenario**: Executing a rework plan; a step fails and the only viable fix requires changing behavior that the plan lists under **Must not change**. Demonstrates **check-scope-boundary** inside **handle-errors** — hold and ask, never silently change it.

**Applies**: **check-scope-boundary**, **handle-errors**

## Plan in Execution

Excerpt of the active `rework.md` (abridged — full schema in `the canonical plan-file-format template`); header metadata is unchanged (`**Test strategy**: test-first`) and the `## Steps` heading is unchanged.

```markdown
## Scope Boundary
**May change**: wallet-service `application/` + `test/` behavior
**Expected files**: wallet application + tests (advisory)
**Must not change**: `payment-gateway/` client behavior (DB schema, external client calls); other modules
**Protected zones**: none added
```

### Step 2: Fix credential selection on retry 🚫

**Objective**: Select rollback credentials from the failing payment, not the default client.
**Files**: `payment-gateway/CompensatingRollbackClient.java`
**Source**: edit · n/a · behavior-equal
**Implementation**: Resolve credentials per transaction; keep the retry policy unchanged.
**Validation**: blocked — the credential-selection code lives in `payment-gateway/`, which is **Must not change**.
**Status**: 🚫 Blocked — the only viable fix crosses **Must not change**

**Error**: Step 1's failing retry test (`CompensatingRollbackClientTest.java`) proves credential selection is wrong; fixing it requires editing `payment-gateway/CompensatingRollbackClient.java`, which the boundary lists under **Must not change**.

**Recovery analysis**: the only viable fix is to change credential-retry behavior in `payment-gateway/CompensatingRollbackClient.java` — **Must not change**.

## Refusal + Decision Options

Applying **check-scope-boundary**: the fix is material, so the executor holds the step and asks:

> "Recovering Step 2 requires changing `payment-gateway/CompensatingRollbackClient.java` credential-retry behavior, which is **Must not change**. Options: (a) extend the boundary to include it, (b) stay in scope and record a follow-up, (c) proceed anyway with a recorded deviation."

**User decision**: (a) extend the boundary for this rework only.

The executor returns `NEEDS_CONTEXT`; the **planner** rewrites the boundary in the active `rework.md` (planner-owned) and records the extension. The executor then resumes Step 2 — it never edits the boundary itself.

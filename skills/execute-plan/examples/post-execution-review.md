# Plan Executor: Post-Execution Self-Check Example

**Scenario**: A 5-step refactoring plan finished with all steps ✅. Demonstrates **self-check**: a bounded sweep of the executor's own diff against the plan's objectives and Scope Boundary — no separate `review-code` pass (a full review is user-invoked), an in-boundary fix logged as a deviation with its local validation re-run, and a Minor logged. The plan file and context file remain the record.

## Context

```
### Step 1: Confirm coverage for inline validation ✅
### Step 2: Extract DataValidator ✅
### Step 3: Inject Validator ✅
### Step 4: Route validation through DataValidator ✅
### Step 5: Update Documentation ✅
```

## Self-Check

Applying **self-check** to the changed files only — no spec re-derivation, no full `review-code` pass:
- `domain/validation/DataValidator.java`
- `application/service/DataImportedHandler.java`
- `application/service/DataImportedHandlerTest.java`

### Findings

**🔴 Major — Missing null-check ordering in DataValidator**
- `DataValidator.java:L14` — `validateId(record.getId())` is called before `validateNotNull(record)` guards against a null record. If `record` is null, `record.getId()` throws a `NullPointerException` before the null-check runs.
- **Fix**: Move `validateNotNull(record)` to be the first call inside `validate()`.

**🟡 Minor — Test does not cover the null record**
- `DataImportedHandlerTest.java` covers the valid and invalid-ID paths but has no null-record assertion.
- **Disposition**: logged in `## Open concerns` — a 🟡 never opens a fix step. The plan's tests are its deliverable; a coverage gap the request does not name stays an accepted gap.

## Fixing In Place — and Re-Running the Step's Validation

**self-check** step 2: the fix sits inside Step 2's objective (the validator it created), so the executor fixes and logs the deviation — it never writes a new step block. Only statuses and notes change in `plan.md` (per **track-plan** step 4); the plan's shape stays planner-owned.

```markdown
### Step 2: Extract DataValidator ✅
**Objective**: Move the inline validation block into a dedicated validator.
**Files**: `domain/validation/DataValidator.java`, `application/service/DataImportedHandler.java`
**Source**: copy · `application/service/DataImportedHandler.java:40-79` · ast-equal
**Implementation**: Moved the 40-line inline validation block with the IDE extract operation; behavior unchanged.
**Validation**: Handler tests pass — no regressions; self-check fix `validateNotNull` now runs first; `mvn -q compile` · DataImportedHandlerTest 18/18.
**Status**: ✅ Completed · commit `e4f5g6h7` · `Deviation: self-check fix — validateNotNull now runs first`
```

The commit carries the fix; the step's `Status` carries the one-line record — local validation, counts, and the deviation.

### Plan Status After the Fix

```
### Step 1: Confirm coverage for inline validation ✅
### Step 2: Extract DataValidator ✅  (self-check fix logged in Status)
### Step 3: Inject Validator ✅
### Step 4: Route validation through DataValidator ✅
### Step 5: Update Documentation ✅
```

## Final Summary

All 5 steps completed ✅. Self-check resolved 1 🔴 Major (null-check ordering) inline — no new step was inserted; the affected step's local validation was re-run and recorded. The 🟡 coverage gap was logged in `## Open concerns`, not stepped. No separate `review-code` pass ran — a user wanting a full review invokes **review-code** themselves.

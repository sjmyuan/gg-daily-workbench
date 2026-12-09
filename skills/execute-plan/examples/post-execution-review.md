# Plan Executor: Post-Execution Review Example

**Scenario**: A 5-step refactoring plan finished standalone — no `Mode: delivery` (not a delivery cell), so no independent gate follows. Demonstrates **review-post-execution**: the full `review-code` pass, a fix applied in place (logged as a deviation, no new step) with the Exit gate re-run, and a Minor logged. The plan file and context file remain the record.

## Context

A 5-step refactoring plan has just finished with all steps ✅. Step 5 is the Exit gate.

### Final Plan Status Before Review

```
### Step 1: Create DataValidator class ✅
### Step 2: Move validation logic to DataValidator ✅
### Step 3: Inject validator into DataImportedHandler ✅
### Step 4: Update handler tests ✅
### Step 5: Exit gate — lint, formatting, type check ✅
```

## Post-Execution Review

Applying **review-code** to all changed files:
- `domain/validation/DataValidator.java`
- `application/handler/DataImportedHandler.java`
- `test/DataValidatorTest.java`
- `test/DataImportedHandlerTest.java`

### Review Findings

**🔴 Major — Missing null-check in DataValidator**
- `DataValidator.java:L14` — `validateId(record.getId())` is called before `validateNotNull(record)` guards against a null record. If `record` is null, `record.getId()` throws a `NullPointerException` before the null-check runs.
- **Recommendation**: Move `validateNotNull(record)` to be the first call inside `validate()`.

**🟡 Minor — Test only covers the valid record**
- `DataValidatorTest.java` has one test for a valid record and none for a null record or an invalid ID.
- **Disposition**: logged — a 🟡 never opens a fix step. The plan's tests are its deliverable; a coverage gap the request does not name stays an accepted gap.

## Fixing In Place — and Re-Running the Gate

**review-post-execution** step 3: the fix sits inside Step 2's objective (the validator it created), so the executor fixes and logs the deviation — it never writes a new step block. Only statuses and notes change in `plan.md` (per **track-plan** step 4); the plan's shape stays planner-owned.

```markdown
### Step 2: Move validation logic to DataValidator ✅
**Objective**: Remove the inline validation block from DataImportedHandler
**Files**: `application/service/DataImportedHandler.java`, `domain/validation/DataValidator.java`
**Source**: copy · `application/service/DataImportedHandler.java:40-79` · ast-equal
**Implementation**: deleted the 40-line inline validation block; all validation logic now lives in `DataValidator`.
**Validation**: Handler compiles; existing handler tests pass — no regressions
**Status**: ✅ Completed · commit `e4f5g6h7` · `Deviation: review fix — validateNotNull now runs first (review 🔴) · mvn -q compile · test 24/24`
```

The commit carries the fix; the step's `Status` carries the one-line record — receipt, counts, and the deviation.

### Plan Status After the Fix

```
### Step 1: Create DataValidator class ✅
### Step 2: Move validation logic to DataValidator ✅  (review fix logged in Status)
### Step 3: Inject validator into DataImportedHandler ✅
### Step 4: Update handler tests ✅
### Step 5: Exit gate ✅  (re-run: build=0 · test=24/24 · lint=0)
```

## Re-Running the Exit Gate

The gate already ran, so its receipt is stale the moment anything changes — the receipt must match the final tree. Step 5 runs again after the fix; its `Status` carries the fresh receipt. A green receipt from before the fix does not count.

**Result**: no 🚫 Blockers or 🔴 Majors remain; two 🟢 Nits (variable naming) noted, not blocking.

## Final Summary

All 5 steps completed ✅. Post-execution review resolved 1 🔴 Major (null-check ordering) inline — no new step was inserted; the Exit gate was re-run and its receipt refreshed. The 🟡 coverage gap was logged, not stepped. Two 🟢 Nits noted.

## In a delivery cell

The independent gate replaces this pass. The executor sweeps only its own diff, reports `Self-check: clean | fixed:<n>`, and never runs `review-code` — `verify-cell` owns the review. A **mechanical** gate finding comes back as a gate repair fixed in place; a **design** finding goes to the planner as a rework.

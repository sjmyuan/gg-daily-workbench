# Plan Executor: Handling Failed Steps Example

**Scenario**: A bug-fix plan hits a test compile error mid-step; the executor marks the step ❌, analyzes the root cause, applies a recovery fix within scope, and retries. Demonstrates **track-plan**, **execute-step**, **place-tests**, and **handle-errors**.

**Applies**: **track-plan**, **execute-step**, **place-tests**, **handle-errors**

## User Request
"Implement the bug fix plan we created for the null pointer exception in data transformation"
## Plan to Execute
(abridged — full schema in `the canonical plan-file-format template`)

```markdown
# Plan: fix-null-event — reject null data events with a typed error
**Type**: bug-fix
**Branch**: `fix-null-event` off `main`
**Test strategy**: test-first — the null path needs a reproducing failing test.
**Autonomy**: checkpoint — affected tests per step.

## Scope Boundary
**May change**: `DataImportedHandler` null handling and its tests
**Expected files**: handler, its tests, error-handling docs (advisory)
**Must not change**: transformer behavior, publisher behavior, other endpoints
**Protected zones**: none added

## Risk
- The null path arrives through HTTP as `{"record": null}` → Step 1's integration test pins it; fallback: amend before Step 2.
- **Expected to break first**: Step 1 — the typed exception may not exist yet.
```

The null guard is the request's scope. The executor adds no other input case — no empty, malformed, or concurrent check rides along.

## Initial Plan Status
**Status**: Step 1 ⏳ · Step 2 ⏳

### Step 1: Reject a null event with a typed error ✅

**Objective**: A null event is rejected with a typed error before transformation, proven end to end.
**Files**: `application/service/DataImportedHandler.java`, `application/service/DataImportedHandlerTest.java`, `presentation/DataTransformationIntegrationTest.java`
**Source**: edit · n/a · behavior-equal
**Implementation**: Write the handler test first — a null event raises `InvalidDataEventException`; add the guard before `transformAndPublish`; add a MockMvc integration test expecting 400 with `error` = "Data event cannot be null".
**Validation**: First run failed to compile; after recovery the test failed on the missing guard, then passed; integration test returns 400; handler suite green.
**Status**: ✅ Completed (after recovery) · commit `a1b2c3d` — `Deviation: added unplanned InvalidDataEventException (in-boundary dependency of Step 1's tests)`

First run — marked ❌ with the compile error:
```
[ERROR] DataImportedHandlerTest.java:[45,20] cannot find symbol
  symbol:   class InvalidDataEventException
```

**Analysis**: `InvalidDataEventException` doesn't exist yet; the test cannot compile without it.

**Recovery** — per **handle-errors** step 1, applying **check-scope-boundary** first: adding the missing exception class is behavior-neutral, inside the plan's **May change** (the handler and its tests), and a required dependency of Step 1's tests, so the fix proceeds and is recorded as a clarifying note.

**Files**: `domain/exceptions/InvalidDataEventException.java` (new)
```java
public class InvalidDataEventException extends RuntimeException {
    public InvalidDataEventException(String message) { super(message); }
}
```

**Retry Step 1** — add the import and run the tests to RED:
```
DataImportedHandlerTest > shouldThrowExceptionForNullData() FAILED
  expected InvalidDataEventException but nothing was thrown
```
The test now fails for the target reason; add the guard in `DataImportedHandler` and re-run: null-event test passes, integration test returns 400, handler suite green. The step's `Status` is updated to ✅ Completed (after recovery).

### Step 2: Update Error Handling Documentation ✅

**Objective**: Document the typed null-event error and its resolution.
**Files**: `docs/operations.md`
**Source**: edit · n/a · behavior-equal
**Implementation**: Add an `## Error Handling` section — when `InvalidDataEventException` is thrown (null event, missing record ID, null required fields) and the resolution. Documentation-only step; test-first skip justification recorded in `context.md`.
**Validation**: Documentation matches the handler behavior and the 400 response.
**Status**: ✅ Completed · commit `e4f5g6h7`

## Final Plan Status
**Status**: Step 1 ✅ (recovered) · Step 2 ✅

## Completion Summary
✅ All 2 steps completed successfully. Step 1 failed ❌ (missing exception class), root cause analyzed, recovery fix applied within scope, step retried ✅; each step's local validation is recorded.

**Files Changed**:
- Created: 2 (`InvalidDataEventException.java`, `DataTransformationIntegrationTest.java`)
- Modified: 3 (`DataImportedHandler.java`, `DataImportedHandlerTest.java`, `operations.md`)
- Total: 5

The plan file and context file are kept as a permanent record.

## When the Error Is a Plan Defect

A recovery fix differs from a plan defect. If Step 1 had failed because the plan assumed an existing `InvalidDataEventException` and no such dependency was planned, the executor would not improvise a redesign:

- Mark Step 1 🚫 blocked with the defect.
- Write an amendment request: the defect, proposed added/skipped steps, and boundary impact.
- Return `NEEDS_CONTEXT`; the planner amends the same `plan.md`.
- Resume at Step 1 after the amendment; never create a second plan folder.

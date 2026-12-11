# Plan Executor: Handling Failed Steps Example

**Scenario**: A bug-fix plan hits a compilation error mid-execution; the executor marks the step ❌, analyzes the root cause, applies a recovery fix within scope, and retries. Demonstrates **track-plan**, **execute-step**, and **handle-errors**.

**Applies**: **track-plan**, **execute-step**, **handle-errors**

## User Request
"Implement the bug fix plan we created for the null pointer exception in data transformation"
## Plan to Execute
1. Reject a null event in DataImportedHandler
2. Update unit tests
3. Add integration test
4. Update error handling documentation

The request is ad-hoc, so the plan is materialized per **plan-input-schema**: gate line discovered from `pom.xml`, and `### Step 5: Exit gate` appended as the last step.

```markdown
## Scope Boundary
**May change**: `DataImportedHandler` null handling and its tests
**Expected files**: handler, its tests, error-handling docs (advisory)
**Must not change**: transformer behavior, publisher behavior, other endpoints
**Protected zones**: none added
```

The null guard is the request's scope. The executor adds no other input case — no empty, malformed, or concurrent check rides along.

## Initial Plan Status
**Status**: Step 1 ⏳ · Step 2 ⏳ · Step 3 ⏳ · Step 4 ⏳

### Step 1: Reject a null event ✅

**Objective**: A null event is rejected with a typed error before transformation.
**Files**: `application/service/DataImportedHandler.java`
**Source**: edit · n/a · behavior-equal
**Implementation**: `handle()` rejects a null event or record with `InvalidDataEventException` and a missing record id with `InvalidDataException`, before `transformAndPublish`.
**Validation**: Handler compiles; a null event raises the typed error
**Status**: ✅ Completed · commit `a1b2c3d`

### Step 2: Update Unit Tests ❌

**Objective**: Add unit tests to verify null check behavior
**Files**: `application/service/DataImportedHandlerTest.java`
**Source**: edit · n/a · behavior-equal
**Implementation**: attempted the test below; blocked on a missing exception class.
```java
@Test
void shouldThrowExceptionForNullData() {
    DataImported event = new DataImported(null);
    assertThrows(InvalidDataEventException.class, () -> handler.handle(event));
}
```

**Validation**: ✗ compile error — `InvalidDataEventException` cannot be resolved.
**Status**: ❌ Failed — missing exception class

Error detail:
```
[ERROR] DataImportedHandlerTest.java:[45,20] cannot find symbol
  symbol:   class InvalidDataEventException
```

**Analysis**: `InvalidDataEventException` doesn't exist yet; the tests need it to compile.

**Recovery** — per **handle-errors** step 1, applying **check-scope-boundary** first: adding the missing exception class is behavior-neutral, inside the plan's **May change** (the handler and its tests), and a required dependency of Step 2's tests, so the fix proceeds and is recorded as a clarifying note.

**Files**: `domain/exceptions/InvalidDataEventException.java` (new)
```java
public class InvalidDataEventException extends RuntimeException {
    public InvalidDataEventException(String message) { super(message); }
}
```

**Retry Step 2** — add the import and re-run:
```java
import com.example.application.domain.exceptions.InvalidDataEventException;
```
**Validation**: All tests compiling and passing ✓
**Status**: ✅ Completed (after recovery) · commit `e4f5g6h7` — `Deviation: added unplanned InvalidDataEventException (in-boundary dependency of Step 2's tests)`

### Step 3: Add Integration Test ✅

**Objective**: Create end-to-end test for null data handling
**Files**: `presentation/DataTransformationIntegrationTest.java` (new)
**Source**: generate · n/a · behavior-equal
**Implementation**: MockMvc posts `{"record": null}` to `/api/transform`; expects 400 with `error` = "Data event cannot be null".
**Validation**: Integration test passing ✓
**Status**: ✅ Completed · commit `i8j9k0l1`

### Step 4: Update Documentation ✅

**Objective**: Document the new error handling behavior
**Files**: `docs/operations.md`
**Source**: edit · n/a · behavior-equal
**Implementation**: added an `## Error Handling` section — when `InvalidDataEventException` is thrown (null event, missing record ID, null required fields) and the resolution.
**Validation**: Documentation is clear and accurate
**Status**: ✅ Completed · commit `m2n3o4p5`

### Step 5: Exit gate ✅

**Objective**: Prove the build, full suite, and static checks are green.
**Files**: none
**Source**: no-op · n/a · n/a
**Implementation**: Adopt a same-tree full-gate receipt when one exists; otherwise run every gate command on the final tree; repair reds in place.
**Validation**: `mvn -q compile` && `mvn test` && `mvn checkstyle:check` — all exit 0, zero failures.
**Status**: ✅ Completed — `build=0 · test=172 passed, 0 failed · lint=0`

## Final Plan Status
**Status**: Step 1 ✅ · Step 2 ✅ (recovered) · Step 3 ✅ · Step 4 ✅ · Step 5 ✅

## Completion Summary
✅ All 5 steps completed successfully. Step 2 failed ❌ (missing exception class), root cause analyzed, recovery fix applied within scope, step retried ✅; the Exit gate receipt is green.

**Files Changed**:
- Created: 2 (`InvalidDataEventException.java`, `DataTransformationIntegrationTest.java`)
- Modified: 2 (`DataImportedHandler.java`, `operations.md`)
- Total: 4

The plan file and context file are kept as a permanent record.

## When the Error Is a Plan Defect

A recovery fix differs from a plan defect. If Step 2 had failed because the plan assumed an existing `InvalidDataEventException` and no such dependency was planned, the executor would not improvise a redesign:

- Mark Step 2 🚫 blocked with the defect.
- Write an amendment request: the defect, proposed added/skipped steps, and boundary impact.
- Return `NEEDS_CONTEXT`; the planner amends the same `plan.md`.
- Resume at Step 2 after the amendment; never create a second plan folder.

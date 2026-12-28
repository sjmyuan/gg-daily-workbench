# Plan Executor: Single Component Refactor Example

**Scenario**: A 5-step refactor extracts validation logic from a handler into a dedicated `DataValidator`, then updates handler wiring and docs; characterization-first keeps behavior pinned throughout. Demonstrates **track-plan** and **execute-step**.

**Applies**: **track-plan**, **execute-step**

## User Request
"Execute the refactoring plan to extract validation logic from DataImportedHandler"

## Plan to Execute

(abridged — full schema in `the canonical plan-file-format template`)

```markdown
# Plan: extract-data-validator — validation logic moves to its own class, behavior unchanged
**Type**: refactor
**Branch**: `refactor-extract-validator` off `main`
**Test strategy**: characterization-first — existing handler tests prove behavior is preserved.
**Autonomy**: checkpoint — characterization per step.

## Scope Boundary
**May change**: validation logic location and its tests
**Expected files**: validator, handler, handler tests, docs (advisory)
**Must not change**: observable validation behavior, other handlers
**Protected zones**: none added

## Risk
- Existing handler tests do not pin every validation branch → Step 1 adds characterization; fallback: hold before Step 2.
- **Expected to break first**: Step 4 — removing the duplicate null-guard may change validation order.
```

No environment or exit-gate step.

## Prerequisites Check (verify-prerequisites)

```
git status        → working tree clean
git branch        → on main; feature branch missing
```

Branch `refactor-extract-validator` off `main` confirmed with the user and created; dependencies resolve; **ready**.

### Step 1: Confirm coverage for inline validation ✅

**Objective**: Pin the existing validation behavior before moving it.
**Files**: `application/service/DataImportedHandlerTest.java`
**Source**: edit · n/a · behavior-equal
**Implementation**: Add characterization tests only for validation cases the existing suite does not pin; they pass immediately against the current handler.
**Validation**: Handler suite 18/18 green; characterization covers the validation rules the handler exercises.
**Status**: ✅ Completed · commit `a1b2c3d`

Applying **commit-step**: committed `test(handler): pin inline validation behavior`.

### Step 2: Extract DataValidator ✅

**Objective**: Move the inline validation block into a dedicated validator.
**Files**: `domain/validation/DataValidator.java` (new), `application/service/DataImportedHandler.java`
**Source**: copy · `application/service/DataImportedHandler.java:40-79` · ast-equal
**Implementation**: Move the 40-line inline validation block with the IDE extract operation; record the adaptation list (class declaration, constructor wiring only); behavior unchanged.
**Validation**: Handler tests 18/18 green — no regressions.
**Status**: ✅ Completed · commit `e4f5g6h7`

Applying **commit-step**: committed `refactor(validation): extract DataValidator`.

### Step 3: Inject Validator ✅

**Objective**: Add the DataValidator dependency to DataImportedHandler.
**Files**: `application/service/DataImportedHandler.java`
**Source**: edit · n/a · behavior-equal
**Implementation**: Constructor takes `DataValidator`, `DataTransformer`, `EventPublisher`; all fields final.
**Validation**: Handler tests 18/18 green with validator injection.
**Status**: ✅ Completed · commit `i8j9k0l1`

Applying **commit-step**: staged only the handler; committed `refactor(handler): inject DataValidator`.

### Step 4: Route validation through DataValidator ✅

**Objective**: Replace the remaining inline validation with one `validator.validate()` call.
**Files**: `application/service/DataImportedHandler.java`
**Source**: edit · n/a · behavior-equal
**Implementation**: `handle()` reduces to validating the record, transforming it, and publishing — one call replaces the inline block; the diff left a duplicated null-guard beside `validate()`, removed while green.
**Validation**: Handler tests 18/18 green; code reduced 70 → 35 lines.
**Status**: ✅ Completed · commit `m2n3o4p5`

Applying **execute-step** beat 5 — refactor while green: removed the duplicated null-guard and re-ran the handler tests — 18/18 green. Then **commit-step**: committed `refactor(handler): route validation through DataValidator`.

### Step 5: Update Documentation ✅

**Objective**: Document the new validation architecture.
**Files**: `docs/architecture.md`
**Source**: edit · n/a · behavior-equal
**Implementation**: Added a `## Validation Layer` section — validation rules (ID required/alphanumeric-hyphen, name required, value non-negative) + usage snippet + benefits.
**Validation**: Documentation reviewed and accurate.
**Status**: ✅ Completed · commit `q6r7s8t9`

Applying **commit-step**: committed `docs: describe the validation layer`.

## Final Plan Status

**Status**: Steps 1–5 ✅

## Completion Summary

✅ All 5 steps completed; one commit per step (5 commits); each step's local validation is recorded.

**Files Changed**:
- Created: 1 (`DataValidator.java`)
- Modified: 3 (`DataImportedHandler.java`, `DataImportedHandlerTest.java`, `docs/architecture.md`)
- Total: 4

The plan file and context file are kept as the permanent record; git and the PR carry the history.

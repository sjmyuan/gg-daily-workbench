# Plan Executor: Incremental Validation Checkpoints Example

**Scenario**: A 2-step feature plan executes with local, scoped validation after each change — correctness tests after each code change and lint/type checks after wiring. Demonstrates **run-validation-checkpoints** (with **execute-step**).

**Applies**: **run-validation-checkpoints**, **execute-step**

## User Request

"Execute the plan to add a `CustomerValidator`, validating after every change."

## Plan to Execute

1. Create CustomerValidator class
2. Wire validator into CustomerService

The request is ad-hoc, so the plan is materialized per **plan-input-schema**: step blocks plus a derived boundary; no environment, baseline, or exit-gate step.

```markdown
## Scope Boundary
**May change**: `CustomerService` validation behavior and its tests
**Expected files**: validator, service, tests (advisory)
**Must not change**: public API signatures, other services
**Protected zones**: none added
```

## Execution with Checkpoints

### Step 1: Create CustomerValidator Class ✅

**Objective**: Add a validator class for customer fields.
**Files**: `src/validation/CustomerValidator.java` (new)
**Source**: generate · n/a · behavior-equal
**Implementation**: validation rules for id, name, and email; no prior class.
**Validation**: `mvn test -Dtest=CustomerValidator` passes — correctness confirmed after the change.
**Status**: ✅ Completed · commit `a1b2c3d`

### Step 2: Wire Validator into CustomerService ✅

**Objective**: Call the validator before persisting a customer.
**Files**: `src/service/CustomerService.java`
**Source**: edit · n/a · behavior-equal
**Implementation**: inject `CustomerValidator`; validate at the service boundary.
**Validation**: `mvn test -Dtest=CustomerServiceTest` passes — no regressions; affected lint clean.
**Status**: ✅ Completed · commit `e4f5g6h7`

**Checkpoint pattern**: correctness after each change (Step 1), regressions + lint after wiring (Step 2) — validation is local, scoped, and incremental.

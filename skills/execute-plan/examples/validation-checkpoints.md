# Plan Executor: Incremental Validation Checkpoints Example

**Scenario**: A 2-step feature plan executes with local, scoped validation after each change — a failing test first, then the implementation, with lint/type checks after wiring. Demonstrates **run-validation-checkpoints** (with **execute-step**).

**Applies**: **run-validation-checkpoints**, **execute-step**

## User Request

"Execute the plan to add a `CustomerValidator`, validating after every change."

## Plan to Execute

(abridged — full schema in `the canonical plan-file-format template`)

```markdown
# Plan: add-customer-validator — CustomerService rejects invalid customers
**Type**: feature
**Branch**: `1234-add-customer-validator` off `main`
**Test strategy**: test-first — each validation boundary needs a failing test first.
**Autonomy**: checkpoint — affected tests per step.

## Scope Boundary
**May change**: `CustomerService` validation behavior and its tests
**Expected files**: validator, service, tests (advisory)
**Must not change**: public API signatures, other services
**Protected zones**: none added

## Risk
- Existing service callers may pass partial customers → Step 2's service test covers the boundary; fallback: hold and ask.
- **Expected to break first**: Step 2 — wiring the validator may reject payloads previously accepted.
```

## Execution with Checkpoints

### Step 1: Create CustomerValidator with its rules ✅

**Objective**: Reject invalid customer id, name, and email values.
**Files**: `src/validation/CustomerValidator.java` (new), `test/validation/CustomerValidatorTest.java` (new)
**Source**: generate · n/a · behavior-equal
**Implementation**: Write CustomerValidatorTest first for invalid id, name, and email; run it to fail on the missing class; add the validator rules.
**Validation**: New tests failed on the missing `CustomerValidator`, then passed; `mvn test -Dtest=CustomerValidatorTest` 4/4 green.
**Status**: ✅ Completed · commit `a1b2c3d`

### Step 2: Wire Validator into CustomerService ✅

**Objective**: Call the validator before persisting a customer.
**Files**: `src/service/CustomerService.java`, `test/service/CustomerServiceTest.java`
**Source**: edit · n/a · behavior-equal
**Implementation**: Add a failing CustomerServiceTest case — an invalid customer is rejected before persistence; inject `CustomerValidator` and validate at the service boundary.
**Validation**: `mvn test -Dtest=CustomerServiceTest` failed on the invalid customer before wiring, then passed; existing tests green; affected lint clean.
**Status**: ✅ Completed · commit `e4f5g6h7`

**Checkpoint pattern**: failing test then pass after each behavior change (Step 1 and Step 2); lint after wiring — validation is local, scoped, and incremental.

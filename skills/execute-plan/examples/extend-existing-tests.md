# Plan Executor: Extending Existing Tests Example

**Scenario**: A feature step adds new validation rules to an existing validator. The executor applies **place-tests**: locates the existing test class, checks current coverage, extends it — instead of creating a new test file — and skips a redundant test when coverage already exists.

**Applies**: **place-tests**, **execute-step**

## User Request

"Execute the plan to add a max-length rule (50 chars) and an uppercase-ID rule to DataValidator."

## Plan to Execute

(abridged — full schema in `the canonical plan-file-format template`)

```markdown
# Plan: validator-length-uppercase-rules — reject over-long names and non-uppercase IDs
**Type**: feature
**Branch**: `validate-new-rules` off `main`
**Test strategy**: test-first — each new rule needs a failing boundary assertion.
**Autonomy**: checkpoint — affected tests per step.

## Scope Boundary
**May change**: `DataValidator` validation rules and its tests
**Expected files**: `src/validation/DataValidator.java`, `test/DataValidatorTest.java` (advisory)
**Must not change**: existing validation rules and public signatures
**Protected zones**: none added

## Risk
- The uppercase-ID rule may already be covered by `validate_acceptsUppercaseId` → Step 1 reuses it; fallback: add a boundary case.
- **Expected to break first**: Step 1 — the existing length test may overlap the 50-char boundary.
```

### Step 1: Add the 50-char and uppercase-ID rules ✅

**Objective**: Reject names over 50 characters and enforce the uppercase-ID rule without duplicate coverage.
**Files**: `src/validation/DataValidator.java`, `test/DataValidatorTest.java`
**Source**: edit · n/a · behavior-equal
**Implementation**: Extend DataValidatorTest first with `validate_rejectsNameOverFiftyChars`; watch it fail on the current rule, then add the two rules. Run existing `validate_acceptsUppercaseId` for the uppercase-ID rule.
**Validation**: New boundary method failed before the rule and passes after; DataValidatorTest 13/13 green (12 existing + 1 new); affected lint clean.
**Status**: ✅ Completed · extended `test/DataValidatorTest.java`; uppercase-ID covered by existing `validate_acceptsUppercaseId`; no new file created.

Applying **place-tests** before writing any test code.

#### Locate existing test homes
`DataValidator` already has a unit-level test file: `test/DataValidatorTest.java` (12 methods, same module).

#### Assess existing coverage
Reading `DataValidatorTest.java`:
- `validate_throwsWhenNameTooLong` covers a name-length check but at a different boundary — the new 50-char limit is **partially covered**.
- `validate_acceptsUppercaseId` already asserts an uppercase ID passes — the uppercase-ID rule is **already covered**.

#### Decide placement (per test-placement)
- **Max-length rule** → extend `DataValidatorTest.java`: add one failing method for the 50-char boundary, then implement the rule.
- **Uppercase-ID rule** → add nothing; run the existing test instead. A duplicate would add noise.

#### Plan Status After Step 1
```
Step 1 Add the 50-char and uppercase-ID rules ✅ (extended DataValidatorTest.java; no new file)
```

**Note**: Decision recorded in the plan file — extended the existing `DataValidatorTest.java`; no new test file created; the uppercase-ID rule needed no new test because `validate_acceptsUppercaseId` already covers it.

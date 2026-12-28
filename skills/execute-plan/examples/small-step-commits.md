# Plan Executor: Small-Step Commits with Push Approval Example

**Scenario**: A 2-step feature plan executes with one small commit per step, and the branch is pushed only after explicit user confirmation. Demonstrates **verify-prerequisites**, **commit-step**, **request-push-approval** (branch-creation ask, push approval).

## User Request

"Execute the plan to add a `CustomerValidator`, commit after each step, and don't push anything until I confirm."

## Plan to Execute

(abridged — full schema in `the canonical plan-file-format template`)

```markdown
# Plan: add-customer-validator — CustomerService rejects invalid customers
**Type**: feature
**Branch**: `1234-add-customer-validator` off `main`
**Test strategy**: test-first — each validation boundary needs a failing test first.
**Autonomy**: checkpoint — affected tests per step.

## Scope Boundary
**May change**: customer validation behavior and its tests
**Expected files**: validator, service, tests (advisory)
**Must not change**: public API signatures, other services
**Protected zones**: none added

## Risk
- Keeping validator and wiring in separate steps keeps two commits reviewable → Step 2's service test covers the boundary; fallback: hold and ask.
- **Expected to break first**: Step 2 — wiring the validator may reject payloads previously accepted.
```

## Prerequisites Check (verify-prerequisites)

Applying **verify-prerequisites**:

```
git status        → working tree clean
git branch        → on main; feature branch missing
```

- Branch convention detected from existing branches (`1234-*` ticket style): new branch `1234-add-customer-validator` from `main`.
- Missing: that feature branch. Raise to user: "Create branch `1234-add-customer-validator` from `main` before starting?" User confirms. Branch created.
- Dependencies present, toolchain resolves → **ready**.

Recorded in Step 1's **Validation** line: branch created.

### Step 1: Create CustomerValidator with its tests ✅

**Objective**: Validate customer id, name, and email fields.
**Files**: `src/validation/CustomerValidator.java` (new), `test/validation/CustomerValidatorTest.java` (new)
**Source**: generate · n/a · behavior-equal
**Implementation**: Write CustomerValidatorTest first — valid, null, invalid-id, invalid-email cases; watch it fail on the missing class; add the validator rules.
**Validation**: New tests failed on the missing `CustomerValidator`, then passed; CustomerValidatorTest 4/4 green.
**Status**: ✅ Completed

Applying **commit-step**:
```
git add src/validation/CustomerValidator.java test/validation/CustomerValidatorTest.java
git commit -m "feat(validation): add CustomerValidator and its tests"
```
Commit `a1b2c3d` created locally. Not pushed.

#### Plan Status After Step 1
```
Step 1 Create CustomerValidator with its tests ✅
Step 2 Wire validator into CustomerService ⏳
```

### Step 2: Wire Validator into CustomerService ✅

**Objective**: Reject an invalid customer before persisting it.
**Files**: `src/service/CustomerService.java`, `test/service/CustomerServiceTest.java`
**Source**: edit · n/a · behavior-equal
**Implementation**: Add the failing service test — an invalid customer is rejected before persistence; inject `CustomerValidator` and validate at the service boundary.
**Validation**: New service test failed on the invalid customer before wiring, then passed; existing service tests green.
**Status**: ✅ Completed

Applying **commit-step**:
```
git add src/service/CustomerService.java test/service/CustomerServiceTest.java
git commit -m "feat(service): validate customers in CustomerService"
```
Commit `e4f5g6h7` created locally. Not pushed.

## Final Summary & Push Approval (request-push-approval)

All 2 steps completed ✅; each step's local validation is recorded.

Applying **request-push-approval**:
```
Branch: 1234-add-customer-validator (2 commits ahead of main)
  a1b2c3d feat(validation): add CustomerValidator and its tests
  e4f5g6h7 feat(service): validate customers in CustomerService
```

Ask user: "Push branch `1234-add-customer-validator` to remote?"

- **User confirms** → `git push -u origin 1234-add-customer-validator`; success reported.
- **User declines** → branch stays local; user is told the 2 commits are ready to push whenever they choose.
- **User also asks for a PR** → push first, then apply **reference/open-pull-request.md**; approve the full draft before creation.

The plan file and context file are kept as a permanent record.

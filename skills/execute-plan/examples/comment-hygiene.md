# Example: Comment Hygiene — Zero-Comment Default Before Commit

**Scenario**: A plan adds a retry handler to a repo with sparse, why-only comments. **verify-prerequisites** records the policy + an exemplar; **execute-step** writes comment-minimal from the start (zero default, why-comments on a second pass); **commit-step**'s deterministic pattern scan confirms clean. Demonstrates **verify-prerequisites** (policy detection), **execute-step** (write-time zero-default), and **commit-step** (pattern-scan gate).

## User Request

"Execute the plan to add a `RetryHandler` for the payment client, committing after each step."

## Plan to Execute

(abridged — full schema in `the canonical plan-file-format template`)

```markdown
# Plan: add-payment-retry-handler — retry transient payment failures
**Type**: feature
**Branch**: `1234-add-retry-handler` off `main`
**Test strategy**: test-first — 429/5xx retry behavior needs proof of each case.
**Autonomy**: checkpoint — affected tests per step.

## Scope Boundary
**May change**: payment-client retry behavior and its tests
**Expected files**: `src/client/RetryHandler.java`, `PaymentClient`, tests (advisory)
**Must not change**: public client API, other clients
**Protected zones**: none added

## Risk
- Only 429/5xx are retryable → Step 1's tests cover 4xx and 5xx; fallback: amend before Step 2.
- **Expected to break first**: Step 2 — wiring retries may change client call counts.
```

## Prerequisites Check (verify-prerequisites)

Applying **verify-prerequisites** — branch `1234-add-retry-handler` checked out from `main`, working tree clean, dependencies resolve. Comment style sampled from recently modified files:

```
src/client/PaymentClient.java      → no inline comments
src/client/HttpClientFactory.java  → one why-comment ("// keep-alive: pooling beats TLS re-handshake")
```

- Policy + exemplar recorded in plan note: `Policy: sparse, why-only, no docstrings · Exemplar: "// keep-alive: pooling beats TLS re-handshake"`.

### Step 1: Add retry handling for 429/5xx ✅

**Objective**: Retry transient payment failures with the configured backoff.
**Files**: `src/client/RetryHandler.java` (new), `test/client/RetryHandlerTest.java` (new)
**Source**: generate · n/a · behavior-equal
**Implementation**: Write RetryHandlerTest first — 429 and 5xx retry, 4xx does not — watch it fail on the missing class; add RetryHandler with the configured backoff.
**Validation**: New tests failed on the missing `RetryHandler`, then passed after it was added; handler suite green.
**Status**: ✅ Completed

Applying **place-tests** before writing code: no existing handler test home → `test/client/RetryHandlerTest.java`, mirroring the new class.

Applying **execute-step** — restated the plan note's policy, then wrote comment-minimal: code first with zero comments; added only one why-comment on the second pass:

```java
// retry only on 429/5xx — 4xx are client errors, retrying is pointless
public Response execute(Request request, int maxRetries) { ... }
```

No restating Javadoc preamble, no `// ===== Step 1` banner, no "added/generated" notes.

Applying **commit-step** — deterministic pattern scan on the staged diff (per **execution-conventions**):

```
git add src/client/RetryHandler.java test/client/RetryHandlerTest.java
git diff --cached | grep -iE '// (====|step |added|generated|fixed)|copilot|ai '   → no hits
```

- Scan clean; the single why-comment matches the recorded exemplar's density.
- Committed:

```
git commit -m "feat(client): add retry handler for payment client"
```

Commit `ab12cd3` created locally. Not pushed.

#### Plan Status After Step 1
```
Step 1 Add retry handling for 429/5xx ✅
Step 2 Wire RetryHandler into PaymentClient ⏳
```

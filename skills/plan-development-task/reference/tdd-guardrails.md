# TDD Guardrails

Rules that stop a plan from quietly abandoning test-first. Loaded by the classification, scope, and quality-check steps.

## Iron Law

```
NO BEHAVIOR CHANGE WITHOUT A FAILING TEST FIRST
```

Applies to bug fixes, features, and behavior-changing refactors.

The loop is three beats inside the unit: **RED** (the test fails for the target reason) → **GREEN** (make it pass) → **REFACTOR** (clean in place while it stays green). The third beat is executor-owned and folds into the unit — never a standalone step; skipping it for a step whose own diff left rough edges is recorded as a justification in `context.md`. A refactor that changes behavior is a new unit with its own failing test.

- Fewer, merged units are allowed when a test is still written first and watched to fail. Consolidation never means skipping the failing run.
- Skipping test creation is allowed only for non-behavioral changes — config values with no logic, type-only additions, docs, and mechanical restores or ports (see **change-provenance**) — or when the user confirms a no-test-precedent exception. Record the justification in `context.md`.

## Rationalizations to Reject

| Excuse | Reality |
|---|---|
| "Too simple to test" | Simple code breaks; the test takes seconds |
| "I'll test after" | Tests written after pass immediately — they prove nothing and cover only what you remembered |
| "Tests after achieve the same goals" | Tests-after answer "what does this do?"; tests-first answer "what should this do?" |
| "Already manually tested" | Manual testing is ad-hoc: no record, no re-run, easy to miss cases |
| "Deleting X hours is wasteful" | Sunk cost — the choice is a trusted rewrite vs. untrusted code |
| "Need to explore first" | Explore, throw the exploration away, start with TDD |
| "TDD will slow me down" | TDD catches bugs before commit; shortcuts mean debugging in production |
| "Existing code has no tests" | Check for a repo test pattern; none → ask before introducing tests; a pattern or confirmation → test-first still applies |
| "Skip TDD just this once" | Stop — this is rationalization |
| "Revert it and skip the test" | A restore needs an equality proof; a behavior change still needs its failing test |

## Red Flags — Stop and Rewrite the Plan

- A test is expected to pass the first time it runs
- A merged test-and-implement unit with no recorded failing run
- No evidence anywhere that the behavior was missing before the change
- Cleanup removes tests without replacement coverage
- `test-first` claimed for a behavior change, with no step recording a failure
- A test step placed after its implementation step as a separate phase

## Testability Is a Design Signal

Hard-to-test work is a design smell — a reason to reshape the plan, never to widen the change. Refactor only when the difficulty blocks the proof of the behavior the request names; a case the request never names does not justify one.

| Planning symptom | Design signal | Action |
|---|---|---|
| Don't know how to test it | Unclear interface | Write the wished-for API first; plan a refactor |
| Test setup is huge | Too many dependencies | Extract or inject dependencies (refactor first) |
| Must mock everything | Tight coupling | Apply **plan-refactor** only if the requested behavior cannot be proven without that seam |
| Test too complicated | Design too complicated | Simplify the interface before implementing |

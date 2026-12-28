# Test Placement

Before writing any test code for a step, decide where tests belong — check existing coverage first, then extend existing tests when possible; create a new file only when no natural home exists.

## Ordering with TDD

- `test-first`: write or extend the test first, run it, confirm it fails for the target reason, then change production code until it passes; the step's `Validation` records both runs.
- `characterization-first`: add or extend the tests against current behavior first; they pass immediately and stay green through the restructure.
- `type/config-only` or `none (mechanical)`: use the plan's stated proof; place tests only when the behavior is covered by the plan's strategy.

| Situation | Action |
|---|---|
| Behavior already covered by an existing test | Run it; add nothing unless an assertion is wrong or missing |
| Changed class/module has an existing test file | Add new test methods there (extend) |
| New behavior is a variant/edge case of an existing scenario | Add a method or parameterized case to the covering test |
| New class/component with no existing test home | Create a new test file mirroring the class (e.g., `XTest` for `X`) only when the repo has test precedent at that level; none and not requested → ask the user |
| New test is a different level than the natural existing file (unit vs integration) | Create a file at the right level |
| Existing test file is unfocused or bloated (mixed concerns) | Create a new focused test file |

## Quality bar

Assert real behavior: a test that fails only when a mock is present proves nothing. Mock assertions only for contract arguments, call counts, or ordering; run the real artifact and assert outputs, side effects, or exit codes. The planner-side bar (`plan-development-task`'s `reference/test-quality.md`) states this fully; apply it whenever the executor writes or extends tests.

Reuse the existing test's fixtures and mocks instead of duplicating setup. Extending an existing test file is a test-only change for this plan's own tests — an incidental change under the **Scope Boundary**. No repo test precedent and no request for tests → ask before creating a test harness. Record the placement decision in the step's `Status` line.

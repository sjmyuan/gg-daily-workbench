# Example: Simple Feature — Configurable Retry Settings

**Scenario**: Add configurable retry count and delay for Azure Service Bus publishing.
**Applies**: **classify-change-type** → **define-scope** → **plan-feature-implementation**

## Classification

**User request:**
> "Add configurable retry settings for our Azure Service Bus publishing — max retry count and retry delay."

Keywords "add", "configurable" → **Feature** (new configuration capability). *User confirms: ✅*

## Scope

**Agent asks:**
> 1. Defaults for retry count and delay?
> 2. Global or per message type?
> 3. Any existing configuration pattern to follow?

**User:** 3 retries, 100 ms delay. Global. Follow the existing `azure.servicebus` prefix.

**Requirement confirmed:** add `azure.servicebus.retry.max-retries` and `.delay-ms`, a `RetryConfig` class, and wire `EventPublisherImpl` to them. *User confirms: ✅*

## Generated plan.md

```markdown
# Plan: configurable-retry-settings — retry count and delay come from configuration
**Type**: feature
**Branch**: `configurable-retry-settings` off `main`
**Test strategy**: type/config-only — configuration-only change; the suite plus a startup check is the proof.
**Autonomy**: auto — config-only; the startup check is cheap enough at every step.

## Scope Boundary
**May change**: retry configuration behavior (max count, delay)
**Expected files**: `application.yaml`, `RetryConfig`, `EventPublisherImpl`, their tests (advisory)
**Must not change**: message format, other Azure Service Bus settings
**Protected zones**: none added

## Risk
- The key is read in one place → Step 1 greps for other readers; fallback: add the second site to the same unit.
- **Expected to break first**: Step 1 — an existing default may mask the new value.

## Steps

### Step 1: Bind the retry settings and publish with them ⏳
**Objective**: Defaults load when the properties are absent, overrides apply, and publishing uses them.
**Files**: `application.yaml`, `RetryConfig.java`, `EventPublisherImpl.java`, `RetryConfigTest.java`, `EventPublisherImplTest.java`
**Source**: edit · n/a · behavior-equal
**Implementation**: Failing tests first (absent properties → 3 / 100 ms; explicit overrides); add a `@ConfigurationProperties` class under the existing `azure.servicebus` prefix; replace the hardcoded retry values and delete the constants they replace.
**Validation**: New tests fail on missing properties, then pass; publisher suite green.
**Status**: ⏳ Pending
```

## Validation

- [x] Tests cover defaults and overrides — not just the happy path
- [x] `type/config-only` is the strategy, and the suite plus a startup check is the stated proof
- [x] Binding, consuming, and removing the constants share one verdict — so they share one step
- [x] Each step's validation is local and scoped; no environment or exit-gate step

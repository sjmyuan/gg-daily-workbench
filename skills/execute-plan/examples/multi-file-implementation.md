# Plan Executor: Multi-File Implementation Example

**Scenario**: A 5-step plan spans domain model, handler, adapter, publisher, and configuration layers; each behavior unit carries its own failing test first and commits once. Demonstrates **track-plan** and **execute-step**.

**Applies**: **track-plan**, **execute-step**

## User Request
"Execute the plan to add data category transformation feature"

## Plan to Execute

(abridged — full schema in `the canonical plan-file-format template`)

```markdown
# Plan: category-transformation — records carry transformed category data
**Type**: feature
**Branch**: `feature-category-transformation` off `main`
**Test strategy**: test-first — each layer's behavior needs its own failing test first.
**Autonomy**: checkpoint — affected tests per step.

## Scope Boundary
**May change**: category transformation behavior and its configuration
**Expected files**: model, handler, adapter, publisher, config, tests (advisory)
**Must not change**: existing transformation behavior, message format outside categories
**Protected zones**: none added

## Risk
- Adapter response shape may differ from domain `Category` → Step 2 tests the mapping; fallback: ask before Step 3.
- **Expected to break first**: Step 4 — published message format changes for category data.
```

No environment or exit-gate step.

## Prerequisites Check (verify-prerequisites)

Branch `feature-category-transformation` off `main` confirmed and created; dependencies resolve. **Ready** before Step 1.

### Step 1: Create Category Domain Model ✅

**Objective**: Create the Category value object with validation.
**Files**: `domain/model/Category.java` (new), `domain/model/CategoryTest.java` (new)
**Source**: generate · n/a · behavior-equal
**Implementation**: Write CategoryTest first — id/name required, parent link allowed — watch it fail on the missing class; add `Category` value object with `id`, `name`, `parentId`, rejecting blank id or name.
**Validation**: New tests failed on the missing `Category`, then passed; CategoryTest green.
**Status**: ✅ Completed · commit `a1b2c3d`

Applying **commit-step**: committed `feat(domain): add Category value object`.

### Step 2: Create Category Adapter ✅

**Objective**: Create the adapter that fetches categories from the external API.
**Files**: `infrastructure/adapter/CategoryAdapterImpl.java` (new), `infrastructure/adapter/CategoryAdapterImplTest.java` (new)
**Source**: generate · n/a · behavior-equal
**Implementation**: Write CategoryAdapterImplTest first — OData `where=id in (...)` filter and `CategoryResponse` → `Category` mapping — watch it fail on the missing class; add the adapter.
**Validation**: New tests failed on the missing `CategoryAdapterImpl`, then passed; adapter test green.
**Status**: ✅ Completed · commit `e4f5g6h7`

Applying **commit-step**: committed `feat(adapter): fetch categories from external API`.

### Step 3: Add Category Transformation Logic ✅

**Objective**: Integrate category transformation into the handler.
**Files**: `application/service/DataImportedHandler.java`, `application/service/DataImportedHandlerTest.java`
**Source**: edit · n/a · behavior-equal
**Implementation**: Extend DataImportedHandlerTest first — `record.getCategoryIds()` maps through `categoryTransformer.transformCategories(...)` into `ExternalApiData` categories — watch it fail; wire the mapping in `handle()`.
**Validation**: New handler test failed on missing category output, then passed; handler suite green.
**Status**: ✅ Completed · commit `i8j9k0l1`

Applying **commit-step**: committed `feat(handler): transform record categories`.

### Step 4: Update Event Publisher ✅

**Objective**: Add category data to published events.
**Files**: `infrastructure/externaladapter/EventPublisherImpl.java`, `infrastructure/externaladapter/EventPublisherImplTest.java`
**Source**: edit · n/a · behavior-equal
**Implementation**: Extend EventPublisherImplTest first — published event maps `data.getCategories()` to category IDs — watch it fail; update `publishDataTransformed`.
**Validation**: New publisher test failed on missing categories, then passed; publisher suite green.
**Status**: ✅ Completed · commit `m2n3o4p5`

Applying **commit-step**: committed `feat(publisher): include categories in events`.

### Step 5: Add Configuration and End-to-End Check ✅

**Objective**: Bind category mapping configuration and prove the feature end to end.
**Files**: `resources/application.yaml`, `infrastructure/config/CategoryMappingConfig.java` (new), `infrastructure/config/CategoryMappingConfigTest.java` (new), `presentation/CategoryTransformationIntegrationTest.java` (new)
**Source**: edit · n/a · behavior-equal
**Implementation**: Write configuration tests first — defaults and overrides for `category.mapping.{enabled, default-locale, fetch-hierarchy}` — plus a MockMvc integration test posting two category ids; watch them fail; add the YAML and `@ConfigurationProperties` class.
**Validation**: Config tests failed on missing binding, then passed; integration test returns 200 with two mapped categories; affected suites green.
**Status**: ✅ Completed · commit `q6r7s8t9`

Applying **commit-step**: committed `feat(config): bind category mapping and cover transformation end to end`.

## Final Plan Status

**Status**: Steps 1–5 ✅

## Completion Summary

✅ All 5 steps completed; one commit per step (5 commits); each step's local validation is recorded.

**Files Changed**:
- Created: 7 · Modified: 5 · Total: 12

The plan file and context file are kept as the permanent record; git and the PR carry the history.

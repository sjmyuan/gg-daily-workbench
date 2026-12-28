# Plan Executor: Long Plan Execution Example

**Scenario**: A 10-step authentication feature plan requires context preservation across many steps; each step is tracked and kept current throughout. Demonstrates **track-plan** and **execute-step** on a long plan.

**Applies**: **track-plan**, **execute-step**

## User Request
"Execute the comprehensive plan to add user authentication and authorization system"

## Plan to Execute

(abridged — full schema in `the canonical plan-file-format template`)

```markdown
# Plan: user-authentication — register, log in, and authorize requests with JWT
**Type**: feature
**Branch**: `feature-user-auth` off `main`
**Test strategy**: test-first — every auth behavior unit carries its failing test first.
**Autonomy**: checkpoint — affected tests per step.

## Scope Boundary
**May change**: authentication and authorization behavior and its configuration
**Expected files**: domain, services, repositories, security config, controller, tests (advisory)
**Must not change**: endpoints outside `/api/auth`, other modules' persistence schema
**Protected zones**: none added

## Risk
- Token expiry and filter rejection share one validator → Step 4 pins both; fallback: split the unit.
- **Expected to break first**: Step 10 — filter ordering in security config may change endpoint responses.
```

**verify-prerequisites**: branch `feature-user-auth` off `main` confirmed and created; dependencies resolve. Each ✅ step commits per **commit-step** — one logical change, hash in the step's `Status`.

### Step 1: Create Domain Models ✅
**Objective**: Model User, Role, and Permission with their links and required fields.
**Files**: `domain/model/User.java`, `Role.java`, `Permission.java`, `domain/model/DomainModelTest.java`
**Source**: generate · n/a · behavior-equal
**Implementation**: Write DomainModelTest first — required fields and role-permission links — watch it fail on missing classes; add the entities.
**Validation**: New tests failed on the missing model classes, then passed; domain suite green.
**Status**: ✅ Completed · commit `a1b2c3d`

### Step 2: Create User and Role Repositories ✅
**Objective**: Persist and query users and roles.
**Files**: `infrastructure/persistence/UserRepository.java`, `RoleRepository.java`, `RepositoryTest.java`
**Source**: generate · n/a · behavior-equal
**Implementation**: Write RepositoryTest first — `findByUsername`, `findByEmail`, `existsByUsername`, `existsByEmail`, role persistence — watch it fail on the missing interfaces; add both Spring Data repositories.
**Validation**: Repository slice tests failed on the missing interfaces, then passed.
**Status**: ✅ Completed · commit `e4f5g6h7`

### Step 3: Implement JWT Token Generation ✅
**Objective**: Sign a 24h HS256 token with subject and username/roles claims.
**Files**: `application/service/JwtTokenGenerator.java`, `JwtTokenGeneratorTest.java`
**Source**: generate · n/a · behavior-equal
**Implementation**: Write JwtTokenGeneratorTest first for claims, subject, and expiry; watch it fail on the missing class; add `generate(User)`.
**Validation**: Token-generation tests failed on the missing class, then passed.
**Status**: ✅ Completed · commit `i8j9k0l1`

### Step 4: Implement JWT Token Validation ✅
**Objective**: Parse and verify tokens, rejecting invalid or expired input.
**Files**: `application/service/JwtTokenValidator.java`, `JwtTokenValidatorTest.java`
**Source**: generate · n/a · behavior-equal
**Implementation**: Write JwtTokenValidatorTest first — valid, invalid, expired, tampered tokens plus claims extraction; watch it fail; add `validate(token)` and `getClaims`.
**Validation**: Validation tests failed on the missing class, then passed; expired and tampered cases rejected.
**Status**: ✅ Completed · commit `m2n3o4p5`

### Step 5: Configure Password Encoding ✅
**Objective**: Provide a BCrypt(12) password encoder bean.
**Files**: `infrastructure/config/SecurityConfig.java`, `infrastructure/config/SecurityConfigTest.java`
**Source**: edit · n/a · behavior-equal
**Implementation**: Write SecurityConfigTest first asserting the encoder bean encodes and matches a password with strength 12; watch it fail on the missing bean; add the bean.
**Validation**: Encoder test failed on the missing bean, then passed.
**Status**: ✅ Completed · commit `q6r7s8t9`

### Step 6: Implement User Registration Logic ✅
**Objective**: Reject duplicate usernames, encode passwords, and save users.
**Files**: `application/service/UserRegistrationService.java`, `UserRegistrationServiceTest.java`
**Source**: generate · n/a · behavior-equal
**Implementation**: Write UserRegistrationServiceTest first — duplicate username rejected, password encoded, user saved — watch it fail on the missing class; add the service.
**Validation**: Registration tests failed on the missing service, then passed.
**Status**: ✅ Completed · commit `u0v1w2x3`

### Step 7: Implement Login Logic ✅
**Objective**: Authenticate credentials and return a generated token.
**Files**: `application/service/AuthenticationServiceImpl.java`, `AuthenticationServiceImplTest.java`
**Source**: generate · n/a · behavior-equal
**Implementation**: Write AuthenticationServiceImplTest first — valid credentials return a token, invalid throw `InvalidCredentialsException` — watch it fail; add `login`.
**Validation**: Login tests failed on the missing service, then passed.
**Status**: ✅ Completed · commit `y4z5a6b7`

### Step 8: Create Authorization Filter ✅
**Objective**: Validate bearer tokens and populate the security context.
**Files**: `infrastructure/security/JwtAuthorizationFilter.java`, `JwtAuthorizationFilterTest.java`
**Source**: generate · n/a · behavior-equal
**Implementation**: Write JwtAuthorizationFilterTest first — valid token sets `SecurityContextHolder`, missing/invalid/expired token does not, claims extracted — watch it fail on the missing class; add the filter.
**Validation**: Filter tests failed on the missing class, then passed.
**Status**: ✅ Completed · commit `c8d9e0f1`

### Step 9: Add Authentication Endpoints ✅
**Objective**: Expose registration and login over HTTP.
**Files**: `presentation/AuthenticationController.java`, `presentation/AuthenticationControllerIntegrationTest.java`
**Source**: generate · n/a · behavior-equal
**Implementation**: Write the MockMvc integration test first — `POST /api/auth/register` and `POST /api/auth/login` return the expected responses — watch it fail on the missing controller; add the endpoints.
**Validation**: Endpoint integration tests failed on the missing controller, then passed.
**Status**: ✅ Completed · commit `g2h3i4j5`

### Step 10: Enforce Authorization End to End ✅
**Objective**: Permit `/api/auth/**`, authenticate other endpoints, and register the JWT filter.
**Files**: `infrastructure/config/SecurityConfig.java`, `presentation/AuthorizationIntegrationTest.java`
**Source**: edit · n/a · behavior-equal
**Implementation**: Write AuthorizationIntegrationTest first — a protected endpoint rejects missing/invalid tokens and accepts a valid token; watch it fail; configure Spring Security and add the filter before `UsernamePasswordAuthenticationFilter`.
**Validation**: Authorization tests failed before the config, then passed; protected endpoints require authentication.
**Status**: ✅ Completed · commit `k6l7m8n9`

All 10 steps completed ✅ — 10 commits; each step's local validation is recorded.
The step list was kept current after every step, so the run resumes cleanly if interrupted.
The plan file and context file are kept as the permanent record; git and the PR carry the history.

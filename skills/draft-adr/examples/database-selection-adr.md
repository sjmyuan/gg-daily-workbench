# Example: Compiled ADR — Database Selection (heavy tier)

**Scenario**: **compile-adr** output for the database-selection walkthrough — a full template instance, Option 1 complete, Options 2–3 abridged. Input walkthrough in [database-selection.md](database-selection.md).

```markdown
# 2026-07-04-Database-Selection-for-Order-Management-Service

* Status: draft
* Owners: Alice (Tech Lead)
* Date: 2026-07-04

## Context and Problem Statement

**Problem:** Which managed database serves order history and ACID payments within budget?

The service handles ~10,000 orders/day on GCP and needs complex order-history queries with ACID payment writes. ACID writes, sub-100ms lookups, and a ≤$400/month budget rarely hold together on managed GCP services. Which one satisfies all three?

![C4 context: customer, order service, database candidate, payment processor, GCP IAM, with volumes and protocols](diagrams/context.png)

## Decision Outcome

**Chosen:** "Option 1: Cloud SQL for PostgreSQL" — passes all three hard constraints; $380/month and zero ramp-up.
**Start here:** `C1` — add the PostgreSQL driver, then `C2` datasource config.
**Revisit when:** order volume passes 100K/day — the vertical ceiling forces a migration decision.

![Target state: order service on Cloud SQL PostgreSQL; PgBouncer NEW, read replica NEW](diagrams/solution.png)

## Consequences

**Trade-off:** manual scaling work at 10× growth for lower cost and zero ramp-up.

### Risks

* Connection pooling needed past ~50 concurrent writes; replicas lag on history reads
* Vertical ceiling forces migration at 10× growth

### Security

* Cloud SQL supports IAM, private IP, encryption in transit and at rest; encrypt customer PII at the application layer before storage

## Decision Drivers

* `HC 1` ACID payment writes — 100% atomic rollback
* `HC 2` Lookup latency — p99 < 100ms at 10K orders/day
* `HC 3` GCP integration — managed, private-IP reachable
* `SP 1` PostgreSQL expertise — no training before launch
* `SP 2` Cost — ≤ $400/month invoiced
* `SP 3` Managed operations — GCP handles patching and backups

## Considered Options

* Option 1: Cloud SQL for PostgreSQL
* Option 2: Cloud Spanner
* Option 3: Firestore

| Driver | Option 1: Cloud SQL for PostgreSQL | Option 2: Cloud Spanner | Option 3: Firestore |
|---|---|---|---|
| `HC 1` ACID payment writes | ✅ full transactions | ✅ full transactions | ❌ no cross-collection txns |
| `HC 2` p99 < 100ms | ✅ 40ms | ✅ 38ms | ⚠️ 55ms, joins in app |
| `HC 3` GCP integration | ✅ native | ✅ native | ✅ native |
| `SP 1` PostgreSQL expertise | ✅ 4 of 6 | ❌ none | ⚠️ partial |
| `SP 2` ≤ $400/month | ⚠️ $380 | ❌ $600+ | ✅ $120 |
| `SP 3` Managed operations | ✅ | ✅ | ✅ |

## Evaluation of the Options

### Option 1: Cloud SQL for PostgreSQL

#### Verdict

Recommended — passes `HC 1`–`HC 3`; cheapest zero-ramp-up fit.

#### What it is

A fully managed PostgreSQL instance on GCP, reached over private IP by a single Spring Boot service.

#### How it works

1. Service connects over JDBC through a sidecar connection pooler.
2. Payment writes run as one PostgreSQL transaction against the `payments` schema; order-history reads hit the primary, replica reads serve reporting.

#### Driver impact

| Driver | Mark | Measured value | Evidence | Confidence |
|---|---|---|---|---|
| `HC 1` ACID payment writes | ✅ | Full transaction support | PostgreSQL docs, rollback test | verified |
| `SP 2` ≤ $400/month | ⚠️ | $380/month | GCP calculator | inferred |

*(HC 2, HC 3, SP 1, SP 3 rows abridged — they carry the matrix marks. The Concerns table is omitted; its seven rows follow **reference/adr-template.md**.)*

#### Pros and Cons

| Driver | Mark | Mechanism in this repo | Failure or limit it introduces | Evidence |
|---|---|---|---|---|
| `HC 1` ACID payment writes | ✅ | Planned `PaymentService` commits in one `@Transactional` on `payments` | Single primary; no multi-region writes | PostgreSQL docs, rollback test |
| `SP 2` ≤ $400/month | ⚠️ | $380 for 1 primary; +$240 per replica | Second replica breaks the budget | GCP calculator |

#### Tech Details

Greenfield: no service code exists, so each diff is added-only and every entry stays **unverified** until the first build.

1. **`C1` — `build.gradle` dependencies** (unverified) — Current: JPA and H2 declared, no PostgreSQL driver. How: add the driver to `implementation`.
   ```diff
   diff --git a/build.gradle b/build.gradle
   --- a/build.gradle
   +++ b/build.gradle
   @@ -18,1 +18,2 @@ dependencies {
        implementation 'org.springframework.boot:spring-boot-starter-data-jpa'
   +    implementation 'org.postgresql:postgresql:42.7.4'
   ```
2. **`C2` — `application.yml` datasource block** (unverified) — Current: `spring` carries `application.name` only. How: insert the `spring.datasource` block — url `jdbc:postgresql://${DB_HOST}:5432/orders`, credentials from Secret Manager, pool at 20. *(Diff omitted here — same insert-into-block shape as `C1`'s, quoted against the real `spring:` lines; full contract: **reference/option-tech-details-guide.md**.)*
3. **`C3` — `db/migration/V1__orders.sql`** (unverified, new file)
   ```diff
   diff --git a/db/migration/V1__orders.sql b/db/migration/V1__orders.sql
   new file mode 100644
   --- /dev/null
   +++ b/db/migration/V1__orders.sql
   @@ -0,0 +1,3 @@
   +CREATE TABLE orders (id BIGSERIAL PRIMARY KEY, customer_id BIGINT NOT NULL, total_cents BIGINT NOT NULL, created_at TIMESTAMPTZ NOT NULL DEFAULT now());
   +CREATE TABLE payments (id BIGSERIAL PRIMARY KEY, order_id BIGINT NOT NULL REFERENCES orders(id), status TEXT NOT NULL);
   +CREATE INDEX orders_customer_created ON orders (customer_id, created_at);
   ```

**Config:** `spring.datasource.*` + PostgreSQL driver. **Tests:** add `OrderRepositoryIT` against a Testcontainers PostgreSQL. **Data changes:** schema creation only.

### Option 2: Cloud Spanner

**Verdict:** Dropped — fails `SP 1` (no experience) and `SP 2` ($600+/month). **What it is:** planned `OrderRepository` datasource on Spanner via its JDBC driver — `ReadWriteTransaction` per payment, external consistency, no app-side sharding. *(Driver impact, Concerns, Pros and Cons, Tech Details omitted; they follow Option 1's card shape.)*

### Option 3: Firestore

**Verdict:** Dropped — fails `HC 1`: no cross-collection transactions. **What it is:** planned `OrderRepository` as Firestore documents via the Spring Cloud GCP Firestore starter — `orders` and `payments` live as separate documents, so a payment can diverge from its order on failure. *(Driver impact, Concerns, Pros and Cons, Tech Details omitted; they follow Option 1's card shape.)*

## Implementation Plan

**Order:** `C1` → `C2` → `C3`; safe to stop after `C2` — schema lands with the first test run.
**Prerequisites:** Cloud SQL instance and replica provisioned, database created, Secret Manager entry for credentials, pooler sidecar in the deployment. **New files:** `V1__orders.sql`.

| ID | Change | Location | Depends on | Verify | Rollback |
|---|---|---|---|---|---|
| `C1` | PostgreSQL driver | `build.gradle` | — | `./gradlew dependencies` resolves 42.7.4 | Revert commit |
| `C2` | Datasource config | `application.yml` | `C1` | `OrderRepositoryIT` connects | Revert commit |
| `C3` | Initial schema | `db/migration/V1__orders.sql` | `C2` | Flyway migrates on boot; `OrderRepositoryIT` passes | Snapshot restore; drop schema pre-go-live only |
```

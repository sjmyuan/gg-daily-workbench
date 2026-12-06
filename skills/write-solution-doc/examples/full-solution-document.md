# Example: Full Solution Document Workflow

**Scenario**: A user has a finalized microservices-migration decision and wants a complete nine-section document, starting from scratch with no pre-existing content.

**Applies**: `clarify-business-context`, `draw-c4-topology`, `structure-solution-doc` in detail; other capabilities truncated.

---

## Input (User's Initial Prompt)

> We're migrating our monolith (MonolithMart) to microservices ("ShopMesh") for scale and team autonomy. Constraints: Black Friday (5 months), PCI-DSS, ≤30 min downtime. Write the solution document?

---

## clarify-business-context

**Assistant output** (per **interview-protocol**):

> **Q1**: Who are the key stakeholders for ShopMesh?

*User answers: VP Eng (sponsor), 3 engineering teams (Orders, Catalog, Payments), PM Sarah Chen.*

> **Q2**: What's the scope boundary — what moves to ShopMesh, what stays?

*User answers: Orders, Catalog, Payments move; accounts, reviews, recommendations stay on MonolithMart.*

> **Q3**: What alternatives were considered, and why microservices?

*User answers: Modular monolith and vertical scaling; microservices chosen for independent deployability and team autonomy.*

**Summary output**:

> **Problem**: MonolithMart cannot scale to 10x order volume; teams block each other's deploys.
> **Solution**: ShopMesh — microservices for Orders, Catalog, Payments; accounts, reviews, recs stay on the monolith.
> **Rationale**: Microservices over modular monolith and vertical scaling, for independent deployability.
> **Constraints**: Live before Black Friday (5 months), PCI-DSS, ≤30min migration downtime.
> **Stakeholders**: VP Eng (sponsor), 3 eng teams, PM Sarah Chen.
>
> Does this look correct? Shall I proceed to system topology?

---

## draw-c4-topology

**After clarifying questions per **interview-protocol**...**

**C2 Container Diagram output**:

```mermaid
C4Container
    title ShopMesh C2 — Container Diagram

    Person(customer, "Customer", "Online shopper")
    Person(admin, "Admin", "Store administrator")

    System_Boundary(shopmesh, "ShopMesh") {
        Container(order_svc, "Order Service", "Go", "Manages order lifecycle")
        Container(catalog_svc, "Catalog Service", "Go", "Product catalog and inventory")
        Container(payment_svc, "Payment Service", "Java", "Payment processing (PCI-DSS)")
        ContainerDb(order_db, "Order DB", "PostgreSQL", "Order data")
        ContainerDb(catalog_db, "Catalog DB", "PostgreSQL", "Product and inventory data")
        ContainerDb(payment_db, "Payment DB", "PostgreSQL", "Payment records (encrypted)")
        Container(api_gw, "API Gateway", "Kong", "Routes, auth, rate limiting")
    }

    System_Ext(monomart, "MonolithMart", "Legacy monolith (accounts, reviews, recs)")
    System_Ext(pay_gw, "Payment Gateway", "Stripe")

    Rel(customer, api_gw, "shops", "HTTPS")
    Rel(admin, api_gw, "manages", "HTTPS")
    Rel(api_gw, order_svc, "gRPC")
    Rel(api_gw, catalog_svc, "gRPC")
    Rel(api_gw, payment_svc, "gRPC")
    Rel(order_svc, order_db, "SQL")
    Rel(catalog_svc, catalog_db, "SQL")
    Rel(payment_svc, payment_db, "SQL")
    Rel(order_svc, catalog_svc, "checks inventory", "gRPC")
    Rel(order_svc, payment_svc, "processes payment", "gRPC")
    Rel(payment_svc, pay_gw, "charges", "HTTPS")
    Rel(order_svc, monomart, "syncs account data", "REST")
    Rel(catalog_svc, monomart, "syncs reviews", "REST")
```

> **C2 takeaway**: Three services behind a Kong gateway, each owning its PostgreSQL database; the legacy MonolithMart remains for accounts and reviews.

[...user confirms, then the C3 Component diagram for Order Service follows...]

---

## structure-solution-doc

**Final compilation after all capabilities are confirmed:**

```markdown
# Solution Document: ShopMesh

## 1. Business Context & Solution Background
**Takeaway:** Microservices replace the monolith to unblock scaling and team autonomy.

MonolithMart cannot scale to 10x order growth, and teams deploy on coupled schedules.
ShopMesh splits Orders, Catalog, and Payments into independently deployable services; accounts, reviews, and recommendations stay on the monolith.

## 2. System Topology (C4 Model)
**Takeaway:** Three Go/Java services behind a Kong gateway, each owning its database.

### 2.1 C2 — Container Diagram
[C2 Mermaid diagram — `C4Container`, as produced in draw-c4-topology]

### 2.2 C3 — Component Diagram
[C3 Mermaid diagram — `C4Component` for the Order Service]

## 3. Interaction Details
**Takeaway:** Checkout, inventory sync, and refund logic drive all cross-service calls.

*(abridged — full diagram set in [c4-and-interaction-diagrams.md](c4-and-interaction-diagrams.md))*

### 3.1 Checkout Flow
[Sequence diagram — Order → Catalog → Payment → confirmation]

### 3.2 Inventory Sync Flow
[Sequence diagram — Catalog → Inventory, periodic sync]

### 3.3 Refund Process Flow
[Flowchart — partial vs. full refund with eligibility checks]

## 4. API / Event Schema
**Takeaway:** gRPC for internal calls; Avro/Kafka events for the order lifecycle.

*(abridged — full contract set in [api-contracts.md](api-contracts.md))*

### 4.1 Order Service — Create Order
| Field | Value |
|---|---|
| Endpoint | `POST /api/v1/orders` |
| Auth | OAuth2 Bearer token |
| Rate limit | 100 req/s |
| Idempotency | `Idempotency-Key` required |

**Request**:
```json
{
  "customer_id": "cu_88213",
  "items": [{ "sku": "SKU-001", "qty": 2 }],
  "currency": "USD"
}
```

**Response (201)**:
```json
{
  "order_id": "ord_7f3a2b",
  "status": "CREATED",
  "total": 5998,
  "currency": "USD",
  "created_at": "2026-11-30T09:14:22Z"
}
```

### 4.2 Event — `order.created.v1`
| Field | Value |
|---|---|
| Format | Avro (Confluent Schema Registry) |
| Partitioning key | `order_id` |
| DLQ | `orders.dlq` after 3 retries |

**Example value** (JSON rendering):
```json
{
  "event_id": "9c1d84f2-6b7a-4c31-9e02-1a5d7f8b3c21",
  "order_id": "ord_7f3a2b",
  "total": 5998,
  "schema_version": "1.0.0"
}
```

## 5. Related Documents
**Takeaway:** One RFC and one ADR define the current and target designs.

| Title | Type | Link | Relevance |
|---|---|---|---|
| MonolithMart Architecture RFC | RFC | `docs/rfc/monolithmart.md` | Current system design |
| Microservices Migration ADR | ADR | `docs/adr/014-shopmesh.md` | Decision to split Orders/Catalog/Payments |

## 6. External Dependencies
**Takeaway:** Payment availability is the critical dependency.

| System | Description | Owning Team | Contact | SLA | Fallback |
|---|---|---|---|---|---|
| Stripe | Primary payment processor (cards, wallets) | Payments Infra | payments@company.com | 99.99% | Retry with backoff; queue charges |
| MonolithMart | Legacy accounts, reviews, recommendations | Core Platform | core@company.com | 99.9% | Serve cached account/review data |

## 7. Maintainers
**Takeaway:** Each service has one owning team and a backup contact.

| Component | Owning Team | Primary Contact | Secondary Contact |
|---|---|---|---|
| Order Service | Orders | A. Kim | S. Wu |
| Catalog Service | Catalog | R. Diaz | L. Chen |
| Payment Service | Payments | M. Torres | N. Patel |

## 8. RAID Analysis
**Takeaway:** Stripe API deprecation and the downtime window are the top risks.

### 8.1 Risks
| ID | Description | Impact | Probability | Mitigation | Owner | Status |
|---|---|---|---|---|---|---|
| R1 | Stripe API v2 deprecation before launch | High | Medium | Migrate to v3 client before code freeze | Payments | Open |
| R2 | Migration downtime exceeds the 30-minute limit | High | Medium | Dry-run cutover; tested rollback plan | Platform | Open |

### 8.2 Assumptions
| ID | Description | Impact | Mitigation / Validation | Owner | Status |
|---|---|---|---|---|---|
| A1 | Peak volume ≤ 2x current within 12 months | High | Load-test at 2x before Black Friday | Orders | Needs Validation |

### 8.3 Issues
| ID | Description | Impact | Resolution Plan | Owner | Status |
|---|---|---|---|---|---|
| I1 | Inventory contract between Order and Catalog unresolved | Medium | Finalize gRPC schema this week | Orders/Catalog | In Progress |

### 8.4 Dependencies
| ID | Description | Impact | Owner / Team | Expected Date | Status |
|---|---|---|---|---|---|
| D1 | Core Platform exposes the account-sync API | High | Core Platform | 3 weeks | Committed |

## 9. RACI Matrix
**Takeaway:** the Orders Team is accountable for the core delivery.

| Task / Decision | Orders | Catalog | Payments | Platform | PM |
|---|---|---|---|---|---|
| Define API contracts | R/A | R | R | C | I |
| Implement order service | R/A | I | C | C | I |
| PCI-DSS sign-off | C | I | R | C | A |

**Legend**: R = Responsible, A = Accountable, C = Consulted, I = Informed
```

> **Brief**: §2 one DB per service, §8 R1/R2; predict — §6 queue fallback fails past 30 min; check — §3.1 names §4.1's `Idempotency-Key`. Full contract set: [api-contracts.md](api-contracts.md).
> The complete solution document is above. Would you like me to refine any section?

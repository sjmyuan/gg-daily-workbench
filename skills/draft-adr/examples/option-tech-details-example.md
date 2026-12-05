# Example: Tech Details Per Option — Inter-Service Communication

**Scenario**: Drafting the "Inter-service communication" ADR from a payment-monolith spike; **detail-options-tech** renders each option's target state and grounded change set before the user chooses. **Applies**: `detail-options-tech` (inside `evaluate-options`), rendered by `compile-adr`. Hunk contexts abridged; every shown line is the real file's.

**Options**: 1 Synchronous REST, 2 Async events (Kafka), 3 Hybrid (REST queries, event commands; omitted — it composes the two shapes below).

### Evidence map (from the spike)

| Location | Symbol | Role |
|---|---|---|
| `PaymentOrchestrator.java:142` | `processPayment(Order)` | In-process calls to bank transfer + wallet credit |
| `BankTransferService.java:88` | `transfer(TransferRequest)` | Bank-transfer DB writes |
| `WalletService.java:120` | `credit(WalletCredit)` | Wallet-credit DB writes |

Current state: one monolith; `PaymentOrchestrator` calls both services in-process.

## Option 1: Synchronous REST

```mermaid
C4Container
  Container(api, "API Gateway", "Kong", "Routes requests")
  Container(pay, "Payment Service [CHANGED]", "Spring Boot", "REST client to both services")
  Container(bt, "Bank Transfer Service [CHANGED]", "Spring Boot", "Exposes REST /transfer")
  Container(w, "Wallet Service [CHANGED]", "Spring Boot", "Exposes REST /credit")
  ContainerDb(db, "Payment DB", "PostgreSQL", "Shared store, owned by payment")
  Rel(pay, bt, "POST /transfer (new)", "REST, sync, p99 250ms")
  Rel(pay, w, "POST /credit (new)", "REST, sync, p99 150ms")
```

```mermaid
sequenceDiagram
  participant PS as Payment Service
  participant BTS as Bank Transfer Service
  PS->>BTS: POST /transfer (new)
  BTS-->>PS: 201 Created
  Note over PS,BTS: timeout 3s → one retry → fail the payment
```

**Code changes:**

1. **`C1` — `BankTransferService.java:88` `transfer(TransferRequest)`** (verified) — Current: plain method, called only in-process. How: annotate the class, add a thin REST wrapper delegating to `transfer`.
   ```diff
   diff --git a/src/main/java/com/pay/BankTransferService.java b/src/main/java/com/pay/BankTransferService.java
   --- a/src/main/java/com/pay/BankTransferService.java
   +++ b/src/main/java/com/pay/BankTransferService.java
   @@ -1,2 +1,4 @@
   +@RestController
   +@RequestMapping("/transfer")
    @Service
    public class BankTransferService {
   @@ -88,5 +92,10 @@ public void transfer(TransferRequest req) {
   +  @PostMapping
   +  public void transferEndpoint(@RequestBody TransferRequest req) {
   +    transfer(req);
   +  }
   ```
2. **`C2` — `PaymentOrchestrator.java:142` `processPayment(Order)`** (verified) — Current: `bankTransferService.transfer(req)` — direct in-process call. How: replace with a REST client call to the configured service URL.
   ```diff
   diff --git a/src/main/java/com/pay/PaymentOrchestrator.java b/src/main/java/com/pay/PaymentOrchestrator.java
   --- a/src/main/java/com/pay/PaymentOrchestrator.java
   +++ b/src/main/java/com/pay/PaymentOrchestrator.java
   @@ -142,1 +142,1 @@ public class PaymentOrchestrator {
   -    bankTransferService.transfer(req);
   +    restTemplate.postForObject(btUrl + "/transfer", req, Void.class);
   ```
3. **`C3` — `application.yml:52` `payment.services`** (inferred: shape read, new value) — Current: block exists with no bank-transfer URL. How: add the URL under the existing block.
   ```diff
   diff --git a/src/main/resources/application.yml b/src/main/resources/application.yml
   --- a/src/main/resources/application.yml
   +++ b/src/main/resources/application.yml
   @@ -52,2 +52,3 @@ payment:
      services:
   +    bank-transfer: http://bank-transfer:8080
   ```

**New files:** none. **Config / dependencies:** covered by `C3`; `spring-web` already in `pom.xml:21` (verified). **Tests:** add `PaymentOrchestratorIT` asserting the HTTP hop. **Data changes:** none.

## Option 2: Async events (Kafka)

```mermaid
C4Container
  Container(api, "API Gateway", "Kong", "Routes requests")
  Container(pay, "Payment Service [CHANGED]", "Spring Boot", "Publishes payment commands")
  Container(kafka, "Kafka [NEW]", "Event bus", "payment-commands topic, 3 partitions")
  Container(bt, "Bank Transfer Service [CHANGED]", "Spring Boot", "Consumes transfer commands")
  Container(w, "Wallet Service [CHANGED]", "Spring Boot", "Consumes credit commands")
  ContainerDb(db, "Payment DB", "PostgreSQL", "Shared store, owned by payment")
  Rel(pay, kafka, "publish PaymentCommand (new)", "async")
  Rel(kafka, bt, "deliver PaymentCommand (new)", "async, at-least-once")
```

```mermaid
sequenceDiagram
  participant PS as Payment Service
  participant K as Kafka
  participant BTS as Bank Transfer Service
  PS->>K: publish PaymentCommand
  PS-->>PS: 202 Accepted
  K->>BTS: deliver PaymentCommand
  Note over K,BTS: consumer failure → retry, then dead-letter topic
```

**Code changes:**

1. **`C1` — `pom.xml:21` dependencies** (verified: no Kafka present) — How: add the Spring Kafka starter dependency.
   ```diff
   diff --git a/pom.xml b/pom.xml
   --- a/pom.xml
   +++ b/pom.xml
   @@ -21,4 +21,8 @@
   +  <dependency>
   +    <groupId>org.springframework.kafka</groupId>
   +    <artifactId>spring-kafka</artifactId>
   +  </dependency>
   ```
2. **`C2` — `PaymentOrchestrator.java:142` `processPayment(Order)`** (verified) — Current: `bankTransferService.transfer(req)` — direct in-process call. How: publish a command event; the response becomes `202 Accepted`.
   ```diff
   diff --git a/src/main/java/com/pay/PaymentOrchestrator.java b/src/main/java/com/pay/PaymentOrchestrator.java
   --- a/src/main/java/com/pay/PaymentOrchestrator.java
   +++ b/src/main/java/com/pay/PaymentOrchestrator.java
   @@ -142,1 +142,1 @@ public class PaymentOrchestrator {
   -    bankTransferService.transfer(req);
   +    kafkaTemplate.send("payment-commands", new PaymentCommand(order));
   ```
3. **`C3` — `BankTransferService.java:88` `transfer(TransferRequest)`** (verified) — How: add a listener that delegates to the existing `transfer`.
   ```diff
   diff --git a/src/main/java/com/pay/BankTransferService.java b/src/main/java/com/pay/BankTransferService.java
   --- a/src/main/java/com/pay/BankTransferService.java
   +++ b/src/main/java/com/pay/BankTransferService.java
   @@ -88,5 +88,10 @@ public class BankTransferService {
   +  @KafkaListener(topics = "payment-commands")
   +  public void onPaymentCommand(PaymentCommand cmd) {
   +    transfer(cmd.toRequest());
   +  }
   ```
4. **`C4` — `application.yml:10` `spring` block** (inferred: shape read, new key) — Current: `application.name` only. How: add the broker address under the existing `spring` block.
   ```diff
   diff --git a/src/main/resources/application.yml b/src/main/resources/application.yml
   --- a/src/main/resources/application.yml
   +++ b/src/main/resources/application.yml
   @@ -10,2 +10,4 @@ spring:
   +  kafka:
   +    bootstrap-servers: kafka:9092
   ```

**New files:** `PaymentCommand` DTO — **unverified**, flagged for follow-up. **Config / dependencies:** covered by `C1` (starter) and `C4` (config key). **Tests:** add a consumer test and a dead-letter assertion. **Data changes:** none.

*(Option 3: Hybrid omitted — it composes the two shapes above; its change set interleaves `C1`–`C4` of the same files.)*

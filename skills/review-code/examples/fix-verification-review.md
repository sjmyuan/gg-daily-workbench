````markdown
# Example: Fix Verification Review

**Scenario**: The author returned fixes for the four findings of the prior review (see [diff-commit-review.md](diff-commit-review.md)) — issue #234, duplicate product events.

**Applies**: **verifying-fixes**

## Fix Verification

| Prior finding | Severity | Status | Evidence |
|---|---|---|---|
| Dedup Set grows for the lifetime of the process | 🚫 Blocker | resolved | Bounded Caffeine cache at `src/events/EventPublisherImpl.java:27` — `maximumSize(100_000)`, `expireAfterWrite(1h)` |
| Duplicates are dropped silently | 🔴 Major | resolved | `log.warn` plus `duplicate` counter at `src/events/EventPublisherImpl.java:76` |
| No regression test for the duplicate path | 🔴 Major | resolved | `shouldNotPublishDuplicateEventsWithSameMessageId` at `src/events/EventPublisherImplTest.java:118` asserts one send |
| Guard is instance-local, so replicas still duplicate | 🟡 Minor | partially resolved | `deploy/values.yaml:18` pins `replicas: 1` — shared-store idempotency still deferred |

---

## Code Review Summary

**Scope**: Fix commit for the four findings of the prior review — dedup cache, observability, regression test
**Focus Areas**: Delta verification, memory bounds, idempotency window, new defects from the fix
**Reviewed**: 3 files, +24/-9 — `src/events/EventPublisherImpl.java` (+14/-6), `src/events/EventPublisherImplTest.java` (+9/-2), `deploy/values.yaml` (+1/-1)
**Overall Assessment**: All blocking findings genuinely resolved; one minor follow-up on the dedup window
**Ready to merge?**: Yes — every prior Blocker and Major carries fix evidence; the expiry-window confirmation is a follow-up, not a merge condition
**Repo expertise**: `AGENTS.md` — Caffeine is the approved cache library
**Open challenges**: 0 open, 0 blocking · **Unverified referents**: 0

---

## Findings

> Severity legend: 🚫 Blocker = must fix before merge · 🔴 Major = should fix · 🟡 Minor = nice to fix · 🟢 Nit = polish · ⚠️ Inconsistency = decision required

### 🟡 Minor Issues

#### Dedup window may be shorter than the broker's redelivery delay
- **File**: `src/events/EventPublisherImpl.java:29`
- **Confidence**: Needs runtime check
```java
29 │   .expireAfterWrite(Duration.ofHours(1))
```
- **Issue**: A message redelivered more than one hour after its first publish falls outside the dedup window and is published again — the original bug, narrowed to delayed redeliveries.
- **Impact**: Under a non-default broker configuration with long redelivery delays, duplicates reappear silently.
- **Recommendation**: Confirm the broker's maximum redelivery delay against the window; either raise the TTL to exceed it or enforce idempotency on the consumer side. Validate with a redelivered-after-TTL integration test.

---

## Failure Modes Checked

| Mode | Change under test | Result |
|---|---|---|
| Retry / duplicate | Same `messageId` published twice | verified — second publish skipped, regression test at `EventPublisherImplTest.java:118` |
| Scale | Bounded cache under sustained load | verified — `maximumSize(100_000)` caps heap growth at ~12 MB |
| Concurrency | Two threads publish the same ID | verified — `Cache.asMap().putIfAbsent` is atomic at `EventPublisherImpl.java:44` |
| Expiry / window | Redelivery after TTL | not verified — see minor finding above |

---

## Risks & Assumptions
- Assumes the production publish rate stays under the eviction ceiling — `maximumSize(100_000)` evicts at ~28 IDs/s sustained
- Assumes `replicas: 1` is intentional for this service — a later scale-out reopens the deferred instance-local finding

---

## Recommended Next Steps
1. Confirm broker redelivery delay and close the expiry-window finding (minor — follow-up)
2. Reopen the shared-idempotency decision before any scale-out (minor — deferred, tracked in issue #241)

````

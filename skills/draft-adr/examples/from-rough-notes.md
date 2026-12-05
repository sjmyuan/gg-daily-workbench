# Example: Structuring Rough Notes into an ADR

**Scenario**: Scattered meeting notes, no clear problem statement yet. Demonstrates all five capabilities from unstructured input, with emphasis on **define-problem** (clarifying vague input) and **define-considered-options** (brainstorming alternatives).

---

## Capability: define-problem

**User input**:
> We had a discussion about our auth system. Currently using JWT but some folks think we should move to sessions. Not sure what to do. We have a React SPA and a Node backend. Security team is worried about token revocation. Also we need SSO eventually.

**Agent output**:
> That's a helpful starting point. Let me ask a few clarifying questions:
>
> 1. **Scope**: Is this decision about the entire auth mechanism (JWT vs. sessions), or are you also considering specific libraries/providers (e.g., Auth0, Passport.js)?
> 2. **Stakeholders**: Besides the security team, who else is involved? Frontend team? DevOps?
> 3. **Timeline**: Is there a deadline driving this decision, or is it a proactive improvement?

**User input**:
> It's about the auth mechanism — JWT vs session-based. Both options would use Passport.js either way. Main stakeholders are the security team and the frontend/backend dev teams. No hard deadline, but we're starting a new feature sprint in 2 weeks and want to settle this. SSO is 6+ months out.

**Agent output**:
> That clarifies things. Let me restate the problem:
>
> **Problem Statement**: We need to decide between JWT-based and session-based authentication for our React SPA + Node.js backend. Both options would use Passport.js for implementation. Key context:
> - The security team is concerned about token revocation; SSO is 6+ months out
> - Decision needed within 2 weeks, before the next feature sprint
>
> Does this accurately capture the problem?

**User confirms**: Yes, that's it.

**Agent output**:
> Here's a C4 context diagram of the auth flow so we're aligned:
>
> ```mermaid
> C4Context
>     title Auth System — System Context
>     Person(user, "User", "Logs in and calls the API")
>     System(spa, "React SPA [unchanged]", "Single-page web app")
>     System(be, "Node.js Backend [CHANGED by decision]", "AuthN: JWT or Session (decision pending)")
>     System_Ext(audit, "Audit Log", "SOC 2 audit trail")
>     Rel(user, spa, "login / API calls")
>     Rel(spa, be, "Bearer token / session cookie")
>     Rel(be, audit, "audit events")
> ```
>
> Let me zoom into the Node.js Backend with a C4 component diagram to see the pieces involved in auth:
>
> ```mermaid
> C4Component
>     Component(am, "Auth Middleware", "Express middleware", "Authenticates requests")
>     Component(ts, "Token Service", "Module", "Validates / issues tokens")
>     Component(al, "Audit Logger", "Module", "Logs auth events")
>     ContainerDb(audit, "Audit Log", "Log store", "SOC 2 audit trail")
>     Rel(am, ts, "validate / issue token")
>     Rel(al, audit, "write auth events")
> ```
>
> Since revocation is the key concern, let me zoom into the compromised-account flow with a sequence diagram:
>
> ```mermaid
> sequenceDiagram
>     %% Level: container — cross-system flow; the failure/revocation path the decision must answer
>     actor User
>     participant BE as "Node.js Backend"
>     participant AUTH as "AuthN Service (external)"
>     User->>BE: request (Bearer token)
>     BE->>AUTH: verifyToken(token)
>     AUTH-->>BE: TokenStatus
>     BE->>AUTH: revokeAccess(userId) — on compromise report
>     AUTH-->>BE: revoked
> ```

---

## Capability: define-decision-drivers

**User input**:
> The security team's main concern is being able to revoke access immediately if an account is compromised. The frontend team wants something simple that works well with SPAs. The backend team cares about statelessness for horizontal scaling. Also we're SOC 2 audited, so we need audit logging.

**Agent output**:
> Let me organize these into hard constraints and soft preferences, each with a metric:
>
> **Hard Constraints (must-haves)**:
> 1. `HC 1` Immediate revocation — revoked access rejected within 5s, measured by the revocation test
> 2. `HC 2` SOC 2 audit — an audit record for 100% of auth events, measured by audit-log sampling
>
> **Soft Preferences (nice-to-haves)**:
> 3. `SP 1` SPA-friendly — no full-page reload on login, measured by the login flow test
> 4. `SP 2` Statelessness — no session state on the backend, measured by deployment review
> 5. `SP 3` SSO readiness — an OIDC provider added within 6 months without rewriting auth, measured by a spike
>
> Would you like to reorder or adjust any of these?

**User confirms**: That's correct.

---

## Capability: define-considered-options

**User input**:
> Well, we have JWT now and are considering sessions. Those are the two options.

**Agent output**:
> Two options is a good start. Let me brainstorm a bit more to make sure we're not missing anything:
>
> - **Status quo**: Keep JWT as-is — prices the cost of doing nothing about revocation
> - **Hybrid approach**: JWT access tokens + a denylist in Redis — revocation without full session state
> - **Opaque tokens**: Reference tokens mapped to server-side state — too close to sessions to count as distinct
>
> Here are the options I'd propose:
>
> 1. **JWT (status quo)** — stateless, current implementation
> 2. **Session-based auth** — server-side sessions with a session cookie
> 3. **JWT + Redis denylist** — keep JWT but add a revocation denylist in Redis
> 4. **Opaque tokens** — reference tokens with server-side state
>
> Would you like to keep all four, or should we narrow the list?

**User input**:
> Let's drop opaque tokens — too similar to sessions. Evaluate the first three.

**Agent confirms**: Option 1: JWT (status quo); Option 2: Sessions; Option 3: JWT + denylist.

---

## Capability: evaluate-options

*(`evaluate-options` abbreviated — same pattern as the database-selection example, each option evaluated with Pros/Cons tied to the 5 drivers.)*

**After all evaluations, agent summarizes**:

| Driver | Option 1: JWT (status quo) | Option 2: Sessions | Option 3: JWT + denylist |
|---|---|---|---|
| `HC 1` Immediate revocation | ❌ (knock-out) | ✅ | ✅ |
| `HC 2` SOC 2 audit logging | ⚠️ | ✅ | ✅ |
| `SP 1` SPA-friendly | ✅ | ✅ | ✅ |
| `SP 2` Statelessness | ✅ | ❌ | ⚠️ |
| `SP 3` SSO readiness | ✅ | ⚠️ | ✅ |

> JWT (status quo) is eliminated by the revocation hard constraint. Sessions satisfy all hard constraints but compromise statelessness. JWT + Redis denylist satisfies all hard constraints and strikes the best balance on soft preferences — it preserves most statelessness and keeps SSO readiness. No comparison diagram this time: each knock-out is a plain matrix row, and the tree would only restate them — the table carries the numbers.

**User confirms**: JWT + Redis denylist.

---

## Capability: compile-adr

*(Same pattern as database-selection example — loads reference/adr-template.md, gathers metadata, produces the final ADR document including the context diagram (and any zoom-in sequence/flowchart) in the Context section and a C4/flowchart view of the target state in the Decision Outcome section.)*

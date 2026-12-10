# Investigation Triage (L0–L3)

Backs **triage-issue**; consumed by **handle-post-implementation-issue**, **orchestrate-delivery**, and **resume-delivery**.
Pick the cheapest rung that actually answers the question, and take it yourself when you can — the spike is the exception, not the default.

## Ladder

The **intake gate** runs before any rung: restate the ask, itemize every inference, and admit each as `Assumption (user-accepted, unverified)` in the index (see `clarify-request`) — ask only a load-bearing inference with no defensible reading.
It costs nothing — a precondition, not a rung.

The **goal gate** runs with it (**goal-priority**): an issue unrelated to the epic's goal — no cell's done means, no delivered contract, no governing decision — and blocking nothing (no wave, merge, or active cell) is **deferred, not runged**: record it in the index `## Notes` as `Deferred: <issue> (goal-irrelevant, non-blocking)`, mention it in the next update, and continue the current work — a free L0 answer may be given on the way. It is fixed-or-dropped at the epic integration review, or immediately once the user makes it a priority or it starts blocking. Everything else enters the ladder at its usual rung.

| Rung | Answers | Test | Action | Dispatches | Artifacts |
|---|---|---|---|---|---|
| **L0 Answer** | What did we decide, why, or what is the status? | Index, `context.md`, plan/rework, ADR, findings/evidence, git log settle it | Read in-session and answer | 0 | none |
| **L1 Evidence** | Where or what is the code fact? | A code fact is missing or contradicted | Read it yourself when the read is bounded (one module, a few files, a named symbol); otherwise one `code-analyst` (`investigate`) with the L1 brief below | 0–1 | none |
| **L2 Decision** | Was exactly one ADR decision wrong or incomplete? | One decision changes; no new options | `code-analyst` (`adr-rewrite`) revises in place; `solution-doc-writer` only if target state changes | 1–2 | ADR (+ solution section) |
| **L3 Spike** | Which option should we choose across decisions? | ≥2 decisions/areas, new options, or formal findings required | `spike-conductor`, **delta** scope — never its internal area agents | ≥3 | spike artifacts |

## L1 brief

A dispatch is for breadth or isolation, not for tidiness: read it yourself when one pass over a module answers, and dispatch when the search spans areas or would flood the context you need for orchestration.
The investigator receives everything L0 already established, so it never re-reads the record:

- **Question** — one sentence, restated at intake.
- **Intake record** — system (repo + module), scope (symbols/paths), depth (call-chain or C4 level), consumer (this answer).
- **Record digest** — the artifacts read at L0 and what each established: index status, `context.md` charter, plan/rework state, ADR decision, findings claim IDs. Mark what the L0 pass ruled out.
- **Known locations / already searched** — `file:line` already confirmed, queries already run, with outcomes.
- **Absolute paths** to the artifacts it may need in full.

A brief carrying all five **is** the intake gate's result: the investigator adopts it, asks nothing, and explores only what the digest leaves open. Contract: **reference/dispatch-briefs.md**.

## Escalation rules

- An assumption the intake gate accepts is recorded in the index cell brief, labeled `Assumption (user-accepted, unverified)` — never in `context.md`, which the planner and executor own.
- Stop at the first rung that answers; never skip a rung without naming why it failed.
- State the question, rung, recorded evidence checked, and expected output before dispatching.
- Escalate one rung per attempt — L0 → L1 → L2 → L3.
- Ambiguous rung → take the cheapest sufficient one, record the choice and why, and report — stop only when no rung can answer.
- L3 requires a stated trigger from the list below.

## L3 triggers (any one)

- The issue spans ≥2 decisions or areas.
- The fix needs option evaluation or a new ADR.
- The evidence is missing and spans multiple areas to gather.
- The user asks for formal findings or solution artifacts.
- A prior L2 revision failed to hold.

## L2 contract

- `code-analyst` (`adr-rewrite`) rewrites the ADR in place (versionless); no scope map, no extra docs.
- `solution-doc-writer` only when the target state (C4, contracts, RAID) changes.
- Verify new code claims with one independent pass; no full loop unless the decision is irreversible.
- Record the revision trigger in the ADR context — no changelog, no version markers.

## L3 delta scope

- Pass the original `scope.md` and governing ADR by path when they exist, with a digest of what the delivery record already ruled out.
- Investigate only the delta; never rebuild unaffected findings or solution sections.
- The span rule is why L3 was chosen — if only one decision moved, drop to L2.

## Rework mapping

| Cell status | Usual rung | Note |
|---|---|---|
| **done** | L2 or L3 | L2 for one wrong decision; L3 when the decision space changed |
| **in-progress** | L1 or L2 | L3 only if the governing ADR is challenged |

## Anti-patterns

| Anti-pattern | Why it costs | Instead |
|---|---|---|
| "Investigate" always means `spike-conductor` | A full conductor for a one-line answer | L0 or L1 |
| Dispatching a one-file read | A round-trip for an answer you can read in a minute | L1 in-session |
| Reading forty files yourself | Floods the context orchestration needs | Dispatch the L1 investigator |
| Classifying an ambiguous report | The rung answers the wrong question | Restate expected versus actual first (intake) |
| Deciding "is this ambiguous?" first | The misreading is what the intake gate exists to catch | Count the inferences: zero → proceed, else admit each and proceed unless no reading is defensible |
| Recording an assumption in `context.md` | Only the planner and executor write it | Record it in the index cell brief |
| Treating artifact reads as doing the work | The mandate forbids delivery work, not reading | Answer from the record at L0 |
| Running L2 through a full spike | Scope and overview rebuild for one ADR | `code-analyst` in `adr-rewrite` mode directly |
| L3 without a trigger | Weeks of artifacts for a local bug | State the trigger or drop a rung |
| Re-verifying the whole ADR at L2 | Cost with no new evidence | Verify only new code claims |

## Checklist

- [ ] Request restated, every inference itemized — admitted, or stopped on before any rung was chosen.
- [ ] Goal gate: a goal-irrelevant, non-blocking issue deferred in the index `## Notes`, not runged.
- [ ] Question stated in one sentence.
- [ ] L1 brief carries the intake record, the L0 record digest, known locations, and absolute paths.
- [ ] Recorded artifacts checked before any read or dispatch; an in-session read recorded with its `file:line`.
- [ ] Rung and justification stated.
- [ ] L3 has a named trigger.
- [ ] Artifact scope matches the rung — none at L0/L1.
- [ ] Outcome recorded only when delivery state changed.

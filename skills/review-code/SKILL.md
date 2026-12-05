---
name: review-code
description: Review code and project documents for correctness, security, performance, maintainability, and blast radius. Prefer the project's own equivalent when one exists. Use when reviewing code, diffs, commits, PRs, branches, or project documents, re-reviewing fixes, challenging an unreasonable change, or checking it against repo conventions; not for skill files (use review-skill).
---

<when-to-use-this-skill>
- A user or another agent requests a review of code files, folders, diffs, commits, or pull requests
- The requester returns fixes from a prior review and asks what is resolved
- User asks for feedback on code quality, security, performance, or maintainability
- User supplies one or two branch names for comparison
- User asks to review a project document (README, design doc, ADR, specification, runbook) — not a SKILL.md
- User asks whether a change is safe, or wants potential bugs and failure modes surfaced
- A change looks unreasonable — misplaced, misnamed, out of scope, or restructured without evidence
- A review must apply the target repo's own conventions, ADRs, or known constraints
</when-to-use-this-skill>

<knowledge>
<named-standards>
| Standard | Rule | Details |
|---|---|---|
| **referent-grounding** | Every path, package, symbol, flag, and config key resolves in the tree or is labeled `unverified`. | **reference/referent-grounding.md** |
| **challenge-taxonomy** | An assumption adopted to keep reviewing becomes a challenge, never a silent premise. | **reference/challenge-taxonomy.md** |
| **repo-expertise** | The repo's documented rules outrank reviewer taste; silent sources are reported, never guessed. | **reference/repo-expertise.md** |
| **finding-anchors** | Every finding anchors to one `path:LINE` with the verbatim line quoted beneath it. | **reference/finding-anchors.md** |
| **severity-and-confidence** | Severity per the rubric; Confidence on its own axis; a blocking challenge overrides the verdict. | **reference/severity-levels.md** |
</named-standards>

<context-loading-guide>
Load on demand — one row per trigger.

| Load when | Provides | File |
|---|---|---|
| Before starting a review | Conduct rules | [reference/reviewer-conduct.md](reference/reviewer-conduct.md) |
| Scoping a review under time pressure | Risk ordering, call-graph bounding | [reference/review-efficiency.md](reference/review-efficiency.md) |
| Probing a change for hidden bugs | Blast-radius and failure-mode example | [examples/change-context-probe.md](examples/change-context-probe.md) |
| Challenging a move, placement, or restructure | Worked challenge on an invented path | [examples/unreasonable-change-challenge.md](examples/unreasonable-change-challenge.md) |
| A change may violate documented repo rules | Worked card that changes a severity | [examples/repo-expertise-grounding.md](examples/repo-expertise-grounding.md) |
| Reviewing a diff, commit, or bug fix | Output example | [examples/diff-commit-review.md](examples/diff-commit-review.md) |
| Comparing two branches | Output example | [examples/branch-diff-review.md](examples/branch-diff-review.md) |
| Reviewing a pull request | PR worktree example | [examples/pull-request-review.md](examples/pull-request-review.md) |
| Reviewing a performance, migration, or deployment change | Output examples | [examples/performance-improvement.md](examples/performance-improvement.md) · [examples/deployment-safety-review.md](examples/deployment-safety-review.md) |
| Reviewing a document | Output example | [examples/doc-review.md](examples/doc-review.md) |
| Verifying returned fixes | Fix-status table, output example | [examples/fix-verification-review.md](examples/fix-verification-review.md) |
| Writing plain-language findings | **plain-language-presentation** doctrine, terse → explained example | [examples/plain-language-findings.md](examples/plain-language-findings.md) |
</context-loading-guide>

</knowledge>

<capabilities>
<gathering-review-context>
**Objective**: Establish what to review, why, and under which interpretation.

**Steps**:
1. Classify the scope: single file, files with integration points, diff with callers, or a folder's interfaces.
2. State the intent — fix, feature, refactor, optimization, document — and where it came from.
3. Read the referenced files, tests, and documentation the change depends on.
4. Prioritize by change type — correctness, requirements, equivalence, benchmarks, structure.
5. **Validate**: scope, intent, and missing context are written before analysis; each gap becomes a challenge.
</gathering-review-context>

<preparing-review-checkout>
**Objective**: Materialize the code under review in a dedicated worktree so the review sees the whole change.

**Steps**:
1. Identify the input variant — two branches, one branch, a pull request, or uncommitted changes.
2. Load [review-checkout.md](reference/review-checkout.md), detect the convention, and run that variant's commands.
3. Diff the head against its merge base, never the target tip; never move HEAD on the current checkout.
4. Review inside the worktree so full files, call sites, tests, and configuration are readable.
5. Remove the worktree and temporary branch when the review ends.
6. **Validate** against the checklist in [review-checkout.md](reference/review-checkout.md) before reporting.
</preparing-review-checkout>

<surveying-repo-expertise>
**Objective**: Build an evidence-backed card of the target repo's own rules before judging the change.

**Steps**:
1. List the repo's expertise sources in the priority order of **repo-expertise**.
2. Read only the sources governing the changed area — conventions, decisions, commands, known debt.
3. Record one card row per fact with its `path:LINE`; no source, no row.
4. Cite the card row when a finding rests on a convention, naming the rule, not "project style".
5. Record absent or silent sources as gaps and promote each gap per **challenge-taxonomy**.
6. **Validate**: every convention-based finding cites a card row; every gap is a challenge or labeled assumption.
</surveying-repo-expertise>

<challenging-the-change>
**Objective**: Convert every unverified premise into a visible, prioritized challenge instead of a silent guess.

**Steps**:
1. State the intent hypothesis — what the change appears to do, and which intent would invalidate the review.
2. Ground every referent per **referent-grounding**: resolve it, or label it `unverified` with the failed search.
3. Apply the **challenge-taxonomy** probes to the change's structure, not only its behavior.
4. Record a challenge per failing probe: question, why, assumption held, what settles it, `Blocking`.
5. Probe each challenge resting on a repo claim with `question-everything`'s six dimensions, keeping its `C<N>` ids.
6. Rank by blocking status, then impact; never drop a challenge for lack of context.
7. **Validate**: every assumption appears as a challenge; no move or placement recommendation lacks cited evidence.
</challenging-the-change>

<conducting-code-review>
**Objective**: Analyze code for correctness and risk by assuming the change is broken and its shape unproven.

**Steps**:
1. State the intent hypothesis and a failure hypothesis per changed behavior; read each changed file in full.
2. Load the expertise card per **surveying-repo-expertise** and record its gaps before judging placement.
3. Apply dimension 10 of [review-dimensions.md](reference/review-dimensions.md) — every caller, contract, consumer.
4. Run the **Failure-mode enumeration** and **Negative space** passes over each changed behavior; report only modes the change makes reachable.
5. Run the **Adversarial stance** pass, logging one hypothesis per changed function.
6. Apply dimensions 1–9 to every relevant ✓ item, prioritizing by risk per **review-efficiency**;
   report every dimension-8 finding as both variants plus a decision.
7. Apply **challenging-the-change** to the change's structure and record the resulting challenges.
8. Assign severity per **severity-and-confidence** and prepare Issue, Impact, the replacement code, and Confidence.
9. Anchor each finding per **finding-anchors**.
10. Format the report per [review-output-format.md](reference/review-output-format.md), loading a matching example.
11. For a multi-file or multi-area review, brief before delivering: a route over the highest-risk diffs, one prediction, one self-check.
12. **Validate**: (a) one anchor, quoted line, severity, and Confidence per finding; (b) every referent grounded;
    (c) blocking challenges set the verdict; (d) Failure Modes Checked present;
    (e) no empty severity sections; (f) non-expert test passed; (g) merge verdict present;
    (h) the **Review quality grade** meets its pass bar.
</conducting-code-review>

<verifying-fixes>
**Objective**: Verify returned fixes against the prior review's findings — the delta, not a second full review.

**Steps**:
1. List the prior findings with anchors and severities — from the request, the session's earlier report, or a cited file.
2. Diff only the regions the fixes touch; apply **preparing-review-checkout** when they are not local.
3. Mark each prior finding resolved, partially resolved, or unresolved with evidence at `path:LINE` — a test greened by weakening its assertion is not resolved.
4. Run the **Failure-mode enumeration** and blast-radius passes over the fix diff; report only defects the fixes introduce.
5. Report per [review-output-format.md](reference/review-output-format.md): fix-verification mode — the status table first, then new findings; unresolved or new Blockers force the verdict.
6. **Validate**: every prior finding carries a status with evidence; new findings are anchored and graded; the verdict agrees with the statuses.
</verifying-fixes>

<reviewing-document>
**Objective**: Evaluate a document for clarity, completeness, structure, and accuracy.

**Steps**:
1. Read the full document; state its purpose, audience, and scope.
2. Evaluate structure, clarity, completeness, accuracy, and audience alignment against its type's sections.
3. Apply the correctness, maintainability, and inconsistency dimensions plus the **Negative space** pass.
4. Ground every path, command, version, and config key the document cites per **referent-grounding**.
5. Record claims the document makes about code you did not read as challenges.
6. Anchor per **finding-anchors**, **Validate** each finding carries a severity, Confidence, and Recommendation,
   and grade the review per the **Review quality grade**.
</reviewing-document>
</capabilities>

<rules>
<rule>When the user submits files, folders, diffs, or commits, apply **gathering-review-context**, then **conducting-code-review**.</rule>
<rule>When the user supplies branches, a pull request, or uncommitted changes, apply **preparing-review-checkout** then review inside it; skip no changed file.</rule>
<rule>When fixes from a prior review come back, apply **verifying-fixes**.</rule>
<rule>When the subject is a project document, apply **reviewing-document** instead of **conducting-code-review**; when it is a skill file (SKILL.md), route to `review-skill`.</rule>
<rule>When reviewing any repository, apply **surveying-repo-expertise** before judging conventions, placement, or severity.</rule>
<rule>When a change looks unreasonable or two readings would change the verdict, apply **challenging-the-change**; never normalize it silently.</rule>
<rule>When naming a path, package, symbol, flag, or config key, ground it per **referent-grounding** — never from a branch or ticket name.</rule>
<rule>When presenting findings, anchor each per **finding-anchors** and add a Confidence label, Issue, Impact, and Recommendation.</rule>
<rule>When a challenge questions a claim returned by another agent rather than the change itself, hand the claim to `question-everything`.</rule>
<rule>When a large review spans independent modules or documents, apply `fan-out-agents` and merge the returned findings.</rule>
</rules>

# Skill Doctrine Registry

Scope: repo-level map of doctrine slices (owner + mirrors) and agent↔skill edges. A change to a doctrine file knows what to propagate; the machine checks below verify it. This registry is repo documentation — it is not inside any skill, so the self-containment rule does not apply to it.

## Doctrine slices

Same-basename files across skills are deliberate slices — a skill may be installed alone, so doctrine is duplicated as a scoped local copy, never shared by path. The owner is the authoring standard; mirrors are scoped slices that must not diverge from it in a rule, budget, or severity. `check_skill_links.py --duplicates` lists same-name copies; a `differ` row is expected (slices differ in scope), but a divergence that changes a rule, budget, or severity is a defect to reconcile in both copies.

| Doctrine file | Owner | Mirrors |
|---|---|---|
| content-model.md | create-skill | review-skill |
| section-semantics.md | create-skill | review-skill |
| naming-conventions.md | create-skill | review-skill |
| platform-agnostic-writing.md | create-skill | review-skill |
| script-and-cli-policy.md | create-skill | review-skill |
| severity-levels.md | create-skill | review-code, review-skill |
| size-limits.md | create-skill | review-skill |
| size-remediation.md | create-skill | review-skill |
| evaluation-process.md | create-skill | review-skill |
| empowerment-model.md | create-skill | review-skill |
| conciseness-check.md | create-skill | review-skill |
| writing-style.md | create-skill | draft-adr, execute-plan, investigate-code, orchestrate-feature-delivery, plan-development-task, review-skill, write-solution-doc |
| pipeline-integration.md | create-skill (author obligations) | document-findings, review-skill (reviewer severities) |
| examples/diagram-sync.md (shared example) | draft-adr | write-solution-doc |
| examples/plain-language-findings.md (shared example) | investigate-code | review-code |

Owner rule of thumb: create-skill owns authoring doctrine; the consuming skill's copy is a reviewer- or consumer-scoped slice.

## Agent↔skill edges

Each agent exists in three platform copies — `claude-agents/`, `opencode-agents/`, `copilot-agents/` — that must stay in sync. A capability rename in a skill silently breaks every copy whose routing rules name it; the capability-name contract is machine-checked (`--agents`), so a rename must update every agent row that names the old capability.

| Agent | Applies skill(s) |
|---|---|
| algorithm-assistant | design-algorithm |
| annual-review-writer | write-annual-review |
| blog-assistant | write-blog |
| blocker-resolver | — (own diagnose-fix-verify contract, no skill) |
| code-analyst | investigate-code, draft-adr, document-findings |
| code-reviewer | review-code |
| english-corrector | correct-english |
| executor | execute-plan |
| learner | learn-from-history |
| orchestrate-delivery | orchestrate-feature-delivery |
| planner | plan-development-task, investigate-code |
| prompt-engineer | craft-prompt |
| skill-creator | create-skill, review-skill |
| solution-doc-writer | write-solution-doc |
| spike-conductor | conduct-spike, question-everything |
| svg-assistant | edit-svg |
| translator | translate-en-cn |
| user-story-writer | draft-user-story |

## Verification

```sh
# No link may leave its skill folder
python3 skills/review-skill/scripts/check_skill_links.py skills

# Same-basename slices — a `differ` row is a slice to reconcile against this registry
python3 skills/review-skill/scripts/check_skill_links.py --duplicates skills

# Agent routing rules name capabilities the skills still define — once per platform folder
python3 skills/review-skill/scripts/check_skill_links.py --agents claude-agents skills
python3 skills/review-skill/scripts/check_skill_links.py --agents opencode-agents skills
python3 skills/review-skill/scripts/check_skill_links.py --agents copilot-agents skills
```

`AGENTCAP` = a routing rule names a capability that neither the agent nor any checked skill defines; `AGENTSKILL` = a backticked skill reference resolves to no checked skill. The registry table above is the manual map; the script is the gate.

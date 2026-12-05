# Concise Writing Style

Applies to all prose written into `plan.md` / `context.md` during execution. Scoped slice of plan-development-task's **writing-style**; the BLUF rule and the core caps stay identical — changes sync both (pair inventory: its `reference/mirror-pairs.md`). Tables carry the detail; prose states takeaways.

## Size budget

`context.md`: **40–60 lines** target, **8,000 chars / 120 lines** ceiling — a charter, not a log.
Do not write commit tables, test matrices, deviations, or per-round history — git/PR are the history.
Overwrite `## Execution` each round; update `## Open concerns`; leave the planner-owned charter untouched.

## Core rule: BLUF (Bottom Line Up Front)
- Open every section with the conclusion in one line, then the why.
- Step records open with the status, then the outcome — never the process.
- Never narrate ("I ran…", "Next I will…", "Let me…") — record facts only.

## Hard caps

| Element | Cap |
|---|---|
| Step objective | 1 sentence (≤15 words) |
| Step note / validation result | 1 line |
| context.md section takeaway | 1 sentence |
| Bullet | 1 claim, no justification |
| Paragraph | ≤3 sentences |
| Sentence | ≤20 words, one clause |

## Atomic bullets
- Each bullet = one claim (fact or verdict), not reasoning.
- Reasoning goes in the table or the section takeaway — never inside bullets.

## Tables over prose
- Anything comparative (step statuses, files changed, validation) is a table.
- Prose's only job: one line summarizing the table.

## Banned phrases
- "It is important to note that…" / "It should be noted that…"
- "In order to" → "To"
- "As mentioned above / earlier"
- "Please note" / "Generally speaking"
- Process narration: "I ran the tests", "We should", "This means that"

## The "So what?" test
- Every sentence must add a new fact or answer "So what?" — otherwise delete it.
- Run this check on plan.md/context.md before presenting.

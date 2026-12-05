# Concise Writing Style

Applies to all prose in development plans and their `plan.md` / `context.md` files. Execution keeps a scoped slice in execute-plan's **writing-style**; the BLUF rule and the core caps stay identical — changes sync both (pair inventory: **reference/mirror-pairs.md**). Tables carry the detail; prose states takeaways.

## Core rule: BLUF (Bottom Line Up Front)
- Open every section with the conclusion in one line, then the why.
- Under each heading, the first line is a **bolded one-line takeaway** (e.g., `**Finding:** …`, `**Objective:** …`).
- Never lead with evidence, background, or analysis.

## Hard caps

| Element | Cap |
|---|---|
| Section opening takeaway | 1 sentence (≤15 words) |
| Finding / claim | 1 sentence |
| Plan step objective | 1 sentence |
| Consequence / risk item | ≤10 words |
| Bullet | 1 claim, no justification |
| Paragraph | ≤3 sentences |
| Sentence | ≤20 words, one clause |

## Plan files (plan.md / context.md)
- **plan.md**: `## Scope Boundary` bullets = one claim each; each step = one 1-sentence objective; step `Status` = one line per fact.
- **context.md**: a **charter**, target **40–60 lines** (ceiling 8,000 chars / 120; see **[doc-budgets.md](doc-budgets.md)**); one-line outcome; constraints as bullets; references as compact bullets.
- **No duplication:** do not restate Scope Boundary, TDD rationale, or plan decisions — link to `plan.md`.
- **No logs:** no commit tables, per-step test matrices, deviation narratives, incidents, or per-round sections; git/PR are the history.
- No narrative paragraphs, no process narration, no meta-commentary.

## Atomic bullets
- Each bullet = one claim (fact or verdict), not a sentence with reasoning.
- Reasoning goes in the table or the section takeaway — never inside bullets.

## Tables over prose
- Anything comparative (dependency matrix, plan steps, findings) is a table.
- Prose's only job: one line summarizing the table.

## Sentence surgery
- Active voice, subject–verb–object, one clause.
- Banned phrases — delete or rewrite:
  - "It is important to note that…" / "It should be noted that…"
  - "In order to" → "To"
  - "As mentioned above / earlier"
  - "Generally speaking" / "In general"
  - "Please note"
  - "The diagram shows X, Y, Z" (the caption is the summary)
  - "This means that" / "What this means is"
- Never restate what a diagram or table already shows.

## The "So what?" test
- Every sentence must add a new fact or answer "So what?" — otherwise delete it.
- Run this check on the final output before presenting.

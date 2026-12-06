# Size Limits

Scope: authoring budgets for the files this skill creates. The reviewer owns the full
severity model; this copy carries the numbers and how to measure.

Sizes use **character count** (≈ tokens × 4) — the real context cost. Reformatting cannot
change chars; line count is a secondary scanability signal.

`chars ≈ tokens × 4` holds for English. CJK text runs ≈1–1.5 chars per token, so a CJK-heavy file (≥30% non-ASCII) costs ~2–4× the tokens its char count suggests — judge it against **half the char budget**; `measure_sizes.py` reports `nonascii` and `tok_est` and applies the halved budget.

| File | Char budget | Line budget |
|---|---|---|
| SKILL.md | 12,000 | 150 |
| Each `reference/` file | 12,000 | 150 |
| Each `examples/` file | 9,000 | 150 |

- Line > 120 chars → tighten. Line > 200 chars → multi-item stuffing; split it.
- Exceptions: `description`, long URLs, Mermaid blocks, wide table cells.
- One line = one idea; a line bundling 2+ items is a violation even when short.

## Measure

Run `measure_sizes.py` from the installed `review-skill` folder against the target file or skill;
it reports chars, bytes, non-ASCII share, token estimate, lines, long-line hits, and budget status per file type.

Fallback when `review-skill` is not installed — count with `wc -m` (`wc -c` counts **bytes**, never
use it), exclude table rows and the frontmatter `description` from the long-line scan, and state in
the report that the machine measure did not run.

# Description Quality Scoring

Scope: the reviewer's description gate; `create-skill`'s description-quality carries the same rubric
and owns the held-out trigger battery — this slice never diverges from it.

Score each dimension 0–2 and sum for a total out of 10:

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| **Trigger phrase present** | No "Use when…" or "Use for…" clause | Clause present but buried mid-sentence or implicit | Clause is explicit and positioned at the end |
| **Intent verb coverage** | No intent verbs stated | Covers some but not all `<when-to-use-this-skill>` verbs | Every intent verb (review / fix / create / improve / diagnose…) is represented |
| **Scenario coverage** | >1 scenario in `<when-to-use-this-skill>` has no matching keyword in `description` | Exactly 1 scenario uncovered | All scenarios covered bidirectionally — no gaps, no orphaned trigger terms |
| **Over-trigger risk** | `description` fires for clearly unrelated requests | Borderline — could match an adjacent skill | Tight scope; only matches intended scenarios |
| **Conciseness** | >50 words total | 30–50 words | ≤30 words; scannable in one pass |

**Interpretation**:
- **9–10**: Production-ready
- **6–8**: Usable; address gaps before publishing
- **≤5**: Likely to mis-fire or fail to load — rework required; flag as 🔴 Major

## Held-out trigger battery (slice)

- Compose 3–5 **positive phrasings** in user vocabulary absent from `description` and when-to-use — all must fire; a miss → 🔴 Major.
- Compose 3–5 **negative near-misses** — adjacent-skill scenarios and one-word-off phrasings; sibling skills' positive triggers are this skill's negatives. None may fire; a fire → 🟡 Minor, 🔴 when it displaces the sibling.
- Compose before reading the description, or take phrasings from real transcripts; the author never grades its own battery.

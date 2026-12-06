# Skill File Section Semantics

Scope: section order, directory layout, and structural violations. The loading model is a slice of `create-skill`'s section-semantics and never diverges from it. What each section **holds** is owned by
`content-model`; this file never restates it.

## Loading model (slice)

`description` sits in standing context; the SKILL.md body is paid on every activation; `reference/`, `examples/`, and `scripts/` are paid only when routed. Budgets are this economics made mechanical — under budget but not needed every run still moves to `reference/`.

Used by **review-skill-file** (step 4), which also owns the naming checks.

## Section order
frontmatter → `<when-to-use-this-skill>` → `<knowledge>` → `<capabilities>` → `<rules>`

Two sections carry no content class:

| Section | Role |
|---|---|
| Frontmatter `description:` | Load decision — must cover **all** activation scenarios |
| `<when-to-use-this-skill>` | Post-load scope check — bullets aligning with `description` |
| `<context-loading-guide>` in knowledge | Condition-first router (`Load when` \| `Provides` \| `File`); step-tied references route inline from that step |

One-line knowledge entries may share a single `<named-standards>` table (`name` \| rule \| reference).

## Context-loading guide

The guide answers one question: **at this point in the work, which file do I open?** Judge the route; a long file list is not a route.

| Rule | Passes when | On failure |
|---|---|---|
| **Decision-point key** | `Load when` names a step, a finding type, or the user's situation — "Before writing output", "Step 7 runs", "a cell finishes" | It names a file type, a content smell, or "every flow" → 🟡 |
| **Mandatory first read** | The one file every run needs is marked as loading first | Such a file exists and no row says so → 🟡 |
| **`Provides` answers a question** | Two to five words naming what the file settles — "canonical output format", "trigger-failure model" | The column is missing → 🟡; it repeats the filename → 🟢 |
| **One owner per route** | Step-cited references route inline; the guide carries examples and the mandatory read | The same file is routed twice under the same key → 🟡 |
| **Resolvable** | Every on-demand file is reachable, and a bare stem names its folder in the column header | A file has no route → 🟡; a stem collides across `examples/` and `reference/` and the header does not disambiguate → 🟡 |
| **Grouped when large** | Above ~12 on-demand files, one row lists several with `·`, and the header names the folder | A file-per-row table crowds out capability prose → 🟡 |

A row reading `Every flow | — | examples/` routes nothing: it is a directory link, not a router.
Run `python3 scripts/check_context_routing.py <skill-dir>` for the mechanical half — `UNROUTED`, `AMBIGUOUS`, `SHAPE`, `RESTATED`; judge the decision-point key yourself.

**Common structural violations** — class-level findings belong to `content-model`, not here:

| Violation | Severity |
|---|---|
| A missing `<rules>` section — required in every skill | 🔴 Major |
| A bare `<examples>` section instead of a `<context-loading-guide>` inside knowledge | 🟡 Minor |
| `<context-loading-guide>` as a bullet list, or description-first instead of condition-first | 🟡 Minor |
| A guide keyed by file type, a content smell, or "every flow" instead of a decision point | 🟡 Minor |
| The same file routed twice under the same key — guide row and step route, or guide row and standards row | 🟡 Minor |
| `<examples>` content embedded inline instead of referenced by file path | 🔴 Major |
| Large reference rubrics embedded inline instead of extracted to `reference/` | 🔴 Major |
| `<knowledge>`, `<capabilities>`, or `<rules>` tag syntax used in prose instead of plain section names | 🟡 Minor |

## Directory layout

```
skills/<skill-name>/
├── SKILL.md              # the skill definition file
├── examples/             # one .md per demonstrated scenario
│   ├── example-one.md
│   └── example-two.md
├── reference/            # detailed rubrics (optional)
│   ├── reference-one.md
│   └── reference-two.md
└── scripts/              # authored automation (optional; justified per script-and-cli-policy.md)
    └── verb_object.py
```

- `scripts/` holds only scripts a capability step runs repeatedly; every script is named by that step.
- Do not create `scripts/` for one-off authoring work — run a CLI or an inline one-liner instead.

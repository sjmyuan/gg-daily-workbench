# Section Semantics for Skill Files

Scope: section order, directory layout, structural violations, and the loading model that decides placement. What each section **holds** is owned by
`content-model`; this file never restates it.

## Loading model

Content is placed by what pays for it, not by what fits:

| Level | Context cost | Holds |
|---|---|---|
| Frontmatter `description` | Standing — always in the host's context | The load decision only |
| SKILL.md body | Paid on every activation | What every run needs |
| `reference/`, `examples/`, `scripts/` | Paid only when routed | Rubrics, walkthroughs, automation |

**size-limits** budgets are this table made mechanical. Under budget but not needed every run → `reference/` anyway; over budget and needed every run → re-encode or cut, never bury.

Used by **create-skill-file** (step 3) and **validate-created-skill** (checks 3–5).

## Section order
frontmatter → `<when-to-use-this-skill>` → `<knowledge>` → `<capabilities>` → `<rules>`

Two sections carry no content class:

| Section | Role |
|---|---|
| Frontmatter `description:` | Load decision — covers every activation scenario |
| Frontmatter `version:` (optional) | Change counter — `edit-skill` bumps it on every content edit |
| `<context-loading-guide>` in knowledge | Condition-first router (`Load when` \| `Provides` \| `File`); references tied to a step route inline from that step instead |

One-line knowledge entries may share a single `<named-standards>` table (`name` \| rule \| reference); capability steps cite the name.

## Context-loading guide

The guide answers one question: **at this point in the work, which file do I open?** A long file list is not a route.

| Rule | Write it so |
|---|---|
| **Decision-point key** | `Load when` names a step, a finding type, or the user's situation — "Before writing output", "Step 7 runs", "a cell finishes". Never a file type, a content smell, or "every flow". |
| **Mandatory first read** | When one file must load before the work starts, say so in its row: "load first, every run". |
| **`Provides` answers a question** | Two to five words naming what the file settles — "canonical output format", "trigger-failure model". Never a restatement of the filename. |
| **One owner per route** | A step-cited reference routes inline from that step. The guide carries the examples and the mandatory read; routing a file in both under the same key duplicates the owner. |
| **Resolvable** | Every on-demand file gets a route. A bare stem is allowed only when the column header names its folder, so a name shared by `examples/` and `reference/` still resolves. |
| **Grouped when large** | Above ~12 on-demand files, one row lists several with `·`; folder prefixes move into the header only when the header names the folder. |

A row reading `Every flow | — | examples/` routes nothing. `review-skill`'s `check_context_routing.py` tests the mechanical half — `UNROUTED`, `AMBIGUOUS`, `SHAPE`, `RESTATED`.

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

## Common structural violations
- A missing `<rules>` section — required in every skill, including single-capability ones
- Capabilities named as nouns instead of action verbs
- Skill name (frontmatter `name:`) is a noun phrase instead of an action verb
- A bare `<examples>` section instead of a `<context-loading-guide>` entry inside knowledge
- On-demand files with no load route — not linked from a knowledge subsection, a step, or a guide row
- `<context-loading-guide>` as a bullet list, or description-first instead of condition-first
- A guide keyed by file type, a content smell, or "every flow" instead of a decision point
- A file routed twice under the same key — guide row and step route, or guide row and standards row
- `<examples>` content embedded inline instead of referenced by file path
- Large reference rubrics embedded inline instead of extracted to `reference/` files
- Using `<knowledge>`, `<capabilities>`, or `<rules>` tag syntax in prose — use plain names

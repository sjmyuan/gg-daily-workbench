# Delivery Layout

Artifact layout, base root, and branch/push conventions for `orchestrate-feature-delivery`.

## Layout

All delivery artifacts for one epic live under one top-level folder — one folder per epic (no `docs/` prefix), named after the spiked epic:

```
deliveries/<epic-name>/               # one folder per epic (epic-name = spike name)
├── <repo-name>/<feature-name>/       # one folder per repo per feature
│   ├── context.md                    # cell charter + latest handoff + pointers
│   └── plan.md                       # TDD plan from plan-development-task
└── index.md                          # delivery index (single source of truth)
```

- **Base root**: `deliveries/` is a sibling of the spike's `spikes/` under the artifact base the spike recorded (`scope.md` `Artifact root:`).
  Inherited, never re-resolved; only a missing record triggers `resolve-artifact-location`.
  The epic folder always carries a `deliveries/` path segment, anchoring the write boundary.
- **Feature folders** are named by the feature's kebab-case name (e.g. `wallet-contracts`), never its ID (`F1`).
- **context.md** carries the cell charter (why, must-hold, unknowns, done, pointers), the `## Reworks` manifest, and the latest handoff — never a copy of spike content.
- **plan.md** is the original plan; each rework is a sibling `rework.md` pre-merge, `rework-<date>.md` post-merge (see **reference/rework-modes.md**), implemented steps never modified.
- **index.md** lives at the epic folder root (see **reference/delivery-index-format.md**).
- **Handoff**: `context.md` `## Execution` is the latest executor handoff — status, commit range, PR, one-line validation summary, one-line self-check; `## Open concerns` holds deferred concerns (see **execute-plan**'s `orchestrator-handoff`).
- **Spike boundary**: spike artifacts stay under `spikes/<spike-name>/` and are referenced by path; delivery never copies them. Map: **reference/artifact-map.md**.

## Branch and push conventions

Execution agents commit locally and small-step; they push and open the PR only after user confirmation.

- One branch per repo per cell, named per the **repo's branch convention** — detect once per repo (existing branches / git config / team docs — or ask; never assume a prefix like `feat/`); the first cell records it in the index `## Repos` conventions row, and later cells read the row — never re-detect a filled convention.
  The branch is created by the executor's **verify-prerequisites**.
- The executor returns the branch and commits under `Push: batched`; the orchestrator asks once per wave, then the PR opens per the target repo's convention and the index records the returned reference.
- Push and PR creation ride the one wave-batched approval — never two asks.
- The index records the branch up front, the PR reference (number/URL) and **head commit** from the executor handoff — pointers only; work history stays in `plan.md` / git.
- Commit after each ✅ step, with no AI-related wording (see **execute-plan** commit-conventions).
- A cell is **done** per **reference/state-machine.md** — its PR merges with the recorded head commit included, or the user confirms it. Pushing alone is not done.

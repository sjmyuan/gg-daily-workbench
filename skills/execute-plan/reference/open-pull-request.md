# Open a Pull Request

Applied by **request-push-approval** step 3 when the user asks for a PR or MR after the push. Creation is a separate approval from the push.

## Input

- A `pull-request` card from **resolve-conventions**: base, title, body structure, labels, reviewers, draft flag, forbidden content, duplicate search.
- A missing or `unknown` field blocks drafting — ask; never assume a base branch or a generic title.

## Detect the forge

Read the `origin` remote; never assume GitHub.

| Host | List prior requests | Create |
|---|---|---|
| GitHub | `gh pr list --state all --limit 10` | `gh pr create --base <base> --title <title> --body-file <file>` |
| GitLab | `glab mr list --all` | `glab mr create --target-branch <base> --title <title> --description <file>` |
| Azure DevOps | `az repos pr list` | `az repos pr create --target-branch <base> --title <title> --description <text>` |

- No CLI: push and give the user the create URL the remote prints; they paste the approved draft.
- Use the forge's vocabulary — pull request on GitHub, merge request on GitLab.

## Find prior art

1. Derive 2–3 terms from the change: feature name, touched module, problem statement.
2. Search open **and** closed requests when the card requires it.
3. Duplicate-open → stop and tell the user. Duplicate-closed → state what differs or stop.
4. Record the terms, hits, and decision in the draft.

## Draft

- Reproduce the template's headings and order exactly; fill every section with facts from the plan, diff, and tests.
- Never leave a placeholder, empty section, or `TODO`; tick a checklist box only for a verified claim.
- Link the issue, dependency, and prior-art references the repo expects. No AI or tooling provenance anywhere in the PR body — agent, model, harness, generator — matching the commit rule; a card field requiring disclosure is not applied.
- State test evidence and known gaps; never claim a suite passed unless it ran in this execution.
- Keep unrelated changes out — split them before opening.

## Approval gate

Present one block: base, title, full body, labels, reviewers, draft flag, head commit, and convention sources. Create only after explicit approval; on requested edits, revise and re-present the whole block. Keep any body file outside the repo.

## Publish and return

1. Verify the branch is pushed and its head matches the reviewed commit; otherwise stop and route to the push approval.
2. Create with the approved values through the forge CLI.
3. Never merge, approve, or enable auto-merge.
4. Verify the URL resolves and repository, base, and title match the draft.
5. Return URL, number, base, head commit, labels, and the card; the caller records them in `## Execution` or its index.

## Gate

Creation happened only after approval; no merge or approve action was taken; the receipt names the head commit the review covered.

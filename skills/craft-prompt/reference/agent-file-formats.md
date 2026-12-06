# Agent File Formats by Platform

Copilot, Claude, and opencode agent files share a SKR body but differ in frontmatter, file suffix, and tool declarations.

## Platform comparison

| Platform | File suffix | Frontmatter required | Tool / capability declaration |
|---|---|---|---|
| Claude | `.md` | `description` | `tools` list |
| opencode | `.md` | `description`, `mode` | ordered `permissions` list |
| Copilot | `.agent.md` | `name`, `description` | optional `agents` list |

## Claude format

```
---
name: agent-name
description: "One-line purpose"
tools: Read, Write, Edit, Bash, Glob, Grep
model: inherit
---
```

- `tools`: allowlist; omit for the default toolset
- `model: inherit`: recommended
- Dispatching sub-agents requires `Task` (alias `Agent`) in `tools` — without it, dispatch silently fails

## Opencode format (V2)

```
---
description: "One-line purpose"
mode: primary
permissions:
  - action: read
    resource: "*"
    effect: allow
  - action: glob
    resource: "*"
    effect: allow
  - action: grep
    resource: "*"
    effect: allow
  - action: edit
    resource: "*"
    effect: allow
  - action: shell
    resource: "*"
    effect: allow
  - action: webfetch
    resource: "*"
    effect: deny
  - action: websearch
    resource: "*"
    effect: deny
  - action: skill
    resource: "*"
    effect: allow
---
```

- No `name` field: the filename (minus `.md`) is the agent ID
- `mode`: `primary` | `subagent` | `all`; V2 defaults to `primary`. Only `subagent` and `all` agents are dispatchable — `mode` alone decides dispatchability, no `subagent` permission rule exists
- `permissions`: ordered list of `{ action, resource, effect }`; the last matching rule wins, so broad rules precede exceptions
- Action names: `read`, `edit`, `glob`, `grep`, `shell`, `subagent`, `skill`, `question`, `webfetch`, `websearch`, `external_directory`, MCP tools. V1 names (`bash`, `task`, `write`, `patch`) and non-action `list`, `lsp`, `todowrite` are gone
- `resource: "*"` is the whole-value wildcard

## Copilot format

```
---
name: agent-name
description: 'One-line purpose'
---
```

- No tool field: Copilot agents use the default toolset
- Dispatching sub-agents requires an `agents: ['agent-name', ...]` list; omit `tools` to keep all tools

## Tool mapping

| Task need | Claude `tools` | opencode `permissions` |
|---|---|---|
| Read files | Read | `read` allow |
| Search | Glob, Grep | `glob` + `grep` allow |
| Edit files | Write, Edit | `edit` allow |
| Run commands | Bash | `shell` allow |
| Load skills | (skill tool) | `skill` allow |
| Dispatch sub-agents | `Task` / `Agent` | `mode: subagent` or `all` |
| Fetch URLs | Fetch | `webfetch` |

## Dispatch declaration per platform

An agent that dispatches sub-agents must declare the capability in its frontmatter, or the dispatch silently fails on that platform:

| Platform | Mechanism | Declaration |
|---|---|---|
| opencode | agent `mode` | `mode: subagent` or `all` is dispatchable; `primary` is rejected as a target |
| Claude Code | `Task` tool (alias `Agent`) | include `Task` in the `tools:` list |
| VS Code Copilot | `agents` list + the `agent` tool | `agents: ['planner', ...]`; omit `tools` to keep all tools |

## Default postures

- **Deny network by default**: add `webfetch`/`websearch` deny rules (opencode) and omit `Fetch`/`WebSearch` (Claude) unless the agent's task needs the network
- **Read-only agents**: opencode adds `edit *` deny first; Claude omits write tools from `tools:`
- **Folder-scoped writers**: opencode denies `edit *`, then allows the artifact path after the deny; Claude narrows via a smaller `tools` list

# Call Stack Trace Conventions

## Format

```
[N] MethodSignature(params)
  File: project-relative/path/File.java:Line
  Parameters: name1=value1, name2=value2
  Returns: ReturnValue (Type)
  Code:
  │  Line: relevant code
  ╰─→ [N+1] NextMethod(params)
```

Each frame includes the method signature, file path + line number, parameter values (omit large payloads), and the return value.
It also carries 2-5 lines of relevant code and any side effects — DB writes, event publishing, external API calls.

## Termination

- Stop at the depth the user asked for, or at an external boundary: DB, HTTP, message send, or a library outside the repo.
- When no depth is stated, trace each branch to its first external call.
- Every deeper untraced branch becomes a ❓ Gap in the presentation.

## Hierarchy Notation

- `├─→` for first branch, `╰─→` for last branch
- `[async]` prefix for asynchronous calls
- `[condition]` for conditional branches
- `[repeated N×]` for loops
- `[repo: repo-name]` for cross-repo calls

## Correlation with Sequence Diagrams

A call that appears as sequence message `N` takes frame `N`; returns and self-calls consume no frame number:

```
Sequence:  A -> B: 3: findById(id)
Call Stack: [3] B.findById(id: String)
```

When a flow splits across several diagrams, or gaps make that numbering unreadable, number frames in trace order instead, citing the diagram on the branch line.

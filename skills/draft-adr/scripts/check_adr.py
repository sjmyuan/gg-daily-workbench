#!/usr/bin/env python3
"""check_adr.py — machine-check a compiled ADR's mechanical consistency.

Usage: python3 scripts/check_adr.py <adr-file.md> [...]
Rules (one sorted `finding:` line each): heading-order (required H2s present,
in template order); status (`* Status:` in draft|adopt|declined|superseded);
option-labels (Considered Options bullets, `### Option N` headings, and
`**Chosen:**` agree verbatim); marks (matrix mark equals the card's
Driver-impact mark per driver and option); plan (unique `C` IDs, non-empty
Verify and Rollback); tier (Tech Details without an Implementation Plan).
Prints `checks: N, findings: M, files: K`. Exit 0 clean; 1 findings;
2 usage error. Read-only; Python 3 standard library only.
"""

import re
import sys

REQUIRED = ["## Context and Problem Statement", "## Decision Outcome",
            "## Consequences", "## Decision Drivers", "## Considered Options",
            "## Evaluation of the Options"]
MARKS = ("✅", "⚠️", "❌")
DRIVER = re.compile(r"(HC|SP)\s*(\d+)")
OPT_NUM = re.compile(r"Option (\d+)")
STATUS = re.compile(r"^\* Status:\s*(\S+)", re.MULTILINE)
OPT_BULLET = re.compile(r"^\* (Option \d+): (.+?)\s*$", re.MULTILINE)
OPT_HEAD = re.compile(r"^### (Option \d+): (.+?)\s*$", re.MULTILINE)
CHOSEN = re.compile(r"\*\*Chosen:\*\* \"(Option \d+: .+?)\"")
PLAN_ROW = re.compile(r"^\|\s*`?(C\d+)`?\s*\|")

def cells(row):
    return [c.strip() for c in row.strip().strip("|").split("|")]

def section(text, start, end=None):
    i = text.find(start)
    if i < 0:
        return ""
    j = text.find(end, i + len(start)) if end else -1
    return text[i:j] if j > 0 else text[i:]

def check_file(path, findings):
    try:
        text = open(path, encoding="utf-8").read()
    except OSError:
        findings.append((path, "status", "unreadable file"))
        return 1
    n = 0
    pos = [text.find(h) for h in REQUIRED]
    if -1 in pos:
        missing = "; ".join(h for h, p in zip(REQUIRED, pos) if p < 0)
        findings.append((path, "heading-order", "missing: " + missing))
        n += 1
    elif pos != sorted(pos):
        findings.append((path, "heading-order", "sections out of template order"))
        n += 1
    m = STATUS.search(text)
    if not m:
        findings.append((path, "status", "no `* Status:` line"))
        n += 1
    elif m.group(1) not in ("draft", "adopt", "declined", "superseded"):
        findings.append((path, "status", "invalid value: " + m.group(1)))
        n += 1
    bullets = {f"{a}: {b}" for a, b in OPT_BULLET.findall(text)}
    heads = {f"{a}: {b}" for a, b in OPT_HEAD.findall(text)}
    if not bullets:
        findings.append((path, "option-labels", "no `* Option N: <name>` bullets"))
        n += 1
    for label in sorted(bullets - heads):
        findings.append((path, "option-labels", f"no evaluation heading for `{label}`"))
        n += 1
    for label in sorted(heads - bullets):
        findings.append((path, "option-labels", f"heading `{label}` has no considered bullet"))
        n += 1
    c = CHOSEN.search(text)
    if c and c.group(1) not in bullets:
        findings.append((path, "option-labels", f"Chosen `{c.group(1)}` matches no option"))
        n += 1
    matrix, card = {}, {}
    in_matrix, opt_cols, opt_head = False, [], None
    for line in section(text, "## Considered Options", "\n## ").splitlines():
        if line.startswith("| Driver |"):
            opt_cols = [OPT_NUM.match(h) for h in cells(line)[1:]]
            in_matrix = True
        elif in_matrix and line.startswith("|"):
            row = cells(line)
            d = DRIVER.search(row[0])
            if d and len(row) == len(opt_cols) + 1:
                key = f"{d.group(1)}{d.group(2)}"
                for col, cell in zip(opt_cols, row[1:]):
                    mark = next((k for k in MARKS if k in cell), None)
                    if col and mark:
                        matrix[(key, "Option " + col.group(1))] = mark
    for line in text.splitlines():
        h = OPT_HEAD.match(line)
        if h:
            opt_head = h.group(1)
        if line.startswith("|") and DRIVER.search(cells(line)[0]):
            row = cells(line)
            d = DRIVER.search(row[0])
            mark = next((k for k in MARKS if k in row[1]), None) if len(row) > 2 else None
            if d and mark and opt_head:
                card[(f"{d.group(1)}{d.group(2)}", opt_head)] = mark
    for (drv, opt), mark in sorted(matrix.items()):
        got = card.get((drv, opt))
        if got and got != mark:
            findings.append((path, "marks", f"driver {drv} option {opt}: matrix {mark} vs card {got}"))
            n += 1
    has_plan = "## Implementation Plan" in text
    if "#### Tech Details" in text and not has_plan:
        findings.append((path, "tier", "Tech Details present without an Implementation Plan"))
        n += 1
    if has_plan:
        seen = set()
        for line in section(text, "## Implementation Plan", "\n## ").splitlines():
            pm = PLAN_ROW.match(line)
            if not pm:
                continue
            row = cells(line)
            if len(row) < 6:
                findings.append((path, "plan", f"row {pm.group(1)} has < 6 columns"))
                n += 1
                continue
            if not row[4]:
                findings.append((path, "plan", f"row {pm.group(1)} has no Verify"))
                n += 1
            if not row[5]:
                findings.append((path, "plan", f"row {pm.group(1)} has no Rollback"))
                n += 1
            if pm.group(1) in seen:
                findings.append((path, "plan", f"duplicate change ID {pm.group(1)}"))
                n += 1
            seen.add(pm.group(1))
    return n

def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    findings = []
    for path in argv[1:]:
        check_file(path, findings)
    for path, rule, detail in sorted(findings):
        print(f"finding: {rule} — {path}: {detail}")
    print(f"checks: {len(REQUIRED) + 5}, findings: {len(findings)}, files: {len(argv) - 1}")
    return 1 if findings else 0
if __name__ == "__main__":
    sys.exit(main(sys.argv))

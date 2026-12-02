#!/usr/bin/env python3
"""Check a skill's <context-loading-guide> router.

Usage:
    check_context_routing.py [options] PATH [PATH ...]

PATH may be a skill directory (holds SKILL.md), a skills root whose
subdirectories are skills, or a SKILL.md file.

Codes:
    SHAPE      guide missing, or a row with the wrong cell count / an empty cell
    AMBIGUOUS  a bare stem resolves to both examples/ and reference/, and no
               column header names the folder
    RESTATED   the Provides cell repeats the filename stem
    UNROUTED   an on-demand file has no route: neither a path mention in
               SKILL.md nor a guide row

Options:
    -h, --help  Show this help.

Output: one finding per line, `path:line: CODE message`, sorted by path then line.
Exit codes: 0 clean, 1 findings, 2 usage error.
"""

import os
import re
import sys

GUIDE = "context-loading-guide"
FILE_RE = re.compile(r"[A-Za-z0-9_-]+\.md")
CELL_SPLIT = re.compile(r"(?<!\\)\|")


def cells(line):
    return [c.strip() for c in CELL_SPLIT.split(line.strip())[1:-1]]


def is_separator(line):
    return bool(re.fullmatch(r"\|[\s:|-]+\|", line.strip()))


def skill_dirs(argv):
    found = []
    for path in argv:
        if os.path.isfile(path) and os.path.basename(path) == "SKILL.md":
            found.append(os.path.dirname(os.path.abspath(path)))
        elif os.path.isdir(path):
            if os.path.isfile(os.path.join(path, "SKILL.md")):
                found.append(os.path.abspath(path))
            else:
                for name in sorted(os.listdir(path)):
                    sub = os.path.join(path, name)
                    if os.path.isfile(os.path.join(sub, "SKILL.md")):
                        found.append(os.path.abspath(sub))
        else:
            print(f"{path}:0: SHAPE not a skill directory or SKILL.md", file=sys.stderr)
            return None
    return found


def on_demand(skill):
    for folder in ("examples", "reference"):
        path = os.path.join(skill, folder)
        if not os.path.isdir(path):
            continue
        for name in sorted(os.listdir(path)):
            if name.endswith(".md"):
                yield folder, name, name[:-3]


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__.strip())
        return 2 if not argv else 0
    skills = skill_dirs(argv)
    if skills is None:
        return 2

    findings = []
    for skill in skills:
        md = os.path.join(skill, "SKILL.md")
        with open(md, encoding="utf-8") as fh:
            text = fh.read()
        lines = text.splitlines()
        label = os.path.join(os.path.basename(skill), "SKILL.md")
        files = list(on_demand(skill))

        start = next((i for i, l in enumerate(lines) if f"<{GUIDE}>" in l), None)
        end = next((i for i, l in enumerate(lines) if f"</{GUIDE}>" in l), None)
        guide_rows, header = [], []
        if start is None or end is None:
            if files:
                findings.append((label, 1, "SHAPE", f"no <{GUIDE}> but {len(files)} on-demand files"))
        else:
            for i in range(start + 1, end):
                line = lines[i]
                if not line.strip().startswith("|") or is_separator(line):
                    continue
                row = cells(line)
                if not header:
                    header = row
                    continue
                guide_rows.append((i + 1, row))

            for lineno, row in guide_rows:
                if len(row) != len(header):
                    findings.append((label, lineno, "SHAPE",
                                     f"{len(row)} cells, header has {len(header)}"))
                    continue
                for name, value in zip(header, row):
                    if not value:
                        findings.append((label, lineno, "SHAPE", f"empty {name} cell"))
                if not guide_rows:
                    continue
                provides = row[1] if len(row) > 2 else ""
                stems_in_file = [t for t in FILE_RE.findall(row[-1]) if "/" not in t]
                if provides and len(stems_in_file) == 1 and len(row) > 2:
                    stem = stems_in_file[0][:-3]
                    named = re.sub(r"\.md\b", "", provides)
                    norm = re.sub(r"[^a-z0-9]", "", named.lower())
                    if norm == re.sub(r"[^a-z0-9]", "", stem.lower()):
                        findings.append((label, lineno, "RESTATED",
                                         f"Provides repeats the filename stem '{stem}'"))

        # Ambiguity: a bare stem present in both folders, in a column whose
        # header does not name the folder.
        stems = {}
        for folder, name, stem in files:
            stems.setdefault(stem, set()).add(folder)
        for lineno, row in guide_rows:
            for idx, cell in enumerate(row):
                for token in FILE_RE.findall(cell):
                    if "/" in token:
                        continue
                    stem = token[:-3]
                    if len(stems.get(stem, ())) < 2:
                        continue
                    head = header[idx] if idx < len(header) else ""
                    if "reference/" not in head and "examples/" not in head:
                        findings.append((label, lineno, "AMBIGUOUS",
                                         f"'{token}' exists in examples/ and reference/; header '{head}' names no folder"))

        # Routing: a path mention anywhere in SKILL.md, or a stem in a guide row.
        guide_text = " ".join(" ".join(r) for _, r in guide_rows)
        for folder, name, stem in files:
            if f"{folder}/{name}" in text:
                continue
            if stem in guide_text:
                continue
            findings.append((label, 1, "UNROUTED",
                             f"{folder}/{name} has no route in SKILL.md"))

    for label, lineno, code, message in sorted(findings):
        print(f"{label}:{lineno}: {code} {message}")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

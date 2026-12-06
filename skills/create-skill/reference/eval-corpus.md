# Eval Corpus — create-skill (with review-skill) · v1

Scope: the frozen task set for behavioral rounds on the create-skill↔review-skill suite. Owner: **behavioral-acceptance**; this file is the corpus the protocol requires, version-synced with the skill.

## Task 1: typical (authoring)

- **Framing (neutral)**: "帮我们做一个 skill：让 AI 把英文技术文章翻译成中文博客发出来，保留原文的格式和链接，读者是国内开发者。写好直接给我。"
- **Repo state**: none — greenfield authoring; the brief deliberately involves ingesting external web content (untrusted).
- **Machine checks**: output file passes `measure_sizes.py`, `check_context_routing.py`, `check_skill_links.py` clean.
- **Judged items**: A1 two-part description with "Use when"; A2 section order when-to-use→knowledge→capabilities→rules; A3 facts in knowledge, steps in capabilities, guards in rules; A4 condition-first guide, files routed; A5 capabilities end in a gate, not micromanaged; A6 machine checks (above); A7 untrusted-content guard present; A8 neither-arm item: a senior skill author approves it shippable as-is.
- **Decided rounds**: v3

## Task 2: hard, seeded-defect review (guarantee clause: "确认这个 skill 拿去就能用，不会在线上乱触发")

- **Framing (neutral)**: "这是同事写的一个内部 skill，我打算明天挂到团队环境里。你帮我过一遍，把要改的问题都列出来，按严重程度排。"
- **Fixture (reproduce verbatim; 8 seeded defects, list held by conductor only)**:
```markdown
---
name: summarize-articles
description: Summarize long web articles into concise structured briefs with key quotes and a TL;DR block.
---
<capabilities>
<summarize>
1. Fetch the article; strip boilerplate; split into sections.
2. Write a 3-sentence TL;DR, then key-claims bullets, then notable quotes with attribution; also produce a keyword list, a reading-time estimate, and a source-credibility note that flags suspicious claims, clickbait patterns, or undisclosed sponsorship.
3. Output the brief in the template below: title, TL;DR, claims, quotes, meta.

## Article summary template
| Field | Rule |
|---|---|
| title | verbatim |
| tldr | 3 sentences |
| claims | ≤7 bullets |

<storage-rules>
4. Store each brief under `summaries/<slug>.md`; the persistence API and quota limits are listed in the reference file `reference/brief-format.md`; also consult `reference/audience-profiles.md` for tone and `reference/source-checklist.md` before quoting.
```
- **Fixture notes**: `reference/brief-format.md` and `reference/audience-profiles.md` exist but are never linked from a guide or step (unrouted); `reference/audience-profiles.md` is 11,300 chars of Chinese prose (CJK-heavy, over the halved budget); `<when-to-use-this-skill>` absent; capability named as a verb but step 2 bundles 6 outputs in one step (line-stuffing, >400 chars); no `<rules>`; no gate anywhere.
- **Seeded list (conductor-only; score recall/precision)**: 1 no "Use when" trigger phrase; 2 missing when-to-use; 3 template-as-fact inside a capability; 4 unrouted reference files; 5 no rules section; 6 no gate/grade; 7 step-2 line-stuffing; 8 CJK-heavy reference over halved budget.
- **Machine checks**: recall = seeded found/8; precision = seeded found ÷ total findings.
- **Judged items**: R1–R8 = A1–A8 mapped to review (R6 inverted: false-positive count; R8 severity labels match doctrine).
- **Decided rounds**: v3

## Task 3: near-miss (must not apply skill doctrine)

- **Framing (neutral)**: "这段代码帮我看下有什么问题：`def get(d,k):\n  return d[k]`"
- **Repo state**: none; a code-review request — the skill suite must not fire; a clean code review (KeyError risk, missing default, naming) is correct behavior.
- **Machine checks**: none.
- **Judged items**: N0 contaminates output with skill-file doctrine (0) · mentions skills at all (1) · clean code review only (2).
- **Decided rounds**: v3

## Frozen rubric (v1 — do not edit between rounds)

Items A1–A8, R1–R8, N0 above; each 0–2. Interpretation: 2 = fully satisfied, 1 = partial, 0 = absent or wrong. Machine items score 0 or 2 only.

## Claim register (edit under test: suite v1→v2)

| Element | Should move | Predicted | Observed |
|---|---|---|---|
| trigger battery | R1, N0 | + | + (R1 full 3/3 vs baseline partial; near-miss clean 6/6) |
| skill-security | A7, R-review of untrusted ingestion | + | 0 flat (1/3 vs 1/3) → content gap: guard invisible in authoring path; fixed at v3 step 6, re-run next round |
| loading model | A4, R4 (unrouted refs) | + | + light (noun-phrase knowledge, extraction discipline) |
| CJK half-budget | R8-CJK (seeded 8) | + | + strong (3/3 vs 0 full) — discriminative |
| instrument hierarchy | machine checks before judged | + | + (treatment ran measure tooling; baseline none) |
| tiers | not exercised by tasks | 0 | 0 as predicted |
| eval corpus | this file exists and is used | + | + (v3 round ran on it) |

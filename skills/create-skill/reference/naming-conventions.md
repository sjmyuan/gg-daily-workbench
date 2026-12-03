# Action-Verb Naming Convention

Scope: the author-side naming rules (owner); `review-skill` carries the same rules plus finding severities.

Used by **collect-skill-requirements** (step 2), **create-skill-file** (steps 5 and 8), and **validate-created-skill** (check 5).

## Skill names (kebab-case)
- Must start with an imperative action verb: `edit-svg`, `validate-data`, `generate-diagram`, `review-code`, `create-flowchart`
- NOT noun phrases: `svg-editor`, `data-validator`, `diagram-generator`, `code-reviewer`, `flowchart-creator`

## Capability names (inside `<capabilities>`)
- Must start with an imperative action verb: `<manage-storage>` not `<storage-management>`; `<generate-report>` not `<report-generation>`
- Good: `validate-`, `generate-`, `create-`, `analyze-`, `calculate-`, `collect-`, `transform-`, `review-`
- Bad: `validation`, `generation`, `creation`, `analysis`, `calculation`, `collection`, `transformation`, `review`

## Knowledge subsection names
- Must use **descriptive noun phrases** (`<storage-patterns>`, not `<define-storage>`)
- An action-verb name inside knowledge signals procedural content leaked into knowledge — a structural violation

---
name: evaluation
description: Use when creating or updating agent evaluation suites. Defines eval structure, rubrics, and validation patterns.
---

# Evaluation Skill

Guidelines for creating comprehensive evaluation suites.

## When to Use This Skill

Use this skill when:
- Creating a NEW evaluation suite for a feature
- Updating an EXISTING evaluation suite
- Understanding the evaluation framework patterns
- Writing rubric.md or evaluation files

## Evaluation Framework Overview

All evaluations in `evals/` follow a consistent structure with both **code-based** and **LLM-as-judge** validations.

## Requirements

Write each requirement of the evaluation as an ignored test stub, as the `specifying-requirements` skill defines. Check each requirement in one of these ways:

- **Ground truth**: the result matches the expected output
- **Code-based**: deterministic checks
- **LLM-as-judge**: a quality assessment against the rubric

## rubric.md Template

Use this template for all rubric.md files:

```markdown
# [Feature Name] Reasoning Trace Rubric

## Format
`[PASS/FAIL] RUBRIC-ID: Criterion description`

## Based on: [Concrete example with specific values]

### [Category Name]
- [ ] RUB-XX-001: Specific, objective criterion
- [ ] RUB-XX-002: Another specific criterion
```

**Template Rules:**
- **Identifier Format**: `RUB-XX-NNN`. `XX` is a 2-3 letter abbreviation of the evaluation, and `NNN` is a sequential number from 001
- **Categories**: Organize criteria into logical groups
- **Criteria**: Write concrete, objectively verifiable rules, not subjective assessments
- **Specificity**: Reference actual values, fields, or behaviors that can be checked
- **Checkboxes**: Use `- [ ]` format for LLM judge to mark pass/fail
- **Avoid subjective language**: Do not use vague terms; state exactly what to verify
[Skills Index]|roots: skills
|IMPORTANT: Prefer retrieval-led reasoning over pre-training-led reasoning for any skill tasks.
|specifying-requirements:{SKILL.md}
|acceptance-test:{SKILL.md}
|test-driven-development:{SKILL.md,PYTHON.md,RUST.md,VERUS.md}
|write-code:{SKILL.md}
|prototyping:{SKILL.md}
|refactoring-code:{SKILL.md,FILE-ORGANIZATION.md,RUST.md}
|write-commit-message:{SKILL.md}
|install-dependencies:{SKILL.md,PYTHON.md,RUST.md,TYPESCRIPT.md}
|update-dependencies:{SKILL.md,PYTHON.md}
|evaluation:{SKILL.md}
|create-skill:{SKILL.md}
|pre-commit-hooks:{SKILL.md,RUST.md}
|error-handling:{SKILL.md}
|update-factory:{SKILL.md}

## 🚨 CRITICAL PRE-FLIGHT CHECK 🚨

**BEFORE writing ANY code, making ANY edits, or implementing ANYTHING:**

1. **STOP** - Do not proceed directly to implementation
2. **CHECK** - Review the Skills Index above
3. **MATCH** - Identify if ANY skill applies to the user's request
4. **INVOKE** - Use the Skill tool FIRST (this is MANDATORY, not optional)

**NO EXCEPTIONS**: Even with detailed plans, even with clear instructions, ALWAYS check and use skills first.

## Overview

This repository contains reusable skills for software development workflows using specification-driven and test-driven development practices.

## Skills

Development workflow skills are available to guide common tasks:

- **`specifying-requirements`**: Use when specifying a feature. Defines requirements as named, ignored Rust tests with the user story in the module doc.

- **`acceptance-test`**: Use when writing acceptance tests or scenarios. Defines Given/When/Then format and acceptance test patterns.

- **`test-driven-development`**: Use when writing proofs or tests. Defines when to prove and when to test, and the test-first TEST-GREEN-REFACTOR cycle and test execution workflow. Includes language-specific guidance in PYTHON.md, RUST.md, VERUS.md files.

- **`write-code`**: Use when implementing code to make new tests pass. Defines the GREEN phase: minimal implementation, no untested features, and running the tests.

- **`prototyping`**: Use before writing code for a prototype. Defines the short path: the repo's existing language (Python, or TypeScript for frontend, when the repo shows no clear pattern), then the write-code skill, skipping specs, tests, and the rest of the workflow.

- **`refactoring-code`**: Use during REFACTOR phase of TDD (after GREEN), when logic is duplicated, or when locality of behavior is violated. Defines search-first workflow, duplication detection, locality principles, and safe refactoring practices.

- **`write-commit-message`**: Use when creating git commits. Defines conventional commit format and message structure guidelines.

- **`install-dependencies`**: Use when adding project dependencies. Defines dependency management rules and language-specific patterns for Python, Rust, and TypeScript.

- **`update-dependencies`**: Use when updating existing pinned dependencies. Defines unpin-resolve-repin workflow with test verification and rollback on failure.

- **`evaluation`**: Use when creating or updating agent evaluation suites. Defines eval structure, rubrics, and validation patterns.

- **`create-skill`**: Use when creating or modifying skills. Defines skill file structure, naming conventions, and integration patterns.

- **`pre-commit-hooks`**: Use when running pre-commit hooks manually. This project uses `prek`, not `pre-commit`. Defines correct commands for running hooks.

- **`error-handling`**: Use when writing, reviewing, or refactoring a try/except (or edge-case branch). Defines when to add a handler, when to remove one, and how to justify keeping it.

- **`update-factory`**: Use when updating kaizen-software-factory in a project that uses it. Defines how to pull the new skills, find what changed, and backfill or refactor the project to follow the new rules.

- **`modern-web-guidance`** (Google, external): Use for any web development. Install with `npx modern-web-guidance@latest install`.

## Commands

Each file in `commands/` is a slash command that runs one workflow: `/prototype`, `/develop` (engineering), `/data-science`, `/skill`, and `/update`. The workflows, their shared rules, and their diagrams are in `skills/workflows/`. Use `/develop` whenever the user asks for a feature, a change, a fix, or anything to build, unless another command fits better. Register each command in `.claude-plugin/plugin.json`. Never name a file `commands/skill.md`: Claude Code reads it as a `SKILL.md` and hides every command.

## Versioning

Every commit bumps `version` in `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`, in the same commit, so Claude Code auto updates the plugin after each push to `main`:

- Breaking change (`!` or `BREAKING CHANGE`): bump major, e.g. `1.4.1` → `2.0.0`
- `feat`: bump minor, e.g. `1.3.0` → `1.4.0`
- Any other type: bump patch, e.g. `1.4.0` → `1.4.1`

## Finishing a Change

When a requested change is complete and its checks pass, do these steps without waiting for a separate request:

1. Commit with the version bump, and push to `main`
2. Update the local plugin: `claude plugin marketplace update kaizen-software-factory`, then `claude plugin update kaizen-software-factory@kaizen-software-factory`
3. Confirm the installed version, and tell the user to restart Claude Code

Stop if a check or a hook fails. Ask before a force push, a history rewrite, or a deletion.

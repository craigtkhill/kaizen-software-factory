# Kaizen Software Factory

```
   _____ ____  ____
  / ___// __ \/ __ \
  \__ \/ / / / / / /
 ___/ / /_/ / /_/ /
/____/_____/_____/

          Spec-Driven Development
```

**Spec-driven skills: humans specify what to build and how to verify it, agents build in fast loops until it passes.**

## Workflows

Each workflow has its own slash command. If another command has the same name, use the full name, such as `/kaizen-software-factory:develop`.

Each workflow with requirements has two loops:

- **Human loop**: the human specifies what to build and how to verify it. The human describes each requirement in their own words. The agent asks about every gap in the what and the why, then writes it as `I want X so that I can Y`, with a confirmed given/when/then example. The human does not check the result: the examples do.
- **Agent loop**: agents build and verify against the examples, and repeat until everything passes. A faster loop runs more often before the work moves on.

### `/prototype`

Quick code to try an idea. The agent checks each example by hand.

![/prototype workflow](skills/workflows/prototype.svg)

### `/develop`

A full engineering feature. Each example becomes a proof, or a test when a proof does not fit.

![/develop workflow](skills/workflows/develop.svg)

### `/data-science`

A full data feature, verified by an evaluation.

![/data-science workflow](skills/workflows/data-science.svg)

### `/skill`

Create or change a skill.

![/skill workflow](skills/workflows/skill.svg)

### `/update`

Pull the new factory skills, then backfill or refactor the project to follow every rule that changed.

![/update workflow](skills/workflows/update.svg)

### Diagrams

Each diagram is generated from the workflow file with the same name in [`skills/workflows/`](skills/workflows). Each `with loop(...)` block is a box in the diagram:

```bash
uv run python -I scripts/create_diagram.py skills/workflows
```

## Quick Start

### Installation

Kaizen Software Factory installs only as a Claude Code plugin, with auto update. See the **[Claude Code plugin guide](docs/install/CLAUDE-CODE.md)**.

```bash
/plugin marketplace add https://github.com/craigtkhill/kaizen-software-factory
/plugin install kaizen-software-factory@kaizen-software-factory
```

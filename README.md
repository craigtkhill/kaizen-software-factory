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

## Workflow

![Workflow](workflow.svg)

The `sdd` skill has four separate modes:

- **Skill**: create or change a skill.
- **Update**: pull the new factory skills, then backfill or refactor the project to follow every rule that changed.
- **Prototype**: quick code to try an idea. The agent checks each example by hand.
- **Development**: a full feature. Each example becomes a test.

Each mode with requirements has two loops:

- **Human loop**: the human specifies what to build and how to verify it. The human describes each requirement in their own words. The agent asks about every gap in the what and the why, then writes it as `I want X so that I can Y`, with a confirmed given/when/then example. The human does not check the result: the examples do.
- **Agent loop**: agents build and verify against the examples, and repeat until everything passes. A faster loop runs more often before the work moves on.

The diagram is generated from [`workflow.py`](skills/sdd/workflow.py). Each `with loop(...)` block in it is a box in the diagram:

```bash
uv run python -I skills/sdd/create_diagram.py skills/sdd/workflow.py workflow.svg
```

## Quick Start

### Installation

Choose your agent harness and follow the installation guide:

- **[Claude Code](docs/install/CLAUDE-CODE.md)** - Setup for Claude Code users
- **[Codex](docs/install/CODEX.md)** - Setup for Codex users
- **[OpenCode](docs/install/OPENCODE.md)** - Setup for OpenCode users
- **[Pi](docs/install/PI.md)** - Setup for Pi users
- **[Other Agents](docs/install/OTHER-AGENTS.md)** - Setup for other agent harnesses

### Install as Claude Code Plugin

```bash
/plugin marketplace add https://github.com/craigtkhill/kaizen-software-factory
/plugin install kaizen-software-factory@kaizen-software-factory
```

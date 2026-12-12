---
name: update-factory
description: Use when updating kaizen-software-factory in a project that uses it. Defines how to pull the new skills, find what changed, and backfill or refactor the project to follow the new rules.
---

# Update the Factory

A project that uses the factory must follow its skills. When the skills change, the project's code, tests, and structure must change with them. This skill pulls the new skills, then checks the project against every rule that changed and fixes it.

The human specifies, the agent does the work. Ask the human only for a requirement or an example that the project does not have. Never invent one.

## 1. Find the version the project follows

The factory lives in the harness folder of the project: `.claude`, `.codex`, `.opencode`, or `.pi`. Find the folder that holds the factory. In the commands below, `<harness>` is that folder.

- **Submodule install:** the committed submodule pointer is the version. Read it with `git rev-parse HEAD:<harness>`.
- **Plugin install:** read the commit from `.kaizen-factory` in the project root.
- **Neither:** this is the first check. Every rule is new, so check the project against all the skills.

## 2. Pull the new version

- **Submodule install:** `git -C <harness> pull origin main`
- **Plugin install:** update the plugin, then clone `https://github.com/craigtkhill/kaizen-software-factory` to a temporary folder to read the diff.

## 3. List the rules that changed

```bash
git -C <harness> diff <old>..<new> -- skills/
```

For a plugin install, run the diff in the temporary clone.

Read each changed hunk. Write one line for each rule that was added or changed, with its skill name. Skip changes to wording that do not change what the project must do.

## 4. Check the project against each rule

For each rule, search the project for code, tests, and files that break it. Record each place with its path. A rule with no places needs no change.

## 5. Fix each rule

Work one rule at a time, in the agent loop:

1. Backfill or refactor every place for that rule. Use the skill that the rule comes from.
2. **Use the `pre-commit-hooks` skill** and run the tests. Repeat until both pass.
3. **Use the `write-commit-message` skill.** Make one commit for each rule.

If a fix needs a requirement or an example that the project does not have, ask the human for it as the `sdd` skill does: clarify the what and the why, write it as `I want X so that I can Y.`, then confirm a given/when/then example.

If a fix is blocked, skip it and record why.

## 6. Record the new version

- **Submodule install:** `git add <harness>`, then commit `chore: update kaizen-software-factory to <short new commit>`.
- **Plugin install:** write the new commit to `.kaizen-factory`, then commit it with the same message.

Do this last, so the version moves only after the project follows it.

## 7. Report

List each rule that changed, the places fixed, the commits made, and each skipped fix with its reason.

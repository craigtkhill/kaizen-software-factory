# Update Spec-Driven Development - Other Agent Harnesses

Ask your agent to use the `update-factory` skill. It pulls the new skills, checks your project against every rule that changed, and backfills or refactors your project to follow them.

To pull the new skills by hand without the check, run these commands from your **project root**.

Replace `<harness-name>` with your agent harness's config directory name (e.g., `claude`, `cursor`, `codex`).

```bash
cd .<harness-name>
git pull origin main
cd ..
git add .<harness-name>
git commit -m "chore: update kaizen-software-factory submodule"
```

# Update Kaizen Software Factory - Codex

Ask your agent to use the `update-factory` skill. It pulls the new skills, checks your project against every rule that changed, and backfills or refactors your project to follow them.

To pull the new skills by hand without the check, run these commands from your **project root**.

```bash
cd .codex
git pull origin main
cd ..
git add .codex
git commit -m "chore: update kaizen-software-factory submodule"
```

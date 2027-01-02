---
name: update-dependencies
description: Use when updating existing pinned dependencies. Defines unpin-resolve-repin workflow with test verification and rollback on failure.
---

# Update Dependencies

Updates pinned dependency versions safely by letting the package manager resolve new versions, then repinning and verifying with tests.

## Scope

Decide what to update before starting:

- **Single package**: Update one specific dependency
- **All packages**: Update every dependency in the project

## Workflow

### 1. Snapshot current state

Start from a clean working tree, so that `git checkout` can restore the dependency file and the lock file. If there are uncommitted changes, stash them:

```bash
git stash --include-untracked -m "pre-dependency-update"
```

### 2. Unpin versions

Remove version pins from the dependencies you want to update, or set them to `"*"` where the file needs a value (`Cargo.toml`, `package.json`):

- **Single package**: Remove the version pin from that one entry
- **All packages**: Remove version pins from all entries

### 3. Resolve new versions

Run the package manager to resolve and install the latest versions.

- **Single package**: Use the package manager's targeted upgrade command
- **All packages**: Use the package manager's full upgrade command

### 4. Read resolved versions

Read the resolved versions from the install output or lock file.

### 5. Repin exact versions

Update the dependency file with the exact versions the resolver chose.

### 6. Verify resolution is consistent

Run the package manager again to confirm the pinned versions match.

### 7. Migrate breaking changes

Check each updated dependency for breaking changes, using the changelog or release notes. Look first at major version bumps.

If there are breaking changes, migrate the code to the new API before committing. Do not commit an update that leaves the code broken or deprecated.

A new version that breaks a tool, such as a type checker, linter or build, is a breaking change too. Read the tool's error message and the release notes, and apply the migration they name: a new config entry, a companion package, or a changed import. Run all checks again after each fix.

### 8. Run all checks

Run every check the project uses: the full test suite, the type checker, the linters and the build. Compare the errors with the errors before the update; only new errors are failures.

### 9. Handle test failure

If tests fail after updating:

1. Identify which dependency caused the failure
2. Read the full error message, and apply the fix it names or the migration in the release notes
3. Run all checks again, and repeat until they pass
4. Roll back only when no fix exists, such as an upstream bug with no workaround. Stay on the newest version that passes, and report the dependency, the version, the error and each fix you tried
5. Ask the user before you keep a dependency on an older major version
6. Consider updating dependencies individually to isolate the problem

### 10. Restore the stashed changes

If you stashed changes in step 1, restore them after the update is committed or rolled back:

```bash
git stash pop
```

If the restore gives a conflict, resolve it and keep both the new pins and the stashed work. Git keeps the stash until you drop it.

## Language-Specific Details

- Python: See [PYTHON.md](PYTHON.md)

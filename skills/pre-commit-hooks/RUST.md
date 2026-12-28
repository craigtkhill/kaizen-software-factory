# Pre-Commit Hooks: Rust

Rust projects use the following hooks. Pre-commit hooks run on every commit; pre-push hooks run on push.

## Pre-Commit Hooks

### cargo-fmt

Enforces consistent code formatting.

```yaml
- id: cargo-fmt
  name: cargo fmt
  entry: cargo fmt --all --check
  language: system
  pass_filenames: false
  types: [rust]
```

### cargo-clippy

Runs the Rust linter and fails on any warnings.

```yaml
- id: cargo-clippy
  name: cargo clippy
  entry: cargo clippy --all-targets -- -D warnings
  language: system
  pass_filenames: false
  types: [rust]
```

## Pre-Push Hooks

### cargo-verus

Checks every proof and rejects `assume` and `admit`.

```yaml
- id: cargo-verus
  name: cargo verus
  entry: cargo verus focus -- --no-cheating
  language: system
  pass_filenames: false
  stages: [pre-push]
```

### cargo-nextest

Runs the full test suite before pushing. `--no-tests=pass` allows a crate that has only proofs.

```yaml
- id: cargo-nextest
  name: cargo nextest
  entry: cargo nextest run --no-tests=pass
  language: system
  pass_filenames: false
  stages: [pre-push]
```

### cargo-audit

Checks dependencies for known security vulnerabilities.

```yaml
- id: cargo-audit
  name: cargo audit
  entry: cargo audit
  language: system
  pass_filenames: false
  stages: [pre-push]
```

### cargo-deny

Checks dependency licenses, bans, and advisories.

```yaml
- id: cargo-deny
  name: cargo deny
  entry: cargo deny check
  language: system
  pass_filenames: false
  stages: [pre-push]
```

### cargo-llvm-cov

Enforces a minimum line coverage threshold. Coverage does not count proofs, so set the threshold for the code without a proof.

```yaml
- id: cargo-llvm-cov
  name: cargo coverage
  entry: cargo +nightly llvm-cov --lib --fail-under-lines <threshold>
  language: system
  pass_filenames: false
  stages: [pre-push]
```

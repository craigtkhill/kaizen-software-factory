# Rust Dependency Management

## Workflow Example

Rust dependencies are declared in `Cargo.toml`.

### Step 1: Add the dependency with a wildcard, then resolve to the newest version:

```toml
[dependencies]
serde = "*"
```

```bash
cargo update serde
```

### Step 2: Read the resolved version from `Cargo.lock`:

```bash
cargo tree --depth 1
```

### Step 3: Pin the exact version in Cargo.toml:

```toml
[dependencies]
serde = "=1.0.219"
```

Keep the `=`. Cargo reads `"1.0.219"` as a range that also allows newer `1.x` versions.

### Step 4: Verify:

```bash
cargo build
```

### Exception: `vstd`

`vstd` must match the installed Verus release, and `"*"` does not resolve. Run `cargo verus new --lib example` in a temporary folder and copy its exact `vstd` version. Change it only when you update Verus.

## Update Dependencies

Set the version back to `"*"`, then do steps 1 to 4 again. To update every dependency, run `cargo update` without a name.

## Checking Available Features

Before enabling a crate feature, run `cargo info <crate-name>` to see its available features. Enable only the features you need:

```toml
[dependencies]
tokio = { version = "=1.44.1", features = ["rt", "macros"] }
```

## Lock File

Rust uses `Cargo.lock` to lock resolved versions. Always commit this file after adding/updating dependencies.

## Alphabetical Ordering

Keep dependencies in alphabetical order for easier management.

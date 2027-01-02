# TypeScript/JavaScript Dependency Management

This project uses **npm** for TypeScript/JavaScript dependency management.

## Workflow Example

Dependencies are declared in `package.json`. Use the same steps for `devDependencies`.

### Step 1: Add the dependency with a wildcard, then resolve to the newest version:

```json
{
  "dependencies": {
    "react": "*"
  }
}
```

```bash
npm install
npm update react
```

### Step 2: Read the resolved version:

```bash
npm ls --depth=0
```

### Step 3: Pin the exact version in package.json:

```json
{
  "dependencies": {
    "react": "19.1.0"
  }
}
```

### Step 4: Verify:

```bash
npm install
```

## Update Dependencies

Set the version back to `"*"`, then do steps 1 to 4 again. To update every dependency, run `npm update` without a name.

## Lock File

npm uses `package-lock.json` to lock resolved versions. Always commit this file after adding/updating dependencies.

## Alphabetical Ordering

Keep dependencies in alphabetical order for easier management.

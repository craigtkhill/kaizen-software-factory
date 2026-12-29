---
name: write-code
description: Use when implementing code to make new tests pass. Defines the GREEN phase: minimal implementation, no untested features, and running the tests.
---

# Write Code

Write the code that makes the new tests pass. In Rust, a "test" here is a Verus proof or a test. Run this skill after the `test-driven-development` skill has written the tests.

## GREEN: Write Minimal Implementation

Write the MINIMUM code to make the tests pass.

**Key principle**: Don't add features not yet tested. Don't over-engineer.

**Run the tests again:**
- Run the tests to verify they now pass
- Expected outcome: GREEN (tests pass)

Then run ALL proofs and ALL tests in the project to verify nothing broke.

## Rules

- Write ONLY enough code to make the current test pass
- Don't add features not yet tested
- Don't over-engineer solutions
- Prefer simple over clever
- Do not write comments, including `///` doc comments. Write only the comments that a skill requires
- Reuse existing infrastructure where possible
- For web development, use Google's `modern-web-guidance` skill (install: `npx modern-web-guidance@latest install`).

## Common Mistakes to Avoid

### ❌ Over-Implementing
- Adding features not yet tested
- Writing more code than needed to pass the test
- Implementing based on assumptions rather than tests

## After GREEN

- Use the `refactoring-code` skill to clean up once all tests pass

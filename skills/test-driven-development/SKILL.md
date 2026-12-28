---
name: test-driven-development
description: Use when writing proofs or tests. Defines when to prove and when to test, the test-first TEST-GREEN-REFACTOR cycle and test execution workflow; the GREEN implementation lives in the write-code skill.
---

# Test-Driven Development (TDD) Skill

This skill defines the proper TDD workflow: write test(s) first, implement minimal code and run the tests (GREEN), run ALL tests (VERIFY), repeat.

## Proof First, Test as the Fallback

In Rust, prove each requirement with Verus. Write a test only when a proof is not possible, is too cumbersome, or makes no sense. See [VERUS.md](VERUS.md) for how to decide and how to write the proof.

In this skill, "test" means the proof or the test of the requirement. The cycle is the same for both: write it first, implement, then run ALL proofs and ALL tests.

**Language-specific details**:
- For Rust projects: See [VERUS.md](VERUS.md) for proofs and [RUST.md](RUST.md) for tests
- For Python projects: See `test-driven-development/PYTHON.md` for pytest patterns, running tests, and Python-specific examples
- Other languages: Add new files to `test-driven-development/` directory as needed

## TDD Cycle: TEST → GREEN → REFACTOR

### How Many Tests to Write at Once?

**Write ONE test at a time when:**
- Design is uncertain or exploratory
- Domain is complex and unfamiliar
- You need to review and course correct after each step
- Implementation approach is unclear

**Write MULTIPLE tests upfront when:**
- Requirements are clear and well-understood
- Domain is familiar
- Design is straightforward
- You're confident in the implementation approach

### 1. TEST: Write the Test(s) First

Write the test(s) before the implementation. Go straight to GREEN.

### 2. GREEN: Write Minimal Implementation

**Use the `write-code` skill to write the minimal implementation and run the tests until they pass.**

### 3. VERIFY: Run ALL Tests

**CRITICAL**: After tests pass, run ALL tests to ensure nothing broke.

**Key principle**: Never break existing functionality.

**Run complete test suite:**
- Run all tests in the project
- Verify all tests pass (new and existing)
- Expected outcome: All tests GREEN

### 4. REFACTOR: Improve Code Quality

After tests pass, consider refactoring to improve code quality.

**Use the `refactoring-code` skill for detailed refactoring guidance.**

**Key principle**: Refactor only when tests are GREEN. Tests protect you during refactoring.

**When to refactor:**
- Code duplication exists
- Code is unclear or hard to understand
- Better patterns or abstractions are apparent
- Performance can be improved
- Before implementing new features that may duplicate existing patterns

**Refactoring safety:**
- Run ALL tests after each refactoring change
- If any test fails, revert and try a different approach
- Keep refactoring changes small and incremental

**Note**: Refactoring is optional on each cycle. You can skip if code is already clean.

### 5. REPEAT: Continue

After all tests pass, continue with next requirements and repeat the cycle.

## TDD Rules

### Rule 1: The Tests Are the Spec
- ✅ DO start from an `#[ignore = "to-implement"]` stub and remove `#[ignore]` when you write the test
- ✅ DO turn a user-confirmed example into the test, with its exact values: given = setup, when = the call, then = the assertion
- ✅ DO keep test names accurate; renaming a test changes the spec
- No markers to update: passing = done, ignored = not built

### Rule 2: Test First, Then Run Tests
1. **TEST**: Write the tests before the implementation
2. **GREEN**: Implement, then run the tests to see them PASS
3. **VERIFY**: Run **ALL tests** in the project to verify nothing broke

### Rule 3: Minimal Implementation
- Use the `write-code` skill; it writes ONLY enough code to make the current test pass

### Rule 4: Test One Thing
- Each test validates ONE behavior
- One assertion per test (unless assertions are intrinsically coupled)
- Clear test names describe what's being tested
- Multiple tests enable better parallelization

### Rule 5: Fail Fast
If all tests don't pass:
- Stop immediately
- Fix the broken tests
- Don't continue until all tests GREEN

## TDD Workflow Diagram

See [WORKFLOW.md](WORKFLOW.md) for the full step-by-step diagram.

## Test Organization

### Unit Tests

- Test individual functions/classes in isolation
- Fast, focused, and run frequently
- Located within the feature directory
- Should cover the vast majority of your testing needs

**For acceptance tests and scenarios, use the `acceptance-test` skill.**

### Test Grouping
Organize tests by feature:
- Group related tests together
- Use clear section/class names

### Test Naming
Follow project conventions for test names:
- Descriptive names that explain what's being tested
- The name IS the requirement; add a `///` line only if the name is not enough
- Use consistent naming pattern

### Test Documentation
Each test should have:
- Clear name describing behavior

## Integration with SDD Workflow

TDD is **STEP 2** of the spec-driven development workflow:

1. Write Spec (use `spec` skill)
2. **Write Tests** ← (use this `tdd` skill)
3. Implement Code (use the `write-code` skill)

When writing tests:
1. Start from the ignored stubs written in the spec step
2. Fill in one stub at a time
3. Write tests for every stub
4. Decide whether to write one test at a time or multiple tests based on complexity and certainty (see "How Many Tests to Write at Once?" above)

## Common Mistakes to Avoid

### ❌ Not Running Tests Enough
- Skipping the GREEN phase (not verifying test passes)
- Skipping the VERIFY phase (not running all tests)

### ❌ Writing Bad Tests
- Tests with multiple assertions (unless intrinsically coupled)
- Tests that don't clearly document what they're testing
- Using mocks — always use real implementations instead of mocks

## Checklist Before Moving Forward

Use this checklist for your TDD workflow **in this exact order**:

1. [ ] Tests written with clear names and documentation
2. [ ] Each test started from an ignored requirement stub
3. [ ] Minimal implementation written (ONLY after the tests)
4. [ ] Tests run and PASSED (GREEN) ✓
5. [ ] ALL tests run and PASSED (VERIFY) ✓
6. [ ] `#[ignore]` removed from the tests now passing
7. [ ] Code refactored if needed (optional)
8. [ ] ALL tests still pass after refactoring
9. [ ] No broken tests
10. [ ] Ready to continue


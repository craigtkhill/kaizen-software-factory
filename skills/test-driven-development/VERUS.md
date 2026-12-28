# Proofs for Rust with Verus

[Verus](https://verus-lang.github.io/verus/guide/) proves that a function meets its contract for every input. A test checks only the inputs it lists.

## Proof or Test?

Decide for each requirement. Start with a proof. Write a test when one of these is true:

- **Cannot prove**: the behavior needs something Verus does not support, such as async, I/O, `Drop`, standard library locks, or a crate without Verus specifications. Check the [supported features](https://verus-lang.github.io/verus/guide/features.html).
- **Too cumbersome**: the proof needs much more code than the function it proves, or it still fails after a few focused attempts.
- **Makes no sense**: the contract would only repeat the code (wiring, configuration, formatting), or the behavior is end to end.

When only part of the behavior blocks the proof, move the pure logic into its own function. Prove that function, and test the rest.

When you choose a test, add one line above it with the reason: `// test, not proof: <reason>`.

Each requirement has a proof or a test, not both.

## Structure

- Put the proofs in a `mod proofs` module after the implementation, in the same file. `mod tests` goes last
- The contract (`requires`, `ensures`) goes on the function and covers every input
- Each requirement is one `proof_should_{expected_behavior}` function. It calls the real function and asserts the result
- A confirmed example is a proof with the exact values of the example. It fails when the contract is too weak
- Replace the `#[ignore = "to-implement"]` stub with the proof

```rust
use vstd::prelude::*;

verus! {
    pub fn discounted_price(price: u64, discount: u64) -> (result: u64)
        ensures
            result == if discount > price { 0 } else { price - discount },
    {
        price.saturating_sub(discount)
    }
}

#[allow(dead_code, unused_variables)]
mod proofs {
    use super::*;

    verus! {
        fn proof_should_reduce_price_by_the_discount() {
            let result = discounted_price(200, 50);
            assert(result == 150);
        }

        fn proof_should_never_go_below_zero(price: u64, discount: u64)
            requires discount > price,
        {
            let result = discounted_price(price, discount);
            assert(result == 0);
        }
    }
}
```

## Running Proofs

```bash
cargo verus focus -- --no-cheating    # GREEN: this crate only
cargo verus verify                    # VERIFY: this crate and its dependencies
```

`cargo test` and `cargo nextest` do not check proofs. Run the proofs and the tests.

## Rules

- Always pass `--no-cheating` to `focus`. Without it, `assume` and `admit` make a false proof pass
- Keep `requires` as weak as possible. Verus does not check it for callers outside Verus, so validate untrusted input at run time
- When a proof fails, fix the code or the proof. Do not weaken the contract to make it pass

## Setup

1. Install the [Verus release](https://github.com/verus-lang/verus/blob/main/INSTALL.md) and put its folder on `PATH`. It includes `cargo-verus`
2. Add `vstd` (see the `install-dependencies` skill)
3. Add this to `Cargo.toml`:

```toml
[package.metadata.verus]
verify = true

[lints.rust]
unexpected_cfgs = { level = "warn", check-cfg = ['cfg(verus_only)'] }
```

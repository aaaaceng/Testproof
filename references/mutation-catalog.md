# Mutation catalog — spot-check mutants by language

Hand-picked mutants for an agent spot-check. Apply one at a time, run the
scoped tests, revert immediately. A mutant that does not compile or
crashes the harness is discarded, not counted.

## Universal mutant families

| Family | Change | Hollow test it exposes |
|---|---|---|
| Constant return | Return input, `0`, `""`, `[]`, `None`/`null` | Existence / type-only assertions |
| Comparison flip | `<`↔`<=`, `>`↔`>=`, `==`↔`!=` | Missing boundary case |
| Off-by-one | `+1`/`-1`, loop bound ±1, `/100`→`/10` | No exact-value assertion |
| Guard deletion | Remove a validation / early return | Missing error-path test |
| Condition negation | `if x` → `if not x` | Branch never exercised |
| Operator swap | `+`↔`-`, `*`↔`/`, `and`↔`or` | Assertions too loose to notice |
| Rounding drop | Remove `round`/format/truncate | Tolerance hiding wrong output |
| Statement deletion | Remove a side-effect line (save, append, emit) | Test never checks the effect |
| Argument swap | Swap two same-type arguments | Test uses symmetric inputs only |
| Sort/filter drop | Remove `.sort()`, filter predicate → true | Order/membership never asserted |

## Python (pytest / unittest)

```python
return round(price * (1 - percent / 100), 2)
# mutants: return price · percent / 10 · round(..., 0) · delete the raises
```

- `assert result is not None` / `assert isinstance(result, float)` —
  classic hollow pair; both survive every mutant above.
- Full-suite tool when a score is needed: **mutmut**.

## JavaScript / TypeScript (vitest / jest)

```ts
if (age >= 18) return "adult";
// mutants: age > 18 · return "minor" swapped · delete the else branch
```

- `expect(result).toBeDefined()` / `toBeTruthy()` / snapshot-only with
  no value assertion survive constant-return mutants.
- Full-suite tool: **Stryker**.

## Java / Kotlin (JUnit)

```java
if (balance < amount) throw new InsufficientFunds();
// mutants: balance <= amount · delete the throw · amount + 1
```

- `assertNotNull(...)` and mock-verify-only tests survive guard deletion.
- Full-suite tool: **PIT (pitest)**.

## Rust (cargo test)

```rust
if qty == 0 { return Err(Empty) }
// mutants: qty == 1 · return Ok(default) · saturating vs wrapping swap
```

- `assert!(result.is_ok())` with no value check survives constant return.
- Full-suite tool: **cargo-mutants**.

## Go

```go
if err != nil { return err }
// mutants: delete the check · return nil error · swap return values
```

- Tests that ignore the returned error survive guard deletion.
- Full-suite tool: **go-mutesting** (less maintained; spot-checks carry
  more weight here).

## Choosing mutants well

1. Prefer mutants a real bug would look like: wrong boundary, missing
   validation, wrong formula. Random character flips prove little.
2. 3–8 mutants per function. More than that, use the real tool.
3. If a mutant survives and you believe it is *equivalent* (no
   observable difference), write that down with the reason. Do not
   contort a test to kill an equivalent mutant.
4. Symmetric inputs hide argument swaps: if the test calls `f(2, 2)`,
   the fix is `f(2, 3)` with an exact expected value.

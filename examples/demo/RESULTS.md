# Demo results — measured, not estimated

Run it yourself: `python3 spotcheck.py` (Python 3, no dependencies).
Output captured 2026-12-25:

```text
baseline: hollow and fixed tests both green on real code

mutant: return price unchanged
  hollow test: SURVIVED (still green)
  fixed test:  killed
mutant: percent / 10 instead of / 100
  hollow test: SURVIVED (still green)
  fixed test:  killed
mutant: delete percent > 100 validation
  hollow test: SURVIVED (still green)
  fixed test:  killed
mutant: delete negative-price validation
  hollow test: SURVIVED (still green)
  fixed test:  killed
mutant: round to 0 decimals instead of 2
  hollow test: SURVIVED (still green)
  fixed test:  killed

mutants killed: 0/5 (hollow) -> 5/5 (fixed)
```

What this shows:

- `test_pricing_hollow.py` is the classic AI-written test:
  `assertIsNotNone`, `assertIsInstance`, truthiness. It is green on the
  real code — and green on every broken version, including one that
  ignores the discount entirely. It verifies nothing.
- `test_pricing_fixed.py` asserts exact hand-computed values,
  boundaries (0% and 100%), and both validation errors. Every mutant
  dies.
- `pricing.py` itself is never modified: mutants are applied to a
  scratch copy in a temp directory.

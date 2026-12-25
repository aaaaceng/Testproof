# Report format — before vs after

Every Testproof run ends with this report. Numbers first, adjectives last.

```markdown
## Testproof report — <test file(s)>

Baseline: <n> tests green on unmodified code.
Production diff at end: empty (verified with git diff).

### Mutants killed: <before>/<total> → <after>/<total>

| # | Mutant | Before | After | Assertion that kills it now |
|---|---|---|---|---|
| 1 | return input unchanged | survived | killed | assertEqual(apply_discount(200, 10), 180.0) |
| 2 | percent / 10 instead of / 100 | survived | killed | same exact-value assertion |
| 3 | delete percent > 100 validation | survived | killed | assertRaises(ValueError) at 101 |
| 4 | round to 0 decimals | survived | killed | assertEqual(apply_discount(99.99, 15), 84.99) |

### Findings
- <real bug revealed by a strengthened test, if any — file:line>
- <suspected equivalent mutant + why, if any>

### Not checked
- <functions/files outside scope, mutants discarded and why>

Spot-check only — this is not a mutation score. For a score, run
<mutmut|Stryker|PIT|cargo-mutants> in CI.
```

Rules for the report:

- "Before" is measured, never estimated: run the mutants against the
  original tests first, then fix, then re-run the identical set.
- Every survivor in "before" gets a named assertion in "after", or an
  explicit equivalent-mutant justification.
- If a strengthened test fails on unmodified code, that is a probable
  production bug. Report it as a finding; do not silently fix
  production code inside a test-strengthening run unless asked.
- State the scope honestly: which files, how many mutants, what was
  discarded. A small true report beats a large vague one.

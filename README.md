<p align="center"><img src="docs/logo.svg" width="180" alt="Testproof octopus mascot"></p>

# Testproof

**Finds hollow AI-written tests, proves it with mutation spot-checks, and
fixes the assertions.**

A green test is not evidence. AI agents routinely write tests that pass
while verifying almost nothing — `assertIsNotNone`, `toBeDefined()`,
type-only checks, truthiness. Coverage looks full. Confidence is fake.

Testproof breaks the production code on purpose, one small change at a
time (a mutant), and checks whether the test notices. A test that stays
green while the code is wrong is hollow — that is proof, not opinion.
Then the agent strengthens the assertions and re-runs the identical
mutants to prove the fix.

## The demo, measured

[`examples/demo/`](examples/demo/) contains a discount function, the
classic hollow test an agent writes for it, a strengthened test, and a
zero-dependency spot-check script. Real output, 2026-12-25:

```text
mutants killed: 0/5 (hollow) -> 5/5 (fixed)
```

The hollow test stayed green even when the mutant ignored the discount
entirely. Run it: `cd examples/demo && python3 spotcheck.py`.

## How the skill works

1. **Scope** — only the tests the agent just wrote or changed, from the
   diff. Baseline must be green on unmodified code.
2. **Spot-check** — 3–8 hand-picked mutants per function (constant
   return, comparison flip, off-by-one, guard deletion, …), applied one
   at a time in a scratch copy/worktree, reverted immediately.
3. **Fix** — exact hand-computed values, boundary cases, error paths.
   Never paste the code's own output as the expected value.
4. **Prove** — same mutants before vs after, production diff verified
   empty, report with numbers first.

Full workflow: [`SKILL.md`](SKILL.md) ·
Mutant catalog per language: [`references/mutation-catalog.md`](references/mutation-catalog.md) ·
Report format: [`references/report-format.md`](references/report-format.md) ·
Evidence base: [`references/sources.md`](references/sources.md)

## Why

- A December 2026 preprint auditing agent-assisted tests in 8 industrial
  repositories found up to ~30% of assertions only checked that a value
  exists — including full-coverage files that killed zero mutants.
  (Preprint, limited sample.)
- Stack Overflow surveys: the top AI frustration is "almost right, but
  not quite" (66%, 2025); developers trust AI output mainly when it is
  easy to verify (48%, 2026).
- JetBrains 2026 (28,945 respondents): 58% of regular AI users spend
  more time reviewing AI output.

Sources with evidence levels: [`references/sources.md`](references/sources.md).

## Install

```bash
npx skills add <owner>/testproof
```

Or copy `SKILL.md` + `references/` into your agent's skills directory.
Works with any agent that reads `SKILL.md` (Claude Code, Codex, Cursor,
Copilot, Gemini CLI, …).

## Honest limits

- A spot-check is **not a mutation score**. For a score, run a real
  mutation tool in CI: mutmut (Python), Stryker (JS/TS), PIT (Java),
  cargo-mutants (Rust). Testproof is the in-session workflow, not a
  replacement engine.
- Killing mutants does not prove the specification is right.
- Some mutants are equivalent; the report says so instead of forcing a
  test to kill them.
- Production code is never left mutated: scratch copy or worktree,
  one mutant at a time, final `git diff` verified empty.

## License

MIT

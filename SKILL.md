---
name: testproof
description: Finds hollow AI-written tests — green tests that verify almost nothing — proves it with safe mutation spot-checks, strengthens the assertions, and reports mutants killed before vs after. Use after an agent writes or changes tests, when reviewing AI-generated test suites, when coverage is high but confidence is low, or when the user asks whether the tests actually test anything.
---

# Testproof

A green test is not evidence. AI agents routinely write tests that pass
while verifying almost nothing: assertions that a value merely exists, is
not null, has the right type, or does not throw. Coverage looks full.
Confidence is fake.

Testproof does not review tests by opinion. It **breaks the production
code on purpose, one small change at a time (a mutant), and checks
whether the test notices.** A test that stays green while the code is
wrong is hollow — that is proof, not a vibe. Then it fixes the
assertions and proves the fix with the same mutants.

## Why this exists (evidence, not habit)

- A December 2026 preprint auditing agent-assisted tests in 8 industrial
  repositories found up to ~30% of assertions only checked that a value
  exists, including files with full coverage that killed zero mutants.
  Preprint, limited sample — treat as a signal, not a law.
  <https://arxiv.org/abs/2612.22284>
- Stack Overflow's developer surveys report the top AI frustration is
  "almost right, but not quite" (66%, 2025), and that developers trust AI
  output mainly when it is easy to verify (48%, 2026; ~7% for important
  decisions). <https://survey.stackoverflow.co/2025/ai> ·
  <https://survey.stackoverflow.co/2026/ai>
- JetBrains (28,945 respondents, 2026): 58% of regular AI users spend
  more time reviewing AI output, 42% correcting or rewriting it.
  <https://devecosystem.jetbrains.com/artificial-intelligence>
- Mutation testing itself is established practice (mutmut, Stryker, PIT,
  cargo-mutants). Testproof is the agent workflow around it: pick the
  tests the agent just touched, spot-check safely, fix, and report
  before/after. It does not replace a full mutation run in CI.

Full source list with evidence levels: `references/sources.md`.

## The workflow

### 1. Scope: only the tests the agent touched

- From the diff, list test files added or changed in this session/PR.
  Do not audit the whole suite unless asked.
- Confirm the tests pass on the unmodified code first. A red baseline
  invalidates everything after it.
- Note hollow smells to prioritize: `assertIsNotNone`, `toBeDefined`,
  `expect(x).toBeTruthy()`, type-only checks, snapshot-only tests with no
  value assertions, tests with no assertion at all, mocking the very
  thing under test.

### 2. Spot-check with mutants (safely)

Safety rules, non-negotiable:

- Never mutate in a dirty working tree without the user's agreement.
  Prefer a scratch copy, a temp worktree, or `git stash`-clean state.
  Record `git status` / checksums before starting.
- One mutant at a time. Apply, run only the scoped tests, revert
  immediately. Production code must end byte-identical to the start —
  prove it with `git diff` (empty) at the end.
- Mutants must compile/run. A mutant that crashes the harness proves
  nothing; discard it and say so.

Pick 3–8 mutants per function under test from
`references/mutation-catalog.md`. The highest-value mutants:

| Mutant | What it exposes |
|---|---|
| Return input / constant instead of computed value | Existence-only assertions |
| Flip a comparison (`<` → `<=`, `>` → `>=`) | Missing boundary tests |
| Off-by-one (`+1`/`-1`, `/100` → `/10`) | No exact-value assertions |
| Delete a validation / guard clause | Missing error-path tests |
| Negate a condition | Tests that never exercise the other branch |
| Drop a rounding / formatting step | Loose tolerance hiding wrong output |

Record each mutant: **killed** (a test failed — good) or **survived**
(all tests green — the test is hollow at exactly this spot).

### 3. Fix the assertions, not the code

For every survived mutant, strengthen the test so that mutant dies:

- Assert exact expected values, computed independently of the
  implementation (by hand or from the spec — never by calling the code
  and pasting its output; that bakes in bugs).
- Add boundary cases the flipped comparison exposed (0, max, just
  inside, just outside).
- Add error-path tests for deleted validations (exact exception type,
  and message where it is part of the contract).
- Keep the test readable: one behavior per test, names that state the
  behavior. Do not weaken production code to make a test pass; if a
  strengthened test reveals a real bug, report the bug — that is a
  finding, not a failure of this skill.

### 4. Prove it: same mutants, before vs after

- Re-run the identical mutant set against the strengthened tests.
- Run the full scoped test file green on unmodified production code.
- Verify production diff is empty.
- Report in the format in `references/report-format.md`: mutants
  killed before → after, each survivor and the assertion that now
  kills it, and anything you could not check.

## Honest limits

- A spot-check is **not a mutation score**. 5 hand-picked mutants
  prove those 5 holes are closed; they say nothing about the rest.
  For a score, run a real mutation tool (mutmut / Stryker / PIT /
  cargo-mutants) in CI.
- Killing mutants does not prove the specification is right. Tests can
  faithfully verify the wrong behavior.
- Some mutants are equivalent (no observable behavior change); a
  survivor can be equivalent rather than a hole. Say which you suspect
  and why instead of forcing a test to kill it.
- Do not mutate code with side effects you cannot isolate (payments,
  emails, migrations) outside a sandbox. Test the pure logic around it.

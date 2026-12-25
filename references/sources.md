# Sources — why hollow AI tests are a real problem

Checked 2026-12-25. Evidence levels are labeled; a preprint is not a
survey, and a survey is not telemetry.

## [research — preprint, limited sample]

- *Do AI-Generated Tests Verify Anything?* (arXiv, December 2026) —
  audit of agent-assisted tests across 8 industrial repositories: up to
  ~30% of assertions only checked that a value exists; some files had
  full line coverage while killing zero mutants.
  <https://arxiv.org/abs/2612.22284>
  Use as: signal that hollow assertions are common enough to check for.
  Not as: a universal rate for all AI-written tests.

## [survey — self-reported]

- Stack Overflow Developer Survey 2025 — top AI frustration "almost
  right, but not quite" (66%); debugging AI code takes longer (45%).
  <https://survey.stackoverflow.co/2025/ai>
- Stack Overflow Developer Survey 2026 — 48% trust AI output only when
  easy to verify; ~7% trust it for important decisions; 53% verify by
  checking tests/security. <https://survey.stackoverflow.co/2026/ai>
- JetBrains State of Developer Ecosystem 2026 (28,945 respondents) —
  58% of regular AI users spend more time reviewing AI output; 42%
  correct or rewrite it.
  <https://devecosystem.jetbrains.com/artificial-intelligence>

## [practice — established tools]

Mutation testing is decades-old practice with maintained tools per
ecosystem: mutmut (Python), Stryker (JS/TS/.NET), PIT (Java),
cargo-mutants (Rust). Testproof deliberately does **not** reimplement
them. The gap it fills is the agent workflow: scoping to the tests the
agent just wrote, choosing a few high-value mutants, fixing assertions,
and reporting before/after — inside the same session that produced the
hollow tests, instead of a CI score nobody reads.

## What the evidence does not show

- No source proves a specific team's tests are hollow. That is what the
  spot-check itself measures, per repository, per run.
- Killing hand-picked mutants is not a mutation score and not a
  correctness proof. See "Honest limits" in SKILL.md.

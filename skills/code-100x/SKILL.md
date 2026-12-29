---
name: code-100x
description: "Target a 100× speedup, cut code by half, turn past bug fixes into property tests, or prove or refute implicit invariants. Skip routine edits and ordinary debugging."
---

# Code 100x

Use the current project or the user's named target. Resolve it from context. If the working directory contains unrelated projects and the target is ambiguous, ask which one before scanning or changing them.

For authorized Codex workers, use `gpt-6.3-astra` at `xhigh` for routine benchmarks and implementation and `max` for difficult debugging, proof attempts and final correctness reviews. Keep Claude assignments intact. Respect the active profile and report unavailable routes without silently switching.

## Choose the scope

A direct `code-100x` or `code-100x all` requests all four goals. Accept any combination of modes or their natural-language equivalents. When the user asks for one outcome, focus on it.

| Mode | Goal | Read |
| --- | --- | --- |
| `speed` | Make the requested operation 100× faster | [Performance and size](references/optimization.md) |
| `shrink` | Remove half the production code while preserving behavior | [Performance and size](references/optimization.md) |
| `bugs` | Turn every discoverable historical fix into a property test | [Regression tests and invariants](references/verification.md) |
| `prove` | Find implicit invariants and prove them or produce counterexamples | [Regression tests and invariants](references/verification.md) |

`code-100x audit` reviews all four goals. Combine `audit` with modes to narrow the review. For audits, feasibility checks and advice, leave the project untouched. Use isolated scratch space for permitted experiments and report findings and proposed changes. For implementation requests, carry out the selected work locally and verify it.

## Work against a fixed baseline

- Record the starting revision and relevant local edits, supported configurations, behavior contracts, tests and selected metrics. Preserve uncommitted work, including untracked files. Keep comparisons possible even without Git history.
- In a combined run, establish correctness checks and measure the original first. Use the historical properties and invariants to constrain simplifications and speedups. Recheck the final combined version against the same original.
- Work in small, reversible changes. Preserve public behavior, compatible data, error handling, accessibility, privacy and platform support. Keep tests and safeguards intact. Avoid unrelated rewrites. Isolate any newly discovered behavior change and stay within the user's authorization to fix it.
- Treat 100× and 50% as targets. Pursue high-impact alternatives while evidence supports them. Drop changes that break contracts or trade away required behavior. When further gains need a scope change, explain the constraint and keep verified improvements.

## Report

Lead with the outcome per requested goal. Include measured baselines and final values, supporting commands, changed files, checks run, and what remains uncertain. Give coverage as counts with a defined denominator. For incomplete history, large scopes or inconclusive proofs, identify the unexamined range or open claims. Keep estimates, measured results, test evidence and proofs distinct.

## Credit

The wider workflow collection draws inspiration from [Lauren Tan (@poteto)](https://github.com/poteto) and her work on [pstack](https://github.com/cursor/plugins/tree/main/pstack).

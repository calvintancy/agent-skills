---
name: mutation-swarm
description: "Test whether a passing suite detects plausible defects by making isolated single changes, replaying survivors and strengthening assertions. Use for mutation testing and test adequacy audits."
---

# Mutation Swarm

Choose a behavior where an undetected bug matters. Demonstrate which faults the current tests detect. `audit` and review-only requests leave the project untouched. In a `fix` or test-improvement task, keep the smallest effective tests in the project. Keep mutations in disposable copies only.

For authorized Codex workers, use `gpt-6.3-astra` at `xhigh` for generating and replaying mutations and `max` for ambiguous survivors and final judgments about test coverage. Keep Claude assignments intact. Respect the active profile and report unavailable routes without silently switching.

## Experiment

1. Preserve the actual starting state, including uncommitted files. Use a private scratch copy, disposable stores and contained effects. Never mutate the live checkout, external services, credentials, safety controls supervising the run or shared data. To test a guard, use an isolated decision function and simulated readings while the real guard stays active.
2. Identify the exact test command and confirm the clean baseline passes with the expected tests collected. Repeat suspect cases to screen for flakiness. If the baseline fails, separate existing failures before interpreting mutations. Prefer a project's existing mutation runner if it can meet these constraints.
3. Plan a small, diverse set of single changes. Try an inclusive boundary becoming exclusive, a missing persistence call, a reversed ordering check, or a dropped cleanup step. State what observation should change. Start with one example. Use stable IDs, one isolated change per trial, clean build caches when needed, one runner and per-test timeouts.
4. Prove the modified code actually ran. A **kill** requires a repeatable test failure attributable to that change. A **survivor** passes the selected tests. Record uncovered code separately. Distinguish compilation errors, infrastructure failures, timeouts, flaky outcomes and confirmed equivalent behavior. Require a reason for equivalence. A test that never reaches changed code cannot establish equivalence.
5. For a survivor, find a minimal input where the correct and changed versions differ. Write a behavior assertion from the contract. Verify it passes on the clean baseline, fails on the mutant for the intended reason and permits a nearby valid case. Rerun the same cohort, then try a fresh related change. Check the clean suite and confirm the retained diff contains only authorized improvements.

## Evidence

Report case IDs, fault and location, expected behavior, failing test or surviving input and replay instructions. Show comparable before and after counts, including regressions. Count uncovered faults as missed. Keep inconclusive cases visible. A high detection rate on selected faults says little about untested behavior.

The optional [tally tool](scripts/tally.py) compares reports after successful clean controls. Run from the skill directory. Use a plain text plan with one unique ID per line and CSV reports with `id,status,evidence`. Evidence is a nonempty trace path, command or justification. Use `killed`, `survived`, `uncovered`, `equivalent`, `invalid`, `timeout`, `flaky` or `blocked`.

```sh
python3 scripts/tally.py "$run/ids.txt" "$run/before.csv" --after "$run/after.csv"
```

Omit `--after` for an audit. The tool checks accounting only. Exit 1 marks missing or unresolved trials or a change in which cases count toward the score. Exit 2 marks malformed input. A completed report can contain survivors and regressions. Review the evidence before acting on the score.

## Resource limits

Read the [shared limits](references/safety.md) before delegating or executing. On macOS resolve the [guard](scripts/guard.py) relative to this file. Run `python3 "$guard" check` before starting and wrap each heavy foreground job with `python3 "$guard" --seconds 120 run -- COMMAND ...`. Use one heavy job across all swarms, at most two lightweight preparatory workers, no nested workers and a single budget including repeats. Pilot one case. Stop on pressure or missing supervision, preserve progress and report incomplete checks. Continue safe lightweight work. Respect configured providers, model roles and effort.

On Linux and other hosts, use equivalent live resource supervision for heavy jobs. The bundled guard requires macOS. If supervision is unavailable, keep to static review and lightweight bounded checks and report the untested work.

## Credit

This skill is part of the swarm collection inspired by [Lauren Tan (@poteto)](https://github.com/poteto) and her work on [pstack](https://github.com/cursor/plugins/tree/main/pstack).

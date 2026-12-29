---
name: skill-lab
description: "Measure whether an agent skill or instruction improves outcomes using matched tasks, isolated runs and blinded scoring. Use for skill evaluations and comparisons. Skip ordinary skill authoring and profile checks."
---

# Skill Lab

Test the value of a specific instruction or skill. Preserve the active installation. Treat the result as evidence for a decision, never permission to delete, disable or edit the user's configuration.

For authorized Codex workers, use `gpt-6.3-astra` at `xhigh` for routine trial preparation and `max` for consequential grading and final judgments. Fix the effort for each role across all comparison arms. Keep Claude assignments intact. Respect the active profile and report unavailable routes without silently switching.

## Define the experiment

- `plan` produces a task set, rubric and budget. `run` executes authorized comparisons. `score` evaluates existing evidence. A direct evaluation request includes feasible runs. A review-only request leaves the subject untouched.
- Pick real tasks with objective outcomes, including an awkward boundary and a nearby request where the skill should stay out of the way. Keep fresh tasks for confirmation. Decide in advance what improvement justifies the overhead, what counts as a critical failure and what would make the result inconclusive.
- Compare the current skill, a lean version retaining its domain knowledge, and a control omitting only the optional guidance under test. Hold other instructions, safety constraints, user preferences, tool access, starting files, model and effort fixed. Distinguish testing natural discovery from testing a deliberately loaded body. Never remove safety rules to create a control.

## Run and grade

1. Use disposable workspaces and fresh contexts with the same task text. Randomize order within each task and repeat. Start with one matched set and expand to several repeats as resources allow. Reserve time for the confirmation cases.
2. Check which instructions actually reached each run. A globally injected skill description, prior conversation, reused state or visible condition label can spoil isolation. Record contamination. If isolation or a requested role is unavailable, report that limitation and complete the design or available checks. Never describe a self-comparison as a blind trial.
3. Save outputs, observed failures, elapsed time and available token usage privately. Give a separate permitted reviewer anonymized artifacts and a fixed rubric. Keep the assignment key and hypotheses away from that reviewer. Prefer executable outcome checks. Score completed failures under the rubric. Mark infrastructure failures blocked. Freeze grades before revealing labels.
4. Report paired changes for each task, hard failures, blocked cases and costs. Flag tradeoffs that reverse across tasks. Small samples support a pilot conclusion only. Recommend keeping, narrowing, simplifying or retesting. Recheck on held-out cases before drawing broad conclusions.

## Optional scorecard

From the skill directory, use an empty private scratch directory. This helper randomizes assignments and pairs the grades. It never launches a model or anonymizes artifact contents.

```sh
python3 scripts/score.py plan "$run/key.csv" --task typical --task edge --task unrelated --repeats 2
python3 scripts/score.py score "$run/key.csv" "$run/grades.csv"
```

The private plan has one row per run with a random ID. Keep hard failures separate from the score and check the failure IDs even when every trial completed. Grade CSV columns are `id,status,score,seconds,tokens`. Use `pass` or `fail` and a 0–10 score, or `blocked` and an empty score. Leave unavailable costs blank. Keep the same plan for all conditions. Inspect missing and blocked rows before interpreting paired medians. A missing grade is never a zero. Exit 1 means incomplete. Exit 2 means invalid input.

## Resource limits

Read the [shared limits](references/safety.md) before delegating or executing. On macOS resolve the [guard](scripts/guard.py) relative to this file. Run `python3 "$guard" check` before starting and wrap each heavy foreground job with `python3 "$guard" --seconds 120 run -- COMMAND ...`. Use one heavy job across all swarms, at most two lightweight preparatory workers, no nested workers and a single budget including repeats. Pilot one case. Stop on pressure or missing supervision, preserve progress and report incomplete checks. Continue safe lightweight work. Respect configured providers, model roles and effort.

On Linux and other hosts, use equivalent live resource supervision for heavy jobs. The bundled guard requires macOS. If supervision is unavailable, keep to static review and lightweight bounded checks and report the untested work.

## Credit

The wider workflow collection draws inspiration from [Lauren Tan (@poteto)](https://github.com/poteto) and her work on [pstack](https://github.com/cursor/plugins/tree/main/pstack).

---
name: research-swarm
description: "Independently reproduce an empirical estimate, trace discrepancies and test sensitivity to defensible research choices. Use for empirical replication and robustness across specifications. Skip general literature searches and ordinary code review."
---

# Research Swarm

Anchor the work to one precise empirical claim, table cell, figure or contrast. Use the user's study and acceptance criteria. A broad request combines applicable tracks. Name `reproduce`, `challenge`, `sensitivity` or `reconcile` to focus. For `audit` or review-only tasks, leave the project and source data untouched. Keep experimental code and outputs in isolated local scratch space.

Use relevant authorized real data and private outputs locally. Honor explicit restrictions on data, methods and visibility. Never send private material to external tools or delegates without authorization. Give permitted reviewers the same limits. If data are unavailable, distinguish design review, fixture checks and saved-output checks from a rerun or an independent implementation.

For authorized Codex workers, use `gpt-6.3-astra` at `xhigh` for mechanical checks and `max` for identification, conflicting evidence and final research judgments. Keep Claude assignments intact. Respect the active profile and report unavailable routes without silently switching.

## Set the target

Record the source version, sample, unit, window, treatment, comparison, outcome, estimand, estimator, inference unit and exact claim. Define sign, scale, economically meaningful differences and tolerances before looking at alternative results. Keep published rounding separate from numerical tolerance. Preserve release dates, file hashes, software versions, input lineage and seeds. Check for shipped outputs, overwritten inputs and cached steps.

## Tracks

- **Reproduce.** Run original code in a clean copy when available. Record which outputs were newly generated. Separately implement the written design from the authorized inputs without copying the original estimator or tuning to a target. Where possible, withhold the published coefficient and original implementation until that estimate is frozen. Disclose shared preprocessing, unavoidable exposure and other limits on independence.
- **Challenge.** Identify the assumption most likely to change the substantive interpretation. Trace it to data construction and estimation. Choose a diagnostic that distinguishes competing explanations, such as support by cohort or sensitivity to missing outcomes. A weak diagnostic cannot confirm an assumption. Separate an implementation error from a design limitation.
- **Sensitivity.** Specify a small set of defensible alternatives before seeing their results. Change one decision at a time, then examine justified interactions. Log every attempt, including failed fits. Track sample membership, effective clusters, weights, coefficient, uncertainty and substantive decision. Where meaningful, rerun on common support to separate sample changes from estimator changes. Group results by estimand. Flag exploratory searches and multiplicity. Never choose a specification because it produces significance.
- **Reconcile.** Find the first divergence along the chain from data vintage and row keys to transformations, sample, design matrix, point estimate, covariance and reporting. Check units, inclusion boundaries, weights, fixed effects, clustering and small-sample adjustments. Isolate the smallest step explaining the gap, rerun it and quantify the residual. Agreement in a rounded table alone cannot certify the pipeline.

## Deliverable

Lead with what reproduced and which choices alter the conclusion. Give the baseline, independent estimate, uncertainty, discrepancy and scope for each important claim. Separate completed evidence from open identification questions. Include a reproducible local command and safe paths, omitting sensitive rows and secrets.

For machine-readable point comparisons, run [reconcile.py](scripts/reconcile.py) from the skill directory with CSVs in the same units. The reference columns are `claim,metric,value,atol,rtol` and the candidate columns are `claim,metric,value`. Use unique keys and nonnegative absolute and relative tolerances fixed in advance. Use zero tolerances for counts. Exit 0 means the key sets agree and every listed pair matches within the larger of the absolute tolerance and the relative tolerance times the absolute reference value. Exit 1 means a mismatch, a missing key or an unexpected key. Exit 2 means invalid input. The tool checks values only. Verify sample identity, provenance and independence separately.

```sh
python3 scripts/reconcile.py "$run/target.csv" "$run/independent.csv"
```

## Resource limits

Read the [shared limits](references/safety.md) before delegating or executing. On macOS resolve the [guard](scripts/guard.py) relative to this file. Run `python3 "$guard" check` before starting and wrap each heavy foreground job with `python3 "$guard" --seconds 120 run -- COMMAND ...`. Use one heavy job across all swarms, at most two lightweight preparatory workers, no nested workers and a single budget including repeats. Pilot one case. Stop on pressure or missing supervision, preserve progress and report incomplete checks. Continue safe lightweight work. Respect configured providers, model roles and effort.

On Linux and other hosts, use equivalent live resource supervision for heavy jobs. The bundled guard requires macOS. If supervision is unavailable, keep to static review and lightweight bounded checks and report the untested work.

## Credit

This skill is part of the swarm collection inspired by [Lauren Tan (@poteto)](https://github.com/poteto) and her work on [pstack](https://github.com/cursor/plugins/tree/main/pstack).

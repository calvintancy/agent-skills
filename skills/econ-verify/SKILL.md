---
name: econ-verify
description: "Check empirical Python pipelines for silent failures in panel construction, estimation, resampling and output comparisons. Includes a static checker, runtime checks, simulated examples and regression tests."
---

# Verify an empirical pipeline

Specify the expected keys, sample, estimand, inference method and numerical tolerances. Work with authorized inputs. For tests that need a known answer, build a small synthetic fixture with an intentional failure and a corresponding valid case.

## Inspect code and inputs

Run the commands below from this skill directory. Supply analysis paths explicitly.

```sh
python scripts/econ_lint.py --list
python scripts/econ_lint.py --strict path/to/analysis
```

The checker flags shadowed imports, discarded exceptions, implicit covariance choices, fragile string keys, order-dependent selection, column names that mask methods and reductions that skip missing values. Review each warning in context. Validate library defaults and wrapper behavior separately.

## Check the actual run

Import `scripts/guards.py` in a test harness or an analysis wrapper.

- Call `require_inputs`, `check_unique` and `check_no_nulls` before joins. Verify finite numeric values separately. For a many-to-one left join use `join_checked(left, right, on="id", validate="m:1", min_match=1.0)` if every input row must match. Test duplicates and unmatched IDs explicitly.
- Shuffle with `permute_rows` and compare keyed results. Check period gaps, tied order keys and repeated units. For stacked designs, use `check_stacks` to check exposure timing, control eligibility and reference periods.
- Use `require_terms` to catch omitted coefficients and invalid standard errors. Inspect convergence in the fit log as well as `require_converged` since some estimators expose no flag. Treat `check_clusters` and `check_weak_iv` thresholds as screening choices that need a design-specific justification.
- For linear specifications, exercise `check_absorbed` with shifts spanned by fixed effects. Include placebo assignments in the output so changes in support are detectable.
- Count all resampling attempts. `run_placebos` counts failed draws as extreme in its conservative calculation. Report failures separately and investigate their cause. Verify the exchangeability assumptions and the definition of each multiple-testing family.

## Compare to known answers

Use `scripts/sim_oracles.py` for staggered treatment, instrumental variables, discontinuities or count outcomes. Pass a function returning an estimate and standard error to `recovery`. Compare repeated estimates to the matching target and inspect bias, dispersion and interval coverage. Include a variant where the estimator's assumptions fail.

```sh
python scripts/ab_compare.py OLD_DIR NEW_DIR
python -m pytest -q tests/
```

The comparator sorts rows and normally ignores run metadata and masks paths. For a strict field comparison pass `--ignore '(?!)' --mask ''`. Compare identifiers, row order when meaningful, missingness and expected file coverage separately. Confirm a nonempty set of relevant tables was read. Explain any ignored fields or numerical tolerances.

The tests use NumPy, pandas, pytest and PyFixest. Install Polars and PyArrow for cross-engine checks and Parquet support. Check the skipped-test count. Report code review, simulated checks, saved-output comparisons and fresh runs separately.

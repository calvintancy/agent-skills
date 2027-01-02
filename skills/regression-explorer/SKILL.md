---
name: regression-explorer
description: Build an offline interactive coefficient chart from regression results. Use for side-by-side comparisons of predictors, outcomes, standard errors, samples or time windows, especially requests for all X, Y and SE combinations, confidence intervals or robustness across specifications.
---

# Regression Explorer

Use [the renderer](scripts/render.py) to create a self-contained interactive HTML report and keep the source estimates alongside it. The renderer uses standard-library Python and a modern browser. It never estimates a regression.

## Prepare the results

Look for saved coefficients, the study design and prior visualization first. Preserve model definitions, units, original sample choices, inference conventions and preselected benchmarks. If new fits were requested, run and check them in the project. Distinguish new estimates from redisplayed ones. Avoid using significance to choose the default model.

Use a long CSV or CSV.gz with one row per combination. The [schema and example](assets/schema.md) cover required columns, grouped results, unavailable methods, multiple testing and scales. Convert wide tables in the project. Keep private records out of the HTML, which embeds the entire supplied results table in compressed form.

## Render

From the skill directory, run a command like

```sh
python3 scripts/render.py results.csv explorer.html --title 'Regression results' --primary 'Cluster by date' --x 'Temperature' --start methods
```

Use absolute paths for inputs and outputs when working outside the project. Use `--help` for all options. Choose `--start exposures` for a comparison across X using one SE method, or `--start methods` for every SE method on a selected X. Choose `--primary` and `--x` by exact input label. Subsets missing a chosen label fall back to their first available entry. For a large CSV ordered by collection, group and model, pass `--stream` to process a block at a time.

Use `--subtitle` for the estimand and sample. Use `--note` for common support, timing, missing values and the precise family behind adjusted probabilities. Only add `--suffix '%'` when coefficients are already on that scale. Set `--confidence` to the actual interval level. The renderer takes supplied endpoints, including asymmetric intervals. It does not assume normal critical values.

## Check and present

- Reconcile the count of unique combinations and sampled values with the input, including one sample change and one unavailable result if present. A new SE method for a fixed model should leave the coefficient and fitted rows unchanged.
- Preview the initial selection and at least one alternative. Check narrow screens, long labels, signs, scale changes, omitted cells and the pointwise versus adjusted interpretation. In T3 Code use the available HTML preview and inline render tools for presentation. If the display has a size limit, preserve the complete offline file and label any smaller view.
- Share the HTML and underlying results. Explain which conclusions change under credible alternatives. A count of significant SE choices measures sensitivity, not independent evidence. A change in significance alone is not a test of a difference in estimates.

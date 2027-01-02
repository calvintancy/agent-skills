# Regression table schema

Use a UTF-8 CSV, optionally gzip-compressed, with a header. Names are case sensitive. Each combination of collection, group, model, period, sample, x, outcome and method must be unique. First appearance determines order. Use distinct model labels for specifications that change the estimation equation. Each collection/group/model block may have its own predictors, methods, periods, outcomes and samples.

| Columns | Meaning |
|---|---|
| `x,outcome,method` | Required display labels for predictor, outcome and covariance estimator. |
| `estimate,se,lo,hi` | Required columns in the same units. Use numeric point estimate, SE and interval endpoints. Supply the original intervals or derive them using the study's actual inference rule before rendering. |
| `collection,group,model` | Optional selectors, e.g. source network, sector and fixed effects specification. |
| `period,sample` | Optional window and panel labels. Samples receive paired colors. |
| `method_group` | Optional heading for adjacent methods, e.g. two-way clustering. |
| `unit,note` | Optional unit and description. Keep consistent within each X in a block. |
| `p,p_adj,p_family` | Optional raw and two adjusted numeric probabilities in [0,1]. Supply actual p-values, not stars or inequalities. Set labels with `--adjustment` and `--family`. Leave unavailable values blank. |
| `sd` | Optional positive predictor scale, constant across methods for a fit. If every estimable row supplies it, the second scale multiplies the estimate, endpoints and SE by this number. Name the scale with `--scale-label`. State whether the SD is residualized, and treat it as fixed. |
| `n,zones,dates` | Optional positive integer counts. Omit irrelevant ones. Keep them fixed across methods. |
| `status` | Blank or `ok` for valid inference. Otherwise provide a short reason, e.g. `No independent clusters`. Leave SE, endpoints and p-values blank for that method. Retain the common estimate and counts if known. |

Do not assume that missing and zero are equivalent. Never invent zeros to fill a sparse grid. If an exposure is absorbed, omit it for that specification and explain why, or use an explicit status and blank numbers. Separate incompatible units and support sets. For very large tables and `--stream`, each collection/group/model block must be contiguous. Extra columns are ignored.

## Minimal illustrative input

```csv
x,outcome,method,estimate,se,lo,hi,p,sample,n,unit
Duration,Score,Classical,0.5,0.10,0.304,0.696,0.00000057,All,800,per hour
Duration,Score,Robust,0.5,0.15,0.206,0.794,0.00086,All,800,per hour
Duration,Score,Classical,0.4,0.18,0.0472,0.7528,0.0263,Subset,400,per hour
Duration,Score,Robust,0.4,0.25,-0.09,0.89,0.1096,Subset,400,per hour
```

Example values are synthetic. If the source only contains one SE convention, provide that method alone.

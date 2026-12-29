---
name: rounding-envelope-benchmark-tolerances
description: "Assess benchmark discrepancies caused by fixed-precision published inputs. Use when failures cluster around small denominators or sums of rounded cells, while preserving the original validation gate."
---

# Compute rounding bounds for published inputs

## Bound publication rounding separately from implementation error

Keep the original benchmark, units, precision and acceptance gate. Establish nearest rounding versus truncation or suppression. For nearest rounding at d decimals use an absolute half-unit error of 0.5 × 10^(-d) in the same units as the reported value.

- For observed z, g and r = z/g, if |g| exceeds its rounding error εg, the exact ratio can differ from r by at most (εz + |r| εg) / (|g| − εg). Add the separately rounded target's error. If the denominator interval reaches zero, report an inconclusive bound. Apply any scale factor consistently.
- For k terms compared with an independently rounded total, add the k absolute error bounds and the total's own error. Include absolute weights for weighted sums.
- For a matrix inverse Θ = A⁻¹, check the input coefficients first. For a consistent submultiplicative norm and input error bound δ, use ‖Θ‖²δ/(1−‖Θ‖δ) only when ‖Θ‖δ < 1. Otherwise investigate conditioning separately. Keep numerical residuals separate from rounding.

Report every original failure, its margin and the largest normalized discrepancy. Compatibility with a bound cannot prove a cause. Overruns remain unresolved until independently explained. Do not replace a failed acceptance gate or change the benchmark after observing the result.

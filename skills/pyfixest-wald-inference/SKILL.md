---
name: pyfixest-wald-inference
description: "Specify and verify Wald tests in PyFixest. Use for linear contrasts, interactions, custom covariance matrices, rank failures or disagreements about reference distributions."
---

# Verify a Wald test in PyFixest

Write the null as `R β = r`. Match the columns of `R` to the ordered names of the fitted coefficients and align both covariance axes to that same order. Verify that each required term survived estimation. Keep the right-hand side separate from the number of independent restrictions.

## Choose the intended contrast

Suppose a model contains a main slope `b` and an interaction coefficient `d` for a binary group. The difference in slopes is `d`. The slope for the second group is `b + d`, with variance `Vbb + Vdd + 2 Vbd`. Testing both slopes jointly against zero requires two independent restrictions when both are identified. Include zero weights for nuisance coefficients.

## Check numerical and statistical support

1. Inspect the installed PyFixest method signature and returned result. Record the version, covariance estimator, finite-sample correction and actual reference distribution. Test a single restriction and a subset explicitly. Whole-model defaults can include unwanted terms.
2. Check finite entries, dimensions, independent restriction rows and symmetry of `V`. Form `S = R V Rᵀ`. Inspect its eigenvalues, condition and effective rank using a stated scale and tolerance. Investigate redundancy, omitted terms and limited variation.
3. Check support in the observations and independent clusters that identify each contrast. A positive estimated variance can coexist with sparse support. Qualify any inference requiring unsupported asymptotics.
4. For a supported positive-definite `S`, compute `u = R β − r` and `W = uᵀ solve(S, u)`. Compare with the package result. If the ordinary test is singular, report it unavailable. A pseudoinverse alone cannot justify the original reference law.
5. For `k` independent restrictions compare `W` with a chi-square reference of `k` degrees of freedom when appropriate. For a justified F reference, report `W/k`, numerator and denominator degrees of freedom and any corrections. Compute the upper-tail probability with the declared distribution.

Check the one-restriction result against the squared corresponding t statistic using identical covariance scaling. Different reference laws can yield different p-values even with matching statistics. Test a redundant restriction and a reordered coefficient vector. Distinguish a new fit, a test on stored coefficients and a recalculation of a tail probability.

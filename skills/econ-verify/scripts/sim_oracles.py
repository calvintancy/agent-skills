"""
Data-generating processes with known answers, for oracle tests of estimators. Every function returns
(data, truth): a pandas frame and the parameter the estimator should recover. Seeded and fast (n in the thousands).

    staggered_did(...)   panel with staggered adoption; truth = ATT by event time and the overall ATT. Effects can
                         grow with event time and differ by cohort, which biases two-way fixed effects (Goodman-Bacon
                         2021) but not a clean stacked or saturated estimator: an oracle that discriminates.
    iv(...)              linear IV with an endogenous regressor; truth = beta, plus the OLS bias direction
    rd(...)              sharp regression discontinuity; truth = the jump at the cutoff
    poisson_counts(...)  counts with many zeros; truth = the semi-elasticity (PPML recovers it, log(1 + y) does not)

Use with recovery(): bias, RMSE and coverage of the 95% interval over seeded replications.
"""
import numpy as np
import pandas as pd


def staggered_did(n_units=400, n_periods=24, cohorts=(8, 12, 16), never_share=0.4, effect=1.0, growth=0.0,
                  cohort_slope=0.0, sigma=1.0, seed=0):
    """Units adopt at one of `cohorts` (periods) or never. Effect at event time e >= 0 for cohort c:
    effect + growth * e + cohort_slope * (c - mean(cohorts)). Unit and period effects are random."""
    rng = np.random.default_rng(seed)
    g = rng.choice(np.array([*cohorts, 0]), size=n_units,
                   p=[*(np.ones(len(cohorts)) * (1 - never_share) / len(cohorts)), never_share])
    a_i, l_t = rng.normal(0, 1, n_units), rng.normal(0, 1, n_periods)
    u, t = np.repeat(np.arange(n_units), n_periods), np.tile(np.arange(n_periods), n_units)
    gi = g[u]
    e = np.where(gi > 0, t - gi, -10_000)
    d = (gi > 0) & (e >= 0)
    cbar = float(np.mean(cohorts))
    tau = np.where(d, effect + growth * e + cohort_slope * (gi - cbar), 0.0)
    y = a_i[u] + l_t[t] + tau + rng.normal(0, sigma, u.size)
    df = pd.DataFrame({"unit": u, "t": t, "cohort": gi, "rel": np.where(gi > 0, e, np.nan), "D": d.astype(int),
                       "y": y, "tau": tau})
    att_e = df[df.D == 1].groupby("rel")["tau"].mean()
    return df, {"att": float(df.loc[df.D == 1, "tau"].mean()), "att_by_rel": att_e.to_dict()}


def iv(n=5000, beta=0.5, strength=0.3, endog=0.6, seed=0):
    """y = beta x + u; x = strength z + v; corr(u, v) = endog. OLS is biased toward the sign of endog."""
    rng = np.random.default_rng(seed)
    z = rng.normal(size=n)
    uv = rng.multivariate_normal([0, 0], [[1, endog], [endog, 1]], size=n)
    x = strength * z + uv[:, 1]
    y = beta * x + uv[:, 0]
    return pd.DataFrame({"y": y, "x": x, "z": z}), {"beta": beta, "first_stage_f": n * strength ** 2}


def rd(n=4000, jump=0.4, slope_l=0.5, slope_r=1.0, curve=0.0, sigma=0.5, seed=0):
    """Running variable on [-1, 1], cutoff 0; y = slope * r + curve * r^2 + jump * (r >= 0) + noise."""
    rng = np.random.default_rng(seed)
    r = rng.uniform(-1, 1, n)
    y = np.where(r >= 0, slope_r, slope_l) * r + curve * r ** 2 + jump * (r >= 0) + rng.normal(0, sigma, n)
    return pd.DataFrame({"r": r, "y": y, "D": (r >= 0).astype(int)}), {"jump": jump}


def poisson_counts(n=6000, beta=0.3, base=0.4, n_groups=50, seed=0):
    """y ~ Poisson(exp(a_g + beta D)) with a low base rate (many zeros). PPML recovers beta; OLS on log(1 + y)
    does not (Chen and Roth 2024)."""
    rng = np.random.default_rng(seed)
    gidx = rng.integers(0, n_groups, n)
    a = np.log(base) + rng.normal(0, 0.5, n_groups)
    D = rng.integers(0, 2, n)
    y = rng.poisson(np.exp(a[gidx] + beta * D))
    return pd.DataFrame({"y": y, "D": D, "g": gidx}), {"beta": beta, "zero_share": float(np.mean(y == 0))}


def recovery(estimate, dgp, truth_key, reps=50, seed0=0, **dgp_kw):
    """Run estimate(data) -> (est, se) on `reps` seeded draws of dgp; return bias, RMSE and 95% coverage against
    truth[truth_key]. A correct estimator has |bias| small relative to the SE and coverage near 0.95."""
    rows = []
    for r in range(reps):
        data, truth = dgp(seed=seed0 + r, **dgp_kw)
        b, s = estimate(data)
        rows.append((b, s, truth[truth_key]))
    b, s, t = (np.array(x, dtype=float) for x in zip(*rows))
    return {"bias": float(np.mean(b - t)), "rmse": float(np.sqrt(np.mean((b - t) ** 2))),
            "coverage": float(np.mean(np.abs(b - t) <= 1.96 * s)), "mean_se": float(np.mean(s)),
            "sd_est": float(np.std(b, ddof=1)) if reps > 1 else float("nan"), "reps": reps}

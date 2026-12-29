"""
Runtime checks for joins, estimation and resampling. Call these from shared wrappers.

    require_terms(fit, ["x1", "x2"])
    out = join_checked(left, right, on="id", how="left", validate="m:1")
    check_unique(panel, ["unit", "t"])
    check_clusters(fit, min_clusters=minimum)
    permute_rows(df, seed)
    check_absorbed(run, y, {"unit": u_level, "period": t_level})

Works with pandas and polars frames and with pyfixest fits (duck-typed: coef(), se(), _N, _G, _eff_F).
"""
import math

import numpy as np


class GuardError(AssertionError):
    """A guard failed. The message says what was expected, what was found, and the usual cause."""


# ── frames ──────────────────────────────────────────────────────────────────────────────────────────────────────────
def _is_polars(df):
    return type(df).__module__.startswith("polars")


def _height(df):
    return df.height if _is_polars(df) else len(df)


def check_unique(df, keys, what="rows"):
    """Each key combination appears once (a panel has one row per unit x period)."""
    keys = [keys] if isinstance(keys, str) else list(keys)
    if _is_polars(df):
        n_dup = _height(df) - df.select(keys).unique().height
    else:
        n_dup = int(df.duplicated(keys).sum())
    if n_dup:
        raise GuardError(f"{n_dup:,} duplicate {what} on {keys}: a join fanned out or the panel was built twice")


def check_no_nulls(df, cols, what="regression columns"):
    """No nulls in the columns a fit or a key reads: the estimator would drop those rows without saying so."""
    cols = [cols] if isinstance(cols, str) else list(cols)
    if _is_polars(df):
        bad = {c: n for c, n in zip(cols, df.select(cols).null_count().row(0)) if n}
    else:
        bad = {c: int(n) for c, n in df[cols].isna().sum().items() if n}
    if bad:
        raise GuardError(f"nulls in {what}: {bad} of {_height(df):,} rows; drop or impute them explicitly and count it")


def join_checked(left, right, on, how="left", validate="m:1", min_match=None, **kw):
    """A join whose cardinality is stated and checked: 'm:1' (the right side has unique keys, so a left join keeps the
    left row count), '1:1', '1:m' or 'm:m' (no check). min_match: smallest share of left rows that must find a match."""
    keys = [on] if isinstance(on, str) else list(on)
    if validate in ("m:1", "1:1"):
        check_unique(right, kw.get("right_on", keys), "keys on the right side of an m:1 join")
    if validate in ("1:1", "1:m"):
        check_unique(left, kw.get("left_on", keys), "keys on the left side of a 1:? join")
    if _is_polars(left):
        import polars as pl
        out = left.join(right.with_columns(pl.lit(True).alias("_jm")), on=on, how=how, **kw)
        matched = out["_jm"].fill_null(False).sum() if "_jm" in out.columns else _height(out)
        out = out.drop("_jm") if "_jm" in out.columns else out
    else:
        out = left.merge(right, on=on, how=how, validate={"m:1": "many_to_one", "1:1": "one_to_one",
                                                          "1:m": "one_to_many", "m:m": "many_to_many"}[validate],
                         indicator="_jm", **kw)
        matched = int((out["_jm"] == "both").sum())
        out = out.drop(columns="_jm")
    if how == "left" and validate in ("m:1", "1:1") and _height(out) != _height(left):
        raise GuardError(f"left join changed the row count {_height(left):,} -> {_height(out):,}")
    if min_match is not None and _height(left) and matched / _height(left) < min_match:
        raise GuardError(f"only {matched / _height(left):.1%} of left rows matched on {keys} (expected >= "
                         f"{min_match:.0%}): key types, codes or spelling differ between the two sides")
    return out


def frame_gb(rows, n_cols, bytes_per=8.0):
    """Rough in-memory size of a numeric frame, in GB."""
    return rows * n_cols * bytes_per / 1e9


def check_frame_size(rows, n_cols, budget_gb, bytes_per=8.0, what="frame", copies=1):
    """Size a frame before building it. copies: how many times the estimator holds it (pyfixest: about 3-4)."""
    gb = frame_gb(rows, n_cols, bytes_per) * copies
    print(f"  {what}: {rows:,} rows x {n_cols} columns x {copies} ~ {gb:,.1f} GB", flush=True)
    if gb > budget_gb:
        raise GuardError(f"{what} would take ~{gb:,.0f} GB (> {budget_gb:,.0f} GB): build it in pieces or keep only the columns the fit reads")
    return gb


def permute_rows(df, seed=0):
    """The same frame with its rows in another order. Run a step on df and on permute_rows(df) and compare: any
    difference is order dependence (an unsorted first(), a tie, a join that does not keep order)."""
    if _is_polars(df):
        return df.sample(fraction=1.0, shuffle=True, seed=seed)
    return df.sample(frac=1.0, random_state=seed)


# ── fits ────────────────────────────────────────────────────────────────────────────────────────────────────────────
def _coef(fit):
    c = fit.coef()
    return dict(zip(list(c.index), np.asarray(c, dtype=float)))


def _se(fit):
    s = fit.se()
    return dict(zip(list(s.index), np.asarray(s, dtype=float)))


def require_terms(fit, terms, finite_se=True):
    """Every term the design is about is in the fit, with a finite, positive standard error. pyfixest drops collinear
    regressors with only a warning; reading a dropped term later raises KeyError far from the cause."""
    terms = [terms] if isinstance(terms, str) else list(terms)
    have, se = _coef(fit), _se(fit)
    missing = [t for t in terms if t not in have]
    if missing:
        raise GuardError(f"terms {missing} are not in the fit (dropped as collinear with the fixed effects or other "
                         f"regressors, or no variation in the sample). Fit has: {list(have)[:12]}")
    if finite_se:
        bad = {t: se.get(t) for t in terms if not (np.isfinite(se.get(t, np.nan)) and se.get(t, 0) > 0)}
        if bad:
            raise GuardError(f"non-finite or zero standard errors for {bad}: a singleton cluster, no residual "
                             "degrees of freedom, or a term identified by one unit")
    return {t: (have[t], se[t]) for t in terms}


def n_clusters(fit):
    g = getattr(fit, "_G", None)
    if g is None:
        return None
    return int(min(g)) if isinstance(g, (list, tuple, np.ndarray)) else int(g)


def check_clusters(fit, min_clusters=30, have_alternative=False):
    """Few clusters make CRV1 p-values too small (Cameron, Gelbach and Miller 2008). Below min_clusters the result must
    also carry a wild cluster bootstrap or randomization inference (have_alternative=True says it does)."""
    g = n_clusters(fit)
    if g is None:
        raise GuardError("the fit has no clusters: state the vcov (CRV1 by the unit of treatment assignment)")
    if g < min_clusters and not have_alternative:
        raise GuardError(f"{g} clusters (< {min_clusters}): add a wild cluster bootstrap or randomization inference "
                         "and report it next to CRV1")
    return g


def check_weak_iv(fit, min_eff_f=10.0):
    """Effective first-stage F (Montiel Olea and Pflueger 2013) at or above min_eff_f; below it, report
    Anderson-Rubin intervals or the tF adjustment (Lee, McCrary, Moreira and Porter 2022) instead of Wald."""
    f = None
    fs = getattr(fit, "first_stage", None)                  # pyfixest >= 0.70: fit.first_stage.diagnostics.eff_f
    if fs is not None and getattr(fs, "diagnostics", None) is not None:
        f = getattr(fs.diagnostics, "eff_f", None)
    if f is None:
        if getattr(fit, "_eff_F", None) is None and hasattr(fit, "IV_Diag"):
            fit.IV_Diag()
        f = getattr(fit, "_eff_F", None)
    if f is None or not np.isfinite(f):
        raise GuardError("no first-stage F on the fit: is this an IV fit?")
    if f < min_eff_f:
        raise GuardError(f"effective first-stage F = {f:.2f} < {min_eff_f:g}: weak instrument")
    return float(f)


def check_log_outcome(y, transform="log1p", max_zero_share=0.0):
    """A log outcome with zeros (log(1 + y), asinh) is not a % change and depends on the units of y (Chen and Roth
    2024). Above max_zero_share of zeros, the levels or Poisson (PPML) result must be reported beside it."""
    y = np.asarray(y, dtype=float)
    share = float(np.mean(y == 0)) if y.size else 0.0
    if transform in ("log1p", "asinh") and share > max_zero_share:
        raise GuardError(f"{share:.1%} zeros in a {transform} outcome: report levels or PPML next to it and do not "
                         "read the coefficient as a % change")
    if transform == "log" and share > 0:
        raise GuardError(f"{share:.1%} zeros in a log outcome: those rows are dropped (-inf); use PPML")
    return share


def check_stacks(panel, unit, stack, rel, treated, exposed_at, t, ref=-1):
    """Stacked event study sample rules (Cengiz et al. 2019; Wing, Freedman and Hollingsworth 2024):
    1. no control unit is exposed (exposed_at, a period or null) at or before its stack's last period;
    2. treated units are first exposed at their stack's event (rel = t - exposed_at);
    3. every stack has the reference period `ref` for its treated units and has at least one control.
    panel: pandas or polars with one row per unit x period x stack."""
    if _is_polars(panel):
        panel = panel.to_pandas()
    p = panel
    last = p.groupby(stack)[t].transform("max")
    ctrl = p[p[treated] == 0]
    bad_c = ctrl[ctrl[exposed_at].notna() & (ctrl[exposed_at] <= last.loc[ctrl.index])]
    if len(bad_c):
        raise GuardError(f"{bad_c[unit].nunique():,} control units are exposed inside their stack window (first "
                         f"case: unit {bad_c[unit].iloc[0]} in stack {bad_c[stack].iloc[0]}): forbidden comparison")
    tr = p[p[treated] == 1]
    off = tr[(tr[t] - tr[exposed_at]) != tr[rel]]
    if len(off):
        raise GuardError(f"{len(off):,} treated rows where rel != t - first exposure: event time is miscoded")
    no_ref = sorted(set(tr[stack]) - set(tr.loc[tr[rel] == ref, stack]))
    if no_ref:
        raise GuardError(f"stacks {no_ref[:5]} have no treated row at the reference period {ref}")
    no_ctrl = sorted(set(p[stack]) - set(ctrl[stack]))
    if no_ctrl:
        raise GuardError(f"stacks {no_ctrl[:5]} have no control units")


def noop_rows(rob, baseline_check="baseline", est="est", se="se", outcome="outcome", check="check", note="note"):
    """Robustness rows whose estimate and standard error equal the baseline of the same outcome exactly: the variant
    changed nothing the model sees (a filter that matches no row, a dummy absorbed by the fixed effects). Rows whose
    note says 'by design' are left out. Returns the offending rows (empty = fine)."""
    if _is_polars(rob):
        rob = rob.to_pandas()
    base = rob[rob[check].astype("string").str.lower().str.startswith(baseline_check)]
    base = base.drop_duplicates(outcome).set_index(outcome)
    r = rob[~rob.index.isin(base.index) & ~rob[check].astype("string").str.lower().str.startswith(baseline_check)]
    if note in r:
        r = r[~r[note].astype("string").str.contains("by design", case=False, na=False)]
    b_est = r[outcome].map(base[est])
    b_se = r[outcome].map(base[se]) if se in base else np.nan
    same = (r[est] == b_est) & ((r[se] == b_se) if se in r else True)
    return r[same.fillna(False)]


def require_converged(fit):
    """Refuse nonconverged Poisson and GLM fits even if they return numbers."""
    ok = getattr(fit, "convergence", getattr(fit, "_convergence", True))
    if ok is False:
        raise GuardError(f"the fit did not converge in {getattr(fit, 'maxiter', '?')} iterations: separation, a "
                         "regressor that only one group has, or extreme counts; do not report its numbers")
    return True


# ── randomization inference and multiple testing ───────────────────────────────────────────────────────────────────
class PlaceboResult:
    """Placebo / permutation draws together with the draws that failed. A failed draw counts as at least as extreme
    as the observed statistic (conservative): dropping failures makes p too small, because failures cluster in the
    high-variance draws."""

    def __init__(self, observed, draws, n_fail, two_sided=True):
        if n_fail is None or int(n_fail) < 0:
            raise GuardError("n_fail must be counted (0 only if every draw ran)")
        self.observed, self.draws, self.n_fail = float(observed), np.asarray(draws, dtype=float), int(n_fail)
        self.two_sided = two_sided
        if np.isnan(self.draws).any():
            raise GuardError("NaN among the draws: count failed draws in n_fail instead of storing NaN")

    @property
    def n(self):
        return self.draws.size + self.n_fail

    def p(self):
        """(1 + #{as extreme} + n_fail) / (1 + draws + n_fail)."""
        if self.n == 0:
            raise GuardError("no draws")
        s = np.abs(self.draws) >= abs(self.observed) if self.two_sided else self.draws >= self.observed
        return (1 + int(s.sum()) + self.n_fail) / (1 + self.n)


def run_placebos(stat, inputs, observed, two_sided=True):
    """Run stat(x) for each x and keep failures counted, not dropped. Use this instead of try/except/pass in a loop."""
    draws, fails = [], 0
    for x in inputs:
        try:
            v = stat(x)
        except Exception:      # econ-lint: ok EL02 (counted in n_fail, which raises p)
            fails += 1
            continue
        if v is None or not np.isfinite(v):
            fails += 1
        else:
            draws.append(v)
    return PlaceboResult(observed, draws, fails, two_sided)


def select_exact(available, wanted, what="outcomes"):
    """Pick columns or rows by exact name. Prefix, regex and case-insensitive matches pull in neighbours:
    require an exact match, including case. Raises on a name that is missing."""
    available = list(available)
    missing = [w for w in wanted if w not in available]
    if missing:
        raise GuardError(f"{what} not found: {missing}; near names: "
                         f"{[a for a in available if any(m.lower()[:6] in str(a).lower() for m in missing)][:6]}")
    return [w for w in wanted]


class Family:
    """A multiple-testing family: explicit members (no pattern), a key that is not null, at least two members, and
    adjusted p-values that are never below the raw ones and keep their order. New analyses get a new Family, so
    adding outcomes later does not move the q-values already reported."""

    def __init__(self, key, members):
        if key is None or (isinstance(key, float) and math.isnan(key)) or str(key).strip() == "":
            raise GuardError("family key is null: rows with a null key drop out of groupby and lose their q-value")
        members = list(members)
        if len(members) < 2:
            raise GuardError(f"family {key!r} has {len(members)} member(s): an adjusted p equals the raw p; merge it "
                             "into a family or report it as a single test")
        if len(set(members)) != len(members):
            raise GuardError(f"family {key!r} lists a member twice")
        self.key, self.members = key, members

    def check_adjusted(self, raw, adjusted):
        """Adjusted p >= raw p (Holm, Romano-Wolf, Westfall-Young and BH all satisfy it) and the order is kept."""
        raw, adj = np.asarray(raw, dtype=float), np.asarray(adjusted, dtype=float)
        if raw.shape != adj.shape or raw.size != len(self.members):
            raise GuardError(f"family {self.key!r}: {len(self.members)} members, {raw.size} raw, {adj.size} adjusted")
        if (adj < raw - 1e-12).any():
            i = int(np.argmax(raw - adj))
            raise GuardError(f"family {self.key!r}: adjusted p {adj[i]:.4g} < raw p {raw[i]:.4g} for "
                             f"{self.members[i]!r} (R vs R + 1 in the denominator, or ties counted on one side)")
        o = np.argsort(raw, kind="mergesort")
        if (np.diff(adj[o]) < -1e-12).any():
            raise GuardError(f"family {self.key!r}: adjusted p-values do not keep the order of the raw ones")
        return True


def require_inputs(*paths, min_files=1, pattern="*"):
    """For tests and checks over folders: the folder exists and holds files. A check pointed at a folder that does not
    exist passes vacuously."""
    from pathlib import Path
    for p in map(Path, paths):
        if not p.exists():
            raise GuardError(f"{p} does not exist: the check would pass without looking at anything")
        if p.is_dir() and len(list(p.rglob(pattern))) < min_files:
            raise GuardError(f"{p} has fewer than {min_files} file(s) matching {pattern}")


def check_absorbed(run, y, levels, tol=1e-6):
    """Adding to the outcome anything the fixed effects absorb (a level per unit, per period, per group x period) must
    change no result. `run(y)` returns {name: number} for everything reported: estimates, standard errors, p-values, and
    the same statistics under permuted or placebo assignments, where a period can lose its last clean row and its
    minimum-norm effect of 0 lets the raw level through. `levels`: {name: array like y}, sized like the real ones."""
    y = np.asarray(y, dtype=float)
    base, bad = run(y), []
    for nm, lev in levels.items():
        new = run(y + np.asarray(lev, dtype=float))
        if set(new) != set(base):
            raise GuardError(f"adding the {nm} level changed which results exist: {sorted(set(new) ^ set(base))[:5]}")
        gap = {k: abs(float(new[k]) - float(base[k])) for k in base}
        k = max(gap, key=lambda i: gap[i] if gap[i] == gap[i] else math.inf)
        if not gap[k] <= tol:
            bad.append(f"{nm} level: {sum(not g <= tol for g in gap.values())} of {len(gap)} results moved, most {k!r} by {gap[k]:.3g}")
    if bad:
        raise GuardError("; ".join(bad) + " (an effect that is not identified on some sample is being used)")


def close(a, b, rtol=1e-7, atol=1e-12):
    """Two estimates agree (relative tolerance; atol for values that are zero in theory)."""
    return math.isclose(float(a), float(b), rel_tol=rtol, abs_tol=atol)

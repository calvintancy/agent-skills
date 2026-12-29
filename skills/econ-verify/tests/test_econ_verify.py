"""Regression checks using deterministic toy data. Run python -m pytest -q tests/."""
import sys
import textwrap
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import ab_compare  # noqa: E402
import econ_lint  # noqa: E402
import guards as G  # noqa: E402
import sim_oracles as SO  # noqa: E402

pf = pytest.importorskip("pyfixest")
warnings.filterwarnings("ignore")


def lint(tmp_path, src, extra=None):
    """Write src as pkg/mod.py (with extra files) and lint it; returns the rule codes found."""
    for name, text in {"lib/__init__.py": "", "lib/raw.py": "def transform(x):\n    return x * 2\n",
                       **(extra or {})}.items():
        p = tmp_path / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(textwrap.dedent(text))
    f = tmp_path / "pkg" / "mod.py"
    f.parent.mkdir(exist_ok=True)
    f.write_text(textwrap.dedent(src))
    econ_lint._module_names.clear()
    return [code for _, _, code, _ in econ_lint.lint_file(f)]


# EL01: a local binding hides an import
def test_el01_local_assignment_hides_the_module(tmp_path):
    bug = """
        from lib import raw
        def process(x, keyed):
            if keyed:
                raw = "key"          # was meant to be a column name
            return raw.transform(x)
    """
    assert lint(tmp_path, bug) == ["EL01"]
    assert lint(tmp_path, bug.replace('raw = "key"', 'kc = "key"')) == []


def test_el01_local_import_hides_a_module_level_function(tmp_path):
    bug = """
        def labels(x):
            return x
        def checks():
            from lib import raw as labels
            return labels(0)
    """
    assert lint(tmp_path, bug) == ["EL01"]
    assert lint(tmp_path, bug.replace("raw as labels", "raw as LBL")) == []


def test_el01_ignores_a_local_that_only_shares_the_name(tmp_path):
    ok = """
        from lib import raw
        def f(df):
            raw = df["x"]
            return raw.drop_nulls()       # not an attribute of lib.raw
    """
    assert lint(tmp_path, ok) == []


# ── EL02-EL05 ───────────────────────────────────────────────────────────────────────────────────────────────────────
def test_el02_swallowed_failure_and_its_reasoned_suppression(tmp_path):
    bug = """
        def ri(draws, stat):
            out = []
            for d in draws:
                try:
                    out.append(stat(d))
                except Exception:
                    pass
            return out
    """
    assert lint(tmp_path, bug) == ["EL02"]
    assert lint(tmp_path, bug.replace("except Exception:", "except Exception:  # econ-lint: ok EL02 (counted below)")) == []
    reported = bug.replace("except Exception:\n                    pass",
                           "except Exception as e:\n                    print('draw failed', e)")
    assert lint(tmp_path, reported) == []


def test_el03_regression_without_vcov(tmp_path):
    assert lint(tmp_path, "import pyfixest as pf\nf = pf.feols('y ~ x', d)\n") == ["EL03"]
    assert lint(tmp_path, "import pyfixest as pf\nf = pf.feols('y ~ x', d, vcov={'CRV1': 'g'})\n") == []
    assert lint(tmp_path, "import pyfixest as pf\nf = pf.did2s(d, 'y', 'a', 'b', 'D', cluster='g')\n") == []
    assert lint(tmp_path, "from lib import raw\nf = raw.feols('y ~ x', d)\n") == []          # a user-defined wrapper


def test_el06_column_named_like_a_frame_method(tmp_path):
    """DataFrame.stack can mask a column with the same name."""
    assert lint(tmp_path, "clean = p[~((p.unit == 12) & (p.stack == 2))]\n") == ["EL06"]
    assert lint(tmp_path, "clean = p[~((p['unit'] == 12) & (p['stack'] == 2))]\n") == []
    assert lint(tmp_path, "bad = d[d.count > 2]\n") == ["EL06"]
    assert lint(tmp_path, "ok = df.height == 0 or df.shape[0] == 0 or np.mean == 1\n") == []   # properties
    assert lint(tmp_path, "ok = len(df) == 0\n") == []


def test_el07_bounds_that_skip_a_missing_run(tmp_path):
    """A union of two intervals should propagate failure in either."""
    assert lint(tmp_path, "lb = np.fmin(m.lower_a, m.lower_b)\nub = np.fmax(m.upper_a, m.upper_b)\n") == ["EL07"] * 2
    assert lint(tmp_path, "d = np.nanmax(np.abs(a - b))\n") == ["EL07"]
    assert lint(tmp_path, "d = np.nanmax(x)   # econ-lint: ok EL07 (missing pattern compared above)\n") == []
    assert lint(tmp_path, "lb = np.minimum(m.lower_a, m.lower_b)\n") == []


def test_el04_string_keys_and_el05_first_after_join(tmp_path):
    assert lint(tmp_path, "k = d['a'].astype(str) + '_' + d['b'].astype(str)\n") == ["EL04"]
    assert lint(tmp_path, "x = a.join(b, on='k').group_by('k').first()\n") == ["EL05"]
    assert lint(tmp_path, "x = a.join(b, on='k').sort('k', 't').group_by('k').first()\n") == []
    assert lint(tmp_path, "x = a.group_by('k').agg(pl.col('v').sum()).head(5)\n") == ["EL05"]


# ── guards ──────────────────────────────────────────────────────────────────────────────────────────────────────────
@pytest.fixture
def panel():
    rng = np.random.default_rng(0)
    n = 1500
    d = pd.DataFrame({"g": rng.integers(0, 40, n), "t": rng.integers(0, 8, n), "x": rng.normal(size=n)})
    d["y"] = 1 + 2 * d.x + rng.normal(size=n)
    return d


def test_require_terms_replays_collinearity(panel):
    """A guard must identify a collinear term dropped during estimation."""
    panel["x_dup"] = 2 * panel.x
    f = pf.feols("y ~ x + x_dup | g + t", panel, vcov={"CRV1": "g"})
    with pytest.raises(G.GuardError, match="x_dup.*collinear"):
        G.require_terms(f, ["x", "x_dup"])
    b, s = G.require_terms(f, "x")["x"]
    assert abs(b - 2) < 0.1 and s > 0


def test_clusters_and_weak_iv(panel):
    f = pf.feols("y ~ x | t", panel, vcov={"CRV1": "t"})
    with pytest.raises(G.GuardError, match="8 clusters"):
        G.check_clusters(f, min_clusters=30)
    assert G.check_clusters(f, min_clusters=30, have_alternative=True) == 8
    d, _ = SO.iv(n=3000, strength=0.02, seed=1)
    weak = pf.feols("y ~ 1 + [x ~ z]", d, vcov="hetero")
    with pytest.raises(G.GuardError, match="weak instrument"):
        G.check_weak_iv(weak)
    d, truth = SO.iv(n=3000, strength=0.5, seed=1)
    strong = pf.feols("y ~ 1 + [x ~ z]", d, vcov="hetero")
    assert G.check_weak_iv(strong) > 10 and abs(strong.coef()["x"] - truth["beta"]) < 0.1


@pytest.mark.parametrize("lib", ["pandas", "polars"])
def test_join_checked_catches_fan_out_and_poor_match(lib):
    left = pd.DataFrame({"k": [1, 2, 3, 4], "v": [1.0, 2, 3, 4]})
    right_dup = pd.DataFrame({"k": [1, 1, 2], "w": [9, 8, 7]})
    right_ok = pd.DataFrame({"k": [1, 2], "w": [9, 7]})
    if lib == "polars":
        pl = pytest.importorskip("polars")
        left, right_dup, right_ok = (pl.from_pandas(x) for x in (left, right_dup, right_ok))
    with pytest.raises(G.GuardError, match="duplicate"):
        G.join_checked(left, right_dup, on="k", validate="m:1")
    out = G.join_checked(left, right_ok, on="k", validate="m:1")
    assert G._height(out) == 4
    with pytest.raises(G.GuardError, match="50.0% of left rows matched"):
        G.join_checked(left, right_ok, on="k", validate="m:1", min_match=0.9)


def test_check_stacks_finds_forbidden_comparisons():
    rows = []
    for s, ev in ((1, 5), (2, 9)):
        for u, (tr, first) in {10: (1, ev), 11: (0, None), 12: (0, 10)}.items():
            for t in range(ev - 3, ev + 3):
                rows.append({"stack": s, "unit": u, "t": t, "treated": tr, "first_exposed": first,
                             "rel": t - ev if tr else -1})
    p = pd.DataFrame(rows)
    with pytest.raises(G.GuardError, match="exposed inside their stack window"):
        G.check_stacks(p, "unit", "stack", "rel", "treated", "first_exposed", "t")
    clean = p[~((p["unit"] == 12) & (p["stack"] == 2))]   # unit 12 becomes ineligible during the second window
    G.check_stacks(clean, "unit", "stack", "rel", "treated", "first_exposed", "t")
    bad_rel = clean.assign(rel=np.where(clean.treated == 1, clean.rel + 1, clean.rel))
    with pytest.raises(G.GuardError, match="rel != t - first exposure"):
        G.check_stacks(bad_rel, "unit", "stack", "rel", "treated", "first_exposed", "t")


def test_log_outcome_noop_rows_and_size():
    with pytest.raises(G.GuardError, match="zeros"):
        G.check_log_outcome([0, 0, 3, 4], "log1p")
    assert G.check_log_outcome([1, 2, 3], "log1p") == 0
    rob = pd.DataFrame({"check": ["baseline", "variant A", "variant B"], "outcome": ["y"] * 3,
                        "est": [0.1, 0.08, 0.1], "se": [0.02, 0.03, 0.02], "note": ["", "", ""]})
    assert G.noop_rows(rob)["check"].tolist() == ["variant B"]
    with pytest.raises(G.GuardError, match="build it in pieces"):
        G.check_frame_size(1_000_000, 5, budget_gb=0.01, copies=1)


# ── ab_compare ──────────────────────────────────────────────────────────────────────────────────────────────────────
def test_ab_compare_order_tolerance_and_missing(tmp_path, capsys):
    a, b = tmp_path / "old", tmp_path / "new"
    for d in (a, b):
        d.mkdir()
    t = pd.DataFrame({"outcome": ["y1", "y2"], "est": [0.123456789, -1.5], "commit": ["aaa", "aaa"]})
    t.to_csv(a / "r.csv", index=False)
    t.iloc[::-1].assign(commit="bbb", est=lambda x: x.est * (1 + 1e-9)).to_csv(b / "r.csv", index=False)
    assert ab_compare.main([str(a), str(b)]) == 0
    t.assign(est=[0.1235, -1.5]).to_csv(b / "r.csv", index=False)
    assert ab_compare.main([str(a), str(b)]) == 1
    t.to_csv(b / "r.csv", index=False)
    t.to_csv(a / "only_old.csv", index=False)
    assert ab_compare.main([str(a), str(b)]) == 1 and "only in old" in capsys.readouterr().out


# ── oracles: estimators against known answers ───────────────────────────────────────────────────────────────────────
def _twfe(d):
    f = pf.feols("y ~ D | unit + t", d, vcov={"CRV1": "unit"})
    return f.coef()["D"], f.se()["D"]


def test_oracle_twfe_recovers_a_constant_effect():
    r = SO.recovery(_twfe, SO.staggered_did, "att", reps=12, effect=1.0)
    assert abs(r["bias"]) < 0.05 and r["coverage"] >= 0.75


def test_oracle_discriminates_twfe_bias_under_dynamic_effects():
    """With effects that grow with event time, static TWFE misses the ATT (Goodman-Bacon 2021); an event study on
    never-treated controls recovers each event-time effect. The oracle must tell the two apart."""
    d, truth = SO.staggered_did(effect=0.5, growth=0.25, seed=3)
    b, _ = _twfe(d)
    assert abs(b - truth["att"]) > 0.3
    d["rel_c"] = np.where(d.cohort == 0, -1, d["rel"].clip(-6, 8)).astype(int)   # never treated: reference bin
    es = pf.feols("y ~ i(rel_c, ref=-1) | unit + t", d[(d.cohort == 0) | d.rel.between(-6, 8)],
                  vcov={"CRV1": "unit"})
    c = es.coef()
    for e in (0, 3, 6):
        assert abs(c[f"rel_c::{e}"] - truth["att_by_rel"][e]) < 0.3


def test_oracle_ppml_not_log1p_on_counts_with_zeros():
    d, truth = SO.poisson_counts(seed=2)
    assert truth["zero_share"] > 0.4
    ppml = pf.fepois("y ~ D | g", d, vcov={"CRV1": "g"}).coef()["D"]
    ols = pf.feols("ly ~ D | g", d.assign(ly=np.log1p(d.y)), vcov={"CRV1": "g"}).coef()["D"]
    assert abs(ppml - truth["beta"]) < 0.06 and abs(ols - truth["beta"]) > 0.1


# ── randomization inference, families, exact selection, vacuous checks ─────────────────────────────────────────────
def test_failed_placebo_draws_raise_p_instead_of_vanishing():
    """Dropping failed draws can bias a p-value."""
    rng = np.random.default_rng(0)
    xs = list(rng.normal(size=199))
    def stat(x):                      # the noisiest draws fail to fit
        if abs(x) > 1.5:
            raise RuntimeError("did not converge")
        return x
    full = G.run_placebos(stat, xs, observed=1.4)
    dropped = G.PlaceboResult(1.4, full.draws, n_fail=0)
    assert full.n_fail > 0 and full.p() > dropped.p()
    assert full.n == 199
    with pytest.raises(G.GuardError, match="NaN"):
        G.PlaceboResult(1.0, [0.1, np.nan], n_fail=0)


def test_select_exact_refuses_neighbours():
    cols = ["v1", "v2", "v_other"]
    assert [c for c in cols if c.startswith("v")] == cols          # a prefix match picks all three
    assert G.select_exact(cols, ["v1", "v2"]) == ["v1", "v2"]
    with pytest.raises(G.GuardError, match="not found"):
        G.select_exact(["Series-a"], ["Series-A"])


def test_family_rules():
    with pytest.raises(G.GuardError, match="null"):
        G.Family(np.nan, ["a", "b"])
    with pytest.raises(G.GuardError, match="1 member"):
        G.Family("src", ["a"])
    fam = G.Family("main", ["a", "b", "c"])
    assert fam.check_adjusted([0.01, 0.04, 0.2], [0.03, 0.08, 0.2])
    with pytest.raises(G.GuardError, match="adjusted p .* < raw p"):
        fam.check_adjusted([0.01, 0.04, 0.2], [0.03, 0.035, 0.2])      # WY divided by R, raw by R + 1


def test_require_inputs_and_converged(tmp_path, panel):
    with pytest.raises(G.GuardError, match="does not exist"):
        G.require_inputs(tmp_path / "missing_inputs")
    (tmp_path / "x.py").write_text("")
    G.require_inputs(tmp_path, pattern="*.py")
    d = panel.assign(n=np.random.default_rng(1).poisson(1, len(panel)))
    assert G.require_converged(pf.fepois("n ~ x | g", d, vcov={"CRV1": "g"}))


def _imputed_gap(y, unit, t, treated_from, link):
    """Two-step imputation on a small panel. Period effects from the clean rows by minimum-norm least squares; link: a
    treated unit's earlier rows count only in periods that have a clean row."""
    clean = t < np.array([treated_from.get(u, 99) - 4 for u in unit])
    D = np.column_stack([unit == u for u in np.unique(unit)] + [t == p for p in np.unique(t)]).astype(float)
    b = np.linalg.lstsq(D[clean], y[clean], rcond=None)[0]
    k = len(np.unique(unit))
    r = y - D[:, k:] @ b[k:]
    has = np.isin(t, t[clean])
    out = []
    for u, g in treated_from.items():
        pre, post = (unit == u) & ~clean & (t < g), (unit == u) & (t >= g) & has
        pre = pre & has if link else pre
        out.append(r[post].mean() - r[pre].mean())
    return float(np.mean(out))


def test_check_absorbed_finds_a_level_leak_under_permuted_dates():
    """A permutation can leave a period with no clean comparison rows."""
    rng = np.random.default_rng(0)
    unit, t = np.repeat(np.arange(6), 12), np.tile(np.arange(12), 6)
    keep = ~((unit >= 3) & (t == 6))                                    # missing observations for a subset of units
    unit, t = unit[keep], t[keep]
    y = rng.normal(0, 0.1, len(unit))
    real, permuted = {0: 6, 1: 6}, {0: 8, 1: 8, 2: 8}                    # reassignment changes comparison support
    levels = {"period": rng.normal(0, 0.3, 12)[t], "unit": rng.normal(0, 0.3, 6)[unit]}
    G.check_absorbed(lambda v: {"real": _imputed_gap(v, unit, t, real, link=False)}, y, levels)
    run = lambda link: lambda v: {"real": _imputed_gap(v, unit, t, real, link), "permuted": _imputed_gap(v, unit, t, permuted, link)}
    with pytest.raises(G.GuardError, match="period level: 1 of 2 results moved, most 'permuted'"):
        G.check_absorbed(run(False), y, levels)
    G.check_absorbed(run(True), y, levels)

"""
Compare two result folders table by table: the A/B check for any change that should not move a number (refactor,
speed or memory work, a switch turned off). Exit 1 if a table differs beyond tolerance or exists on one side only.

    python ab_compare.py OLD_DIR NEW_DIR [--rtol 1e-7] [--atol 1e-12] [--ignore REGEX] [--glob "*.csv"]
                         [--allow-missing] [--show 5] [--mask REGEX]

Rows are matched after sorting on every column (text first, then numbers rounded to the tolerance), so a
change in row order alone is reported as "same rows, other order", not as a difference. --ignore drops columns whose
name matches (default: commit, run time, host, path and timestamp columns). Parquet files are compared too when polars
is installed.
"""
import argparse
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

DEFAULT_IGNORE = (r"(^|_)(commit|git|sha|elapsed|seconds|runtime|run_time|minutes_run|host|path|file|written|created"
                  r"|timestamp|peak|mem|rss|threads|workers)($|_)|_gb$")    # run metadata, not results


def read(p):
    if p.suffix == ".parquet":
        import polars as pl
        return pl.read_parquet(p).to_pandas()
    return pd.read_csv(p, low_memory=False)


def canon(df, ignore, decimals, mask=None):
    df = df[[c for c in df.columns if not re.search(ignore, str(c), re.I)]].copy()
    if mask:
        for c in df.columns:
            if df[c].dtype == object or str(df[c].dtype) in ("string", "str"):
                df[c] = df[c].astype("string").str.replace(mask, "<masked>", regex=True)
    num = [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c]) and not pd.api.types.is_bool_dtype(df[c])]
    txt = [c for c in df.columns if c not in num]
    parts = [df[txt].astype("string").fillna("<NA>")] if txt else []
    parts += [df[num].round(decimals)] if num else []
    key = pd.concat(parts, axis=1) if parts else pd.DataFrame(index=df.index)
    order = key.sort_values(list(key.columns), kind="mergesort").index if len(key.columns) else df.index
    return df.loc[order].reset_index(drop=True), num, txt


def compare(a, b, rtol, atol, ignore, mask=None):
    if list(a.columns) != list(b.columns):
        ca, cb = set(a.columns), set(b.columns)
        if ca != cb:
            return "DIFF", f"columns differ: only old {sorted(ca - cb)[:5]}, only new {sorted(cb - ca)[:5]}"
        b = b[list(a.columns)]
    if len(a) != len(b):
        return "DIFF", f"rows {len(a):,} -> {len(b):,}"
    decimals = max(0, int(-np.log10(max(rtol, 1e-15))) - 1)
    a2, num, txt = canon(a, ignore, decimals, mask)
    b2, _, _ = canon(b, ignore, decimals, mask)
    for c in txt:
        x, y = a2[c].astype("string").fillna("<NA>"), b2[c].astype("string").fillna("<NA>")
        if not (x == y).all():
            i = int(np.argmax((x != y).to_numpy()))
            return "DIFF", f"text column {c!r} row {i}: {x.iloc[i]!r} -> {y.iloc[i]!r}"
    worst = (0.0, None, None)
    for c in num:
        x, y = a2[c].to_numpy(dtype=float), b2[c].to_numpy(dtype=float)
        nan_x, nan_y = np.isnan(x), np.isnan(y)
        if (nan_x != nan_y).any():
            i = int(np.argmax(nan_x != nan_y))
            return "DIFF", f"column {c!r} row {i}: {x[i]} -> {y[i]} (missing on one side)"
        inf_x, inf_y = np.isinf(x), np.isinf(y)
        if ((inf_x | inf_y) & ~((x == y) | (nan_x & nan_y))).any():
            i = int(np.argmax((inf_x | inf_y) & (x != y)))
            return "DIFF", f"column {c!r} row {i}: {x[i]} -> {y[i]} (infinite on one side)"
        ok = ~nan_x & ~inf_x
        d = np.abs(x[ok] - y[ok])
        tol = atol + rtol * np.abs(x[ok])
        if (d > tol).any():
            rel = d / np.maximum(np.abs(x[ok]), 1e-300)
            j = int(np.argmax(d - tol))
            return "DIFF", f"column {c!r}: {x[ok][j]!r} -> {y[ok][j]!r} (rel {rel[j]:.2e}; {int((d > tol).sum())} cells)"
        if d.size:
            r = float((d / np.maximum(np.abs(x[ok]), 1e-300)).max())
            if r > worst[0]:
                worst = (r, c, None)
    same_order = a.reset_index(drop=True).equals(b.reset_index(drop=True))
    msg = "identical" if same_order else ("equal at tolerance" if worst[0] else "same rows, other order")
    if worst[0]:
        msg += f" (largest rel diff {worst[0]:.1e} in {worst[1]!r})"
    return "OK", msg


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("old"), ap.add_argument("new")
    ap.add_argument("--rtol", type=float, default=1e-7)
    ap.add_argument("--atol", type=float, default=1e-12)
    ap.add_argument("--ignore", default=DEFAULT_IGNORE)
    ap.add_argument("--glob", action="append", default=None)
    ap.add_argument("--mask", default=r"(?:/[\w.@+-]+){2,}", help="regex replaced in text cells before comparing "
                    "(default: absolute paths, which differ between run folders); '' for none")
    ap.add_argument("--allow-missing", action="store_true")
    ap.add_argument("--show", type=int, default=20, help="differences to print")
    a = ap.parse_args(argv)
    old, new = Path(a.old), Path(a.new)
    pats = a.glob or ["*.csv", "*.parquet"]
    rel = lambda root: {p.relative_to(root) for pat in pats for p in root.rglob(pat) if "logs" not in p.parts}
    ro, rn = rel(old), rel(new)
    counts, shown = {"OK": 0, "DIFF": 0, "MISSING": 0}, 0
    for r in sorted(ro | rn):
        if r not in ro or r not in rn:
            counts["MISSING"] += 1
            if shown < a.show:
                print(f"MISSING {r}: only in {'old' if r in ro else 'new'}")
                shown += 1
            continue
        try:
            st, msg = compare(read(old / r), read(new / r), a.rtol, a.atol, a.ignore, a.mask or None)
        except Exception as e:                       # econ-lint: ok EL02 (reported as a difference)
            st, msg = "DIFF", f"cannot compare: {type(e).__name__}: {e}"
        counts[st] += 1
        if st != "OK" and shown < a.show:
            print(f"{st} {r}: {msg}")
            shown += 1
    print(f"ab_compare: {counts['OK']} equal, {counts['DIFF']} differ, {counts['MISSING']} on one side only "
          f"(rtol {a.rtol:g}, atol {a.atol:g})")
    bad = counts["DIFF"] or (counts["MISSING"] and not a.allow_missing)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

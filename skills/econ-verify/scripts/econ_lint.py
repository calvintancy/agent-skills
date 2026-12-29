"""
Static checks for common errors in estimation code.

    python econ_lint.py [paths ...]          # files or folders (default: .); exit 1 if any error
    python econ_lint.py --list               # the rules
    python econ_lint.py --strict ...         # warnings (EL04, EL05, EL07) also fail

A line ending in `# econ-lint: ok EL0n (why)` skips that rule on that line; for EL02 an existing
`# noqa: BLE001 (why)` on the except line counts too.

EL01  A function binds a name the module imports (assignment, for/with target, local import of something else) and
      also uses it as that import. Python makes the name local in the whole function: the import is gone there, so the
      use raises UnboundLocalError or gets the wrong object.
EL02  An `except` that swallows: bare `except:` or `except Exception/BaseException` whose body only passes, continues,
      returns None or prints. A failed estimate then looks like a missing row. Route skips through one recorder that
      writes the reason to a file the report reads.
EL03  A regression call (feols, fepois, feglm, event_study, did2s, lpdid, OLS/PanelOLS fit) without an explicit
      `vcov=` / `cov_type=`. The default is iid, which is almost never the design's inference.
EL04  A key built with `.astype(str)` and `+`: NaN becomes the text 'nan' (pandas 2) or stays NaN (pandas 3), so
      groups merge or rows vanish depending on the pandas version; also ~60 B per row. Use integer codes or
      pl.concat_str.
EL06  A comparison of `df.<name>` with a value where <name> is a DataFrame method (stack, count, rank, size, mean,
      ...): the bound method is used, not the column, so `p[~((p.unit == 12) & (p.stack == 2))]` keeps every row
      without an error. Use p["stack"].
EL05  An order-dependent step (.first(), .last(), .head(), unique/drop_duplicates keeping first, sample) in the same
      method chain after a join or group_by with no sort between. polars joins and group_bys do not keep row order,
      so the result changes from run to run.
EL07  np.fmin / fmax / nanmin / nanmax skip missing values, so a failed run vanishes from an interval bound or from a
      "largest difference" and the result still reads as robust or equal. Test the missing pattern first and fail on
      it, or use np.minimum / np.maximum / max.
"""
import ast
import importlib.util
import re
import sys
from pathlib import Path

RULES = {k: v.strip().split("\n")[0] for k, v in re.findall(r"^(EL\d\d)  (.+?)(?=^EL\d\d  |\Z)", __doc__, re.S | re.M)}
REG_FUNCS = {"feols", "fepois", "feglm", "event_study", "did2s", "lpdid"}
ESTIMATOR_LIBS = {"pyfixest", "linearmodels", "statsmodels"}
SEVERITY = {"EL01": "error", "EL02": "error", "EL03": "error", "EL04": "warn", "EL05": "warn", "EL06": "error",
            "EL07": "warn"}
FRAME_METHODS = {   # callables only: properties (shape, size, height, values, columns, T ...) compare fine
    "stack", "unstack", "count", "rank", "mean", "median", "sum", "min", "max", "std", "var", "first", "last", "head",
    "tail", "pivot", "melt", "shift", "diff", "abs", "round", "clip", "filter", "sort", "update", "items", "keys",
    "pop", "get", "copy", "describe", "explode", "join", "merge", "sample", "where", "mask", "isin", "rename", "drop",
    "plot", "transform", "apply", "agg", "groupby", "group_by", "select", "rows", "row", "item", "product", "prod",
    "mode", "quantile", "corr", "cov", "skew", "kurt", "all", "any", "eq", "ne", "lt", "gt", "le", "ge", "add", "sub",
    "mul", "div", "pow", "dot", "lazy", "unique", "nunique", "cumsum", "pct_change", "interpolate", "fillna",
    "fill_null", "replace", "query", "to_numpy", "to_list"}
ORDER_DEP = {"first", "last", "head", "tail", "sample", "drop_duplicates", "unique"}
UNORDERED = {"join", "join_asof", "merge", "agg", "pivot", "explode"}   # outputs whose row order is not defined
_module_names = {}


def module_names(dotted, base):
    """Top-level names a module defines, read from its source (not executed). None if it cannot be found."""
    if dotted in _module_names:
        return _module_names[dotted]
    names, src = None, None
    for root in [base, *base.parents, *[Path(p) for p in sys.path if p]]:
        for cand in (root / Path(*dotted.split(".")).with_suffix(".py"), root / Path(*dotted.split(".")) / "__init__.py"):
            if cand.is_file():
                src = cand
                break
        if src:
            break
    if src is None:
        try:
            spec = importlib.util.find_spec(dotted)
            src = Path(spec.origin) if spec and spec.origin and spec.origin.endswith(".py") else None
        except (ImportError, ValueError):
            src = None
    if src is not None:
        try:
            t = ast.parse(src.read_text(), str(src))
            names = set()
            for n in t.body:
                if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    names.add(n.name)
                elif isinstance(n, (ast.Assign, ast.AnnAssign)):
                    for tg in (n.targets if isinstance(n, ast.Assign) else [n.target]):
                        names |= {x.id for x in ast.walk(tg) if isinstance(x, ast.Name)}
                elif isinstance(n, (ast.Import, ast.ImportFrom)):
                    names |= {a.asname or a.name.split(".")[0] for a in n.names}
        except (SyntaxError, OSError, UnicodeDecodeError):
            names = None
    _module_names[dotted] = names
    return names


def _imports(nodes):
    out = {}
    for n in nodes:
        if isinstance(n, ast.Import):
            for a in n.names:
                out[a.asname or a.name.split(".")[0]] = ("import", a.asname and a.name or a.name.split(".")[0])
        elif isinstance(n, ast.ImportFrom) and n.module:
            for a in n.names:
                out[a.asname or a.name] = ("import", f"{n.module}.{a.name}")
    return out


def _own_nodes(f):
    """Nodes of function f, not of functions or classes nested in it."""
    stack, out = list(ast.iter_child_nodes(f)), []
    while stack:
        n = stack.pop()
        out.append(n)
        if not isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)):
            stack.extend(ast.iter_child_nodes(n))
    return out


def el01(t, path):
    top = _imports(t.body)
    fixture = lambda n: any("fixture" in ast.unparse(d) for d in getattr(n, "decorator_list", []))
    top.update({n.name: ("def", n.name) for n in t.body
                if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and not fixture(n)})   # pytest fixtures: no
    base = path.parent
    for f in ast.walk(t):
        if not isinstance(f, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        own = _own_nodes(f)
        if any(isinstance(n, (ast.Global, ast.Nonlocal)) for n in own):
            continue
        attrs = {}
        for n in own:
            if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name):
                attrs.setdefault(n.value.id, set()).add(n.attr)
        calls = {n.func.id for n in own if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}
        for n in own:
            if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store) and top.get(n.id, ("",))[0] == "import":
                names = module_names(top[n.id][1], base)
                used = attrs.get(n.id, set())
                hit = sorted(used & names) if names is not None else []
                if hit:
                    yield n.lineno, (f"'{n.id}' is assigned in {f.name}() and also used there as the imported "
                                     f"{top[n.id][1]} (.{hit[0]}): the import is not visible anywhere in this function")
            elif isinstance(n, (ast.Import, ast.ImportFrom)):
                for k, (_, what) in _imports([n]).items():
                    if k in top and top[k][1] != what and (k in calls or k in attrs):
                        yield n.lineno, (f"local import of {what} as '{k}' in {f.name}() hides the module-level "
                                         f"{top[k][0]} {top[k][1]}, which this function also uses")


def el02(t, path):
    for n in ast.walk(t):
        if not isinstance(n, ast.ExceptHandler):
            continue
        broad = n.type is None or (isinstance(n.type, ast.Name) and n.type.id in ("Exception", "BaseException"))
        if not broad:
            continue
        quiet = all(isinstance(s, (ast.Pass, ast.Continue)) or (isinstance(s, ast.Return) and s.value is None)
                    or (isinstance(s, ast.Expr) and isinstance(s.value, ast.Call)
                        and getattr(s.value.func, "id", "") == "print"
                        and not (n.name and any(isinstance(x, ast.Name) and x.id == n.name
                                                for x in ast.walk(s.value))))   # printing the error reports it
                    or (isinstance(s, ast.Expr) and isinstance(s.value, ast.Constant))
                    for s in n.body)
        if quiet:
            yield n.lineno, "a broad except that only passes, continues, returns None or prints: the failure disappears"


def _call_name(c):
    f = c.func
    return f.attr if isinstance(f, ast.Attribute) else getattr(f, "id", "")


def _lib_aliases(t):
    """Names bound to pyfixest / linearmodels / statsmodels (modules or their functions), anywhere in the file."""
    mods, funcs = set(), set()
    for n in ast.walk(t):
        if isinstance(n, ast.Import):
            for a in n.names:
                if a.name.split(".")[0] in ESTIMATOR_LIBS:
                    mods.add(a.asname or a.name.split(".")[0])
        elif isinstance(n, ast.ImportFrom) and n.module and n.module.split(".")[0] in ESTIMATOR_LIBS:
            for a in n.names:
                (mods if a.name[:1].islower() and a.name in ("api", "formula") else funcs).add(a.asname or a.name)
    return mods, funcs


def el03(t, path):
    mods, funcs = _lib_aliases(t)
    for n in ast.walk(t):
        if not isinstance(n, ast.Call):
            continue
        f, name = n.func, _call_name(n)
        lib = (isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) and f.value.id in mods) or \
              (isinstance(f, ast.Name) and f.id in funcs)
        kws = {k.arg for k in n.keywords}
        if None in kws:            # **kwargs: the caller decides
            continue
        if lib and name in REG_FUNCS and not kws & ({"vcov", "cluster"} if name in ("did2s", "lpdid") else {"vcov"}):
            yield n.lineno, f"{name}() without vcov=: iid errors by default"
        if name == "fit" and isinstance(f, ast.Attribute) and isinstance(f.value, ast.Call) \
                and _call_name(f.value) in ("OLS", "PanelOLS", "IV2SLS", "WLS", "GLM", "RandomEffects", "ols") \
                and "cov_type" not in kws:
            yield n.lineno, f"{_call_name(f.value)}(...).fit() without cov_type="


def el04(t, path):
    for n in ast.walk(t):
        if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Add):
            for side in (n.left, n.right):
                if isinstance(side, ast.Call) and _call_name(side) == "astype" and side.args \
                        and getattr(side.args[0], "id", getattr(side.args[0], "value", None)) in ("str", "string"):
                    yield n.lineno, "key built with .astype(str) + ...: NaN handling differs between pandas 2 and 3"
                    break


def _chain(c):
    """Method names of a call chain, innermost first: df.join(...).group_by(...).first() -> [join, group_by, first]."""
    out = []
    while isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute):
        out.append((c.func.attr, c))
        c = c.func.value
    return out[::-1]


def el05(t, path):
    seen = set()
    for n in ast.walk(t):
        if not isinstance(n, ast.Call) or id(n) in seen:
            continue
        ch = _chain(n)
        seen |= {id(c) for _, c in ch}
        unordered = False
        for name, c in ch:
            if name in UNORDERED:
                unordered = True
            elif name in ("sort", "sort_values", "sort_index", "sort_by"):
                unordered = False
            elif name in ORDER_DEP and unordered:
                if name in ("unique", "drop_duplicates"):
                    kw = {k.arg: k.value for k in c.keywords}
                    keep = kw.get("keep")
                    if name == "unique" and not c.args and keep is None:
                        continue      # unique() without keep: any order is fine when whole rows are compared
                    if isinstance(keep, ast.Constant) and keep.value in ("any", "none", False):
                        continue
                yield c.lineno, f".{name}() after a join/group_by in the same chain with no sort between"
                break


def el06(t, path):
    def meth(x):
        return isinstance(x, ast.Attribute) and x.attr in FRAME_METHODS and isinstance(x.value, ast.Name) \
            and x.value.id not in ("np", "pl", "pd", "math", "S", "self", "cls", "os", "sys", "re")
    for n in ast.walk(t):
        if isinstance(n, ast.Compare) and len(n.ops) == 1 and isinstance(n.ops[0], (ast.Eq, ast.NotEq, ast.Lt,
                                                                                         ast.LtE, ast.Gt, ast.GtE)):
            for a, b in ((n.left, n.comparators[0]), (n.comparators[0], n.left)):
                if meth(a) and isinstance(b, (ast.Constant, ast.UnaryOp, ast.List, ast.Tuple)):
                    yield n.lineno, (f"{a.value.id}.{a.attr} {type(n.ops[0]).__name__} a value: `{a.attr}` is a "
                                     f"DataFrame method, so this compares the method, not the column; use "
                                     f"{a.value.id}[\"{a.attr}\"]")
                    break


def el07(t, path):
    for c in ast.walk(t):
        if isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute) and isinstance(c.func.value, ast.Name) \
                and c.func.value.id in ("np", "numpy") and c.func.attr in ("fmin", "fmax", "nanmin", "nanmax"):
            yield c.lineno, f"np.{c.func.attr} skips missing values: a failed run disappears; test the missing pattern first"


CHECKS = {"EL01": el01, "EL02": el02, "EL03": el03, "EL04": el04, "EL05": el05, "EL06": el06, "EL07": el07}


def lint_file(path):
    path = Path(path)
    try:
        src = path.read_text()
        t = ast.parse(src, str(path))
    except (SyntaxError, UnicodeDecodeError) as e:
        return [(str(path), getattr(e, "lineno", 0) or 0, "EL00", f"cannot parse: {e}")]
    lines = src.splitlines()
    out = []
    for code, fn in CHECKS.items():
        for line, msg in fn(t, path):
            here = lines[line - 1] if 0 < line <= len(lines) else ""
            if re.search(rf"#\s*econ-lint:\s*ok\b[^#]*\b{code}\b", here) or \
                    (code == "EL02" and re.search(r"#\s*noqa:\s*(BLE001|S110)\b.*\(.+\)", here)):
                continue      # a suppression that states its reason
            out.append((str(path), line, code, msg))
    return sorted(set(out), key=lambda r: (r[0], r[1], r[2]))


def files(args):
    for a in args or ["."]:
        p = Path(a)
        if p.is_dir():
            yield from (q for q in sorted(p.rglob("*.py"))
                        if not any(part.startswith(".") or part in ("__pycache__", "venv", "env") for part in q.parts))
        elif p.suffix == ".py":
            yield p


def main(argv):
    if "--list" in argv:
        print("\n".join(f"{k}  {v}" for k, v in RULES.items()))
        return 0
    hits = [h for f in files([a for a in argv if not a.startswith("--")]) for h in lint_file(f)]
    strict = "--strict" in argv
    for f, line, code, msg in hits:
        print(f"{f}:{line}: {code} [{SEVERITY[code]}] {msg}")
    errs = [h for h in hits if strict or SEVERITY.get(h[2]) == "error"]
    print(f"econ_lint: {len(errs)} error(s), {len(hits) - len(errs)} warning(s)" + (
        " (" + ", ".join(f"{c} {sum(h[2] == c for h in hits)}" for c in CHECKS if any(h[2] == c for h in hits)) + ")"
        if hits else ""))
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

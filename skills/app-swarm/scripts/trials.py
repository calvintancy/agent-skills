#!/usr/bin/env python3
"""Plan seeded app journeys and check JSONL reports from an app runner."""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys

MAX_CASES = 10_000
MAX_FILE = 16 * 1024 * 1024
MAX_ROW = 64 * 1024


def bounded_lines(path):
    total = 0
    with path.open('rb') as stream:
        for number in range(1, MAX_CASES + 2):
            raw = stream.readline(MAX_ROW + 1)
            if not raw:
                return
            total += len(raw)
            if number > MAX_CASES or len(raw) > MAX_ROW or total > MAX_FILE:
                raise ValueError(f'{path} exceeds the batch or size limit. Split the input.')
            yield number, raw.decode('utf-8')


def unique_fields(pairs):
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError("duplicate field")
    return fields


def invalid_number(value):
    raise ValueError(f"invalid JSON number {value}")


def label(value):
    return isinstance(value, str) and bool(value.strip())


def rows(path):
    seen = set()
    for number, line in bounded_lines(path):
        where = f"{path} line {number}"
        try:
            row = json.loads(line, object_pairs_hook=unique_fields,
                             parse_constant=invalid_number)
        except ValueError as exc:
            raise ValueError(f"{where}: {exc}") from exc
        seed = row.get("seed") if isinstance(row, dict) else None
        if type(seed) is not int or not 0 <= seed < 2**32:
            raise ValueError(f"{where}: expected an unsigned 32-bit seed")
        if seed in seen or not label(row.get("flow")):
            raise ValueError(f"{where}: repeated seed {seed} or missing flow")
        seen.add(seed)
        yield seed, row


def plan(args):
    if args.count > MAX_CASES:
        raise ValueError("Split plans into batches of at most 10,000 cases")
    if args.start < 0 or args.start + args.count > 2**32 or args.count < len(args.flow):
        raise ValueError("Allow at least one unsigned 32-bit seed per flow")
    if len(set(args.flow)) != len(args.flow) or not all(map(label, args.flow)):
        raise ValueError("Flow names must be distinct and nonempty")
    if any(len(json.dumps(flow)) > 512 for flow in args.flow):
        raise ValueError("Use short flow names, with at most 512 encoded characters")
    with args.plan.open("x", encoding="utf-8") as output:
        for i in range(args.count):
            case = {"seed": args.start + i, "flow": args.flow[i % len(args.flow)]}
            print(json.dumps(case), file=output)
    return 0


def read_results(path, build, cases):
    if not label(build):
        raise ValueError("Provide a nonempty build label")
    results = {}
    for seed, row in rows(path):
        if cases.get(seed) != row["flow"] or row.get("build") != build:
            raise ValueError(f"{path}: unplanned seed, wrong flow or wrong build at {seed}")
        status = row.get("status")
        if status not in ("pass", "fail", "crash", "timeout", "blocked"):
            raise ValueError(f"{path}: unknown status for seed {seed}")
        if status != "pass" and not label(row.get("replay")):
            raise ValueError(f"{path}: missing replay for seed {seed}")
        results[seed] = status
    missing = sorted(cases.keys() - results.keys())
    summary = {"build": build, "counts": Counter(results.values()),
               "missing": len(missing), "first_missing": missing[:20]}
    return results, summary


def check(args):
    if (args.baseline is None) != (args.baseline_build is None):
        raise ValueError("Supply --baseline and --baseline-build together")
    if args.baseline_build == args.build:
        raise ValueError("Give the two builds distinct labels")
    cases = {seed: row["flow"] for seed, row in rows(args.plan)}
    if not cases:
        raise ValueError("Plan must contain at least one case")
    current, summary = read_results(args.results, args.build, cases)
    report = {"planned": len(cases), "current": summary}
    failed = summary["counts"]["pass"] != len(cases)
    if args.baseline is not None:
        before, report["baseline"] = read_results(args.baseline, args.baseline_build, cases)
        failed |= len(before) != len(cases)
        changes = {}
        for seed in cases:
            old, new = before.get(seed, "missing"), current.get(seed, "missing")
            if old != new:
                group = changes.setdefault(f"{old}->{new}", {"count": 0, "first_seeds": []})
                group["count"] += 1
                if group["count"] <= 20:
                    group["first_seeds"].append(seed)
        report["changes"] = changes
    print(json.dumps(report, sort_keys=True))
    return int(failed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    make = commands.add_parser("plan", help="write a new plan without overwriting files")
    make.add_argument("plan", type=Path)
    make.add_argument("--flow", action="append", required=True, help="repeat for each flow")
    make.add_argument("--count", type=int, required=True, help="total cases across all flows")
    make.add_argument("--start", type=int, default=1)
    verify = commands.add_parser("check", help="verify results and optionally compare builds")
    verify.add_argument("plan", type=Path)
    verify.add_argument("results", type=Path)
    verify.add_argument("--build", required=True)
    verify.add_argument("--baseline", type=Path)
    verify.add_argument("--baseline-build")
    args = parser.parse_args()
    try:
        return plan(args) if args.action == "plan" else check(args)
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())

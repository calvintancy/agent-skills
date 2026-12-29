#!/usr/bin/env python3
"""Create seed plans and verify one game build's JSONL run accounting."""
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


def unique_fields(items):
    record = dict(items)
    if len(record) != len(items):
        raise ValueError("Duplicate JSON field")
    return record


def parse(file):
    for line, text in bounded_lines(file):
        try:
            item = json.loads(text, object_pairs_hook=unique_fields)
        except ValueError as exc:
            raise ValueError(f"{file} line {line} invalid JSON") from exc
        seed = item.get("seed") if isinstance(item, dict) else None
        if type(seed) is not int or not 0 <= seed < 2**32:
            raise ValueError(f"{file} line {line} needs an unsigned 32-bit seed")
        yield item


def plan(args):
    if args.count > MAX_CASES:
        raise ValueError("Split plans into batches of at most 10,000 cases")
    if args.count < 1 or args.start < 0 or args.start + args.count > 2**32:
        raise ValueError("Use a positive number of unsigned 32-bit seeds")
    with args.plan.open("x", encoding="utf-8") as file:
        for seed in range(args.start, args.start + args.count):
            print(json.dumps({"seed": seed}), file=file)
    return 0


def check(args):
    expected = [item["seed"] for item in parse(args.plan)]
    remaining = set(expected)
    if not expected or len(remaining) != len(expected):
        raise ValueError("Plan must be nonempty and unique")
    counts = Counter()
    for item in parse(args.results):
        seed, status = item["seed"], item.get("status")
        if seed not in remaining:
            raise ValueError(f"Unplanned or duplicate seed {seed}")
        if status not in ("pass", "fail", "timeout", "crash"):
            raise ValueError(f"Unknown status for seed {seed}")
        replay = item.get("replay")
        if status != "pass" and (not isinstance(replay, str) or not replay.strip()):
            raise ValueError(f"Missing replay for seed {seed}")
        remaining.remove(seed)
        counts[status] += 1
    print(json.dumps({"planned": len(expected), "counts": dict(counts),
                      "missing": len(remaining), "first_missing": sorted(remaining)[:20]}))
    return int(counts["pass"] != len(expected))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    make = actions.add_parser("plan")
    make.add_argument("plan", type=Path)
    make.add_argument("--count", type=int, required=True)
    make.add_argument("--start", type=int, default=1)
    verify = actions.add_parser("check")
    verify.add_argument("plan", type=Path)
    verify.add_argument("results", type=Path)
    args = parser.parse_args()
    try:
        return plan(args) if args.action == "plan" else check(args)
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())

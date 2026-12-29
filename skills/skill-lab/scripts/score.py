#!/usr/bin/env python3
"""Assign blind IDs and summarize matched full, lean and control trials."""
import argparse
import csv
import json
import math
from pathlib import Path
import secrets
from statistics import median
import sys

CONDITIONS = ('full', 'lean', 'control')
KEY = ['id', 'task', 'repeat', 'condition']
GRADES = ['id', 'status', 'score', 'seconds', 'tokens']


def load(path, fields):
    if not path.is_file() or path.stat().st_size > 2_000_000:
        raise ValueError('Use a regular CSV up to 2 MB')
    data = {}
    with path.open(encoding='utf-8-sig', newline='') as stream:
        rows = csv.DictReader(stream)
        if rows.fieldnames != fields:
            raise ValueError('Expected ' + ','.join(fields))
        for row in rows:
            key = row['id']
            if None in row or None in row.values() or not key.strip() or key in data:
                raise ValueError(f'Invalid or duplicate row at line {rows.line_num}')
            data[key] = row
    return data


def plan(args):
    tasks = [s.strip() for s in args.task]
    if not all(tasks) or len(set(tasks)) != len(tasks) or max(map(len, tasks)) > 100:
        raise ValueError('Use distinct task names up to 100 characters')
    if args.repeats < 1 or len(tasks) * args.repeats > 100:
        raise ValueError('Plan 1 to 100 matched sets at a time')
    rng = secrets.SystemRandom()
    with args.key.open('x', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(KEY)
        for i in range(1, args.repeats + 1):
            for task in rng.sample(tasks, len(tasks)):
                for condition in rng.sample(CONDITIONS, 3):
                    writer.writerow([secrets.token_hex(8), task, i, condition])
    return 0


def number(s, integer=False):
    n = int(s) if integer else float(s)
    if n < 0 or not math.isfinite(n):
        raise ValueError('Expected a finite nonnegative measurement')
    return n


def score(args):
    key, grades = load(args.key, KEY), load(args.grades, GRADES)
    if not key or len(key) > 300 or grades.keys() - key.keys():
        raise ValueError('Invalid assignment key or unplanned grade')
    groups = {}
    for ident, row in key.items():
        slot = (row['task'], int(row['repeat']))
        group = groups.setdefault(slot, {})
        condition = row['condition']
        if not slot[0].strip() or slot[1] < 1 or condition not in CONDITIONS or condition in group:
            raise ValueError('Invalid or repeated assignment')
        group[condition] = ident
    if any(len(g) != 3 for g in groups.values()):
        raise ValueError('Each task and repeat needs all three conditions')
    costs = {c: {'seconds': [], 'tokens': []} for c in CONDITIONS}
    scores, blocked, failures = {}, [], []
    for ident, row in grades.items():
        condition = key[ident]['condition']
        for name, values in costs[condition].items():
            if row[name]:
                values.append(number(row[name], name == 'tokens'))
        if row['status'] == 'blocked' and not row['score']:
            blocked.append(ident)
            continue
        if row['status'] not in ('pass', 'fail') or number(row['score']) > 10:
            raise ValueError(f'Invalid grade for {ident}')
        if row['status'] == 'fail':
            failures.append(ident)
        scores[ident] = float(row['score'])
    pairs = []
    for (task, repeat), group in groups.items():
        if all(i in scores for i in group.values()):
            pairs.append(dict(task=task, repeat=repeat, **{c: scores[i] for c,i in group.items()}))
    delta = {c: median(r[c] - r['control'] for r in pairs) for c in ('full','lean')} if pairs else None
    totals = {c: {k: dict(n=len(v), total=sum(v) if v else None)
                  for k,v in fields.items()} for c,fields in costs.items()}
    print(json.dumps(dict(planned_sets=len(groups), complete_sets=len(pairs), pairs=pairs,
                          median_delta_vs_control=delta, recorded_costs=totals,
                          missing=sorted(key.keys()-grades.keys()), blocked=blocked,
                          failed=failures), allow_nan=False))
    return int(len(pairs) != len(groups))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cmd = parser.add_subparsers(dest='mode',required=True)
    make = cmd.add_parser('plan')
    make.add_argument('key',type=Path)
    make.add_argument('--task',action='append',required=True)
    make.add_argument('--repeats',type=int,default=1)
    read = cmd.add_parser('score')
    read.add_argument('key',type=Path)
    read.add_argument('grades',type=Path)
    args = parser.parse_args()
    return plan(args) if args.mode == 'plan' else score(args)


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError,ValueError,OverflowError,csv.Error) as exc:
        print(exc,file=sys.stderr)
        sys.exit(2)

#!/usr/bin/env python3
"""Compare mutation test reports for a fixed plan, with unresolved cases visible."""
import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import sys

SCORED = {'killed', 'survived', 'uncovered'}
EXCLUDED = {'invalid', 'equivalent'}
UNRESOLVED = {'timeout', 'flaky', 'blocked'}


def bounded(path):
    if not path.is_file() or path.stat().st_size > 8 * 1024**2:
        raise ValueError(f'Expected a regular file up to 8 MiB: {path}')
    return path.open(encoding='utf-8-sig', newline='')


def read(path, plan):
    results = {}
    with bounded(path) as stream:
        rows = csv.reader(stream)
        if next(rows, None) != ['id', 'status', 'evidence']:
            raise ValueError('Expected id,status,evidence')
        for row in rows:
            ident, status, evidence = (s.strip() for s in row)
            if ident not in plan or ident in results:
                raise ValueError(f'Unplanned or repeated mutation {ident}')
            if status not in SCORED | EXCLUDED | UNRESOLVED or not evidence:
                raise ValueError(f'Missing evidence or invalid status for {ident}')
            results[ident] = status
    return {k:results.get(k,'missing') for k in sorted(plan)}


def summary(results):
    counts = Counter(results.values())
    total = sum(counts[k] for k in SCORED)
    return dict(counts=counts, scored=total, detected=counts['killed'],
                detection_rate=counts['killed']/total if total else None,
                missed=[k for k,v in results.items() if v in {'uncovered','survived'}],
                unresolved=[k for k,v in results.items() if v in UNRESOLVED or v=='missing'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plan',type=Path)
    parser.add_argument('before',type=Path)
    parser.add_argument('--after',type=Path)
    args = parser.parse_args()
    plan = set()
    with bounded(args.plan) as stream:
        for raw in stream:
            ident = raw.strip()
            if not ident or ident in plan or len(plan)>=10000 or len(ident)>256:
                raise ValueError('Use up to 10000 unique, short, nonempty mutation IDs')
            plan.add(ident)
    if not plan:
        raise ValueError('Empty mutation plan')
    before = read(args.before, plan)
    out = dict(planned=len(plan),before=summary(before))
    incomplete = bool(out['before']['unresolved'])
    if args.after:
        after = read(args.after, plan)
        out['after'] = summary(after)
        common = [k for k in before if before[k] in SCORED and after[k] in SCORED]
        out['paired'] = dict(scored=len(common),
            newly_detected=[k for k in common if before[k]!='killed' and after[k]=='killed'],
            regressions=[k for k in common if before[k]=='killed' and after[k]!='killed'],
            changed_eligibility=[k for k in before if (before[k] in SCORED)!=(after[k] in SCORED)])
        incomplete |= bool(out['after']['unresolved'] or out['paired']['changed_eligibility'])
    print(json.dumps(out))
    return int(incomplete)


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError,OSError,csv.Error) as exc:
        print(exc,file=sys.stderr)
        sys.exit(2)

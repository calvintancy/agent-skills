#!/usr/bin/env python3
"""Reconcile keyed reference and candidate numerical results against fixed tolerances."""
import argparse
import csv
from decimal import Decimal, InvalidOperation, localcontext
import json
from pathlib import Path
import sys


def parse(s):
    n = Decimal(s)
    if not n.is_finite() or len(n.as_tuple().digits) > 64 or abs(n.as_tuple().exponent)>400:
        raise ValueError('Expected a finite decimal within the supported precision and range')
    return n


def read(path, target=False):
    if not path.is_file() or path.stat().st_size>8*1024**2:
        raise ValueError('Expected CSV up to 8 MiB')
    result = {}
    fields = ['claim','metric','value'] + (['atol','rtol'] if target else [])
    with path.open(encoding='utf-8-sig',newline='') as stream:
        rows = csv.reader(stream)
        if next(rows,None)!=fields:
            raise ValueError('Expected '+','.join(fields))
        for row in rows:
            if len(row)!=len(fields) or len(result)>=10000:
                raise ValueError(f'Wrong row width or over 10000 rows at line {rows.line_num}')
            key = tuple(x.strip() for x in row[:2])
            if not all(key) or key in result:
                raise ValueError(f'Duplicate or empty key at line {rows.line_num}')
            result[key] = tuple(parse(x) for x in row[2:])
            if target and min(result[key][1:])<0:
                raise ValueError('Tolerances must be nonnegative')
    if target and not result:
        raise ValueError('Empty target')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target',type=Path)
    parser.add_argument('candidate',type=Path)
    args = parser.parse_args()
    ref, observed = read(args.target,True), read(args.candidate)
    missing = sorted(ref.keys()-observed.keys())
    extra = sorted(observed.keys()-ref.keys())
    mismatches = []
    with localcontext() as context:
        context.prec = 1000
        for key,(x,atol,rtol) in ref.items():
            if key not in observed:
                continue
            y = observed[key][0]
            limit = max(atol,rtol*abs(x))
            if abs(y-x)>limit:
                mismatches.append(dict(key=key,target=str(x),candidate=str(y),
                                       difference=str(y-x),allowed=str(limit)))
    print(json.dumps(dict(expected=len(ref), matched=len(ref)-len(missing)-len(mismatches),
                          missing=missing, unexpected=extra, mismatches=mismatches)))
    return int(bool(missing or extra or mismatches))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError,ValueError,InvalidOperation,csv.Error) as exc:
        print(exc,file=sys.stderr)
        sys.exit(2)

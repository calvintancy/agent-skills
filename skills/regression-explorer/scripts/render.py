#!/usr/bin/env python3
"""Turn long-format regression results into a single offline interactive HTML file."""
import argparse
import base64
import csv
import gzip
import json
import math
from collections import defaultdict
from itertools import groupby
from pathlib import Path

ASSET = Path(__file__).resolve().parents[1]/'assets'/'explorer.html'
REQUIRED = {'x','outcome','method','estimate','se','lo','hi'}
FIELDS = ('se','lo','hi','p','p_adj','p_family')


def check(ok,message):
    if not ok:
        raise ValueError(message)


def number(value):
    if value is None or not value.strip():
        return None
    v=float(value)
    check(math.isfinite(v),f"Nonfinite number {value!r}")
    return v


def block_key(row):
    return tuple(row.get(k,'') for k in ('collection','group','model'))


def encode(rows):
    levels={k:{} for k in ('x','period','sample','outcome','method')}
    effects,meta,families={},{},{}
    fields=set()
    n=0
    for r in rows:
        n+=1
        keys=[]
        for k,lookup in levels.items():
            label=r.get(k,'') or {'period':'Full period','sample':'Sample'}.get(k)
            check(label and label.strip(),f"Missing {k} in record {n}")
            keys.append(lookup.setdefault(label,len(lookup)))
        x,w,s,y,m=keys
        tag=[r.get('unit',''),r.get('note','')]
        check(meta.setdefault(x,tag)==tag,'Inconsistent units or notes for '+r['x'])
        f=r.get('method_group','') or 'Standard errors'
        check(families.setdefault(m,f)==f,'Inconsistent method groups for '+r['method'])
        effect=number(r['estimate'])
        sd=number(r.get('sd'))
        check(sd is None or sd>0,'Supply a positive SD or leave it blank')
        sizes=[r.get(k,'') or '' for k in ('n','zones','dates')]
        for size in sizes:
            check(not size or (size.isdigit() and int(size)>0),f"Invalid sample size {size}")
        key=f'{x}.{w}.{s}.{y}'
        if key not in effects:
            effects[key]=[effect,sd,*sizes,{}]
        cell=effects[key]
        check(cell[:5]==[effect,sd,*sizes],f"SE methods have different estimates or samples at {key}. Split the models.")
        check(m not in cell[5],f"Duplicate result for {key} and {r['method']}")
        status=r.get('status','').strip()
        if status not in ('','ok'):
            check(not any(r.get(k,'') for k in FIELDS),'Unavailable inference must leave SE, bounds and probabilities blank')
            cell[5][m]=status
            continue
        vals=[number(r.get(k)) for k in FIELDS]
        se,lo,hi=vals[:3]
        check(None not in (effect,se,lo,hi) and se>=0 and lo<=hi,'Invalid or incomplete inference for '+key)
        for j,p in enumerate(vals[3:]):
            if p is not None:
                check(0<=p<=1,f"Invalid probability {p}")
                fields.add(3+j)
        cell[5][m]=vals
    for cell in effects.values():
        cell[-1]=[cell[-1].get(m) for m in range(len(families))]
    data={k:list(v) for k,v in levels.items()}
    data.update(meta=list(meta.values()),families=list(families.values()),effects=effects,
                stats=sorted(fields),canScale=any(v[0] is not None for v in effects.values()) and
                all(v[1] is not None or v[0] is None for v in effects.values()))
    raw=json.dumps(data,ensure_ascii=False,allow_nan=False,separators=(',',':')).encode()
    blob=base64.b64encode(gzip.compress(raw,compresslevel=4,mtime=0)).decode('ascii')
    return blob,n


def build(args):
    check(args.input.resolve()!=args.output.resolve(),'Input and output must differ')
    check(args.output.suffix.lower()=='.html','Output must be an HTML file')
    op=gzip.open if args.input.suffix=='.gz' else open
    blocks={}
    count=0
    with op(args.input,'rt',encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f)
        header=reader.fieldnames or []
        check(len(set(header))==len(header),'Duplicate CSV headers')
        check(REQUIRED.issubset(header),f"Missing columns {sorted(REQUIRED-set(header))}")
        if args.stream:
            groups=groupby(reader,block_key)
        else:
            pending=defaultdict(list)
            for row in reader:
                pending[block_key(row)].append(row)
            groups=pending.items()
        for key,records in groups:
            check(key not in blocks,'Keep each collection/group/model together under --stream')
            blob,num=encode(records)
            blocks[key]=blob
            count+=num
    check(count>0,'No results to render')
    options={k:v for k,v in vars(args).items() if k not in ('input','output','stream')}
    options['index']=list(blocks)
    options['blocks']=list(blocks.values())
    template=ASSET.read_text(encoding='utf-8')
    check(template.count('REGRESSION_DATA')==1,'Invalid regression template')
    safe=json.dumps(options,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    result=template.replace('REGRESSION_DATA',safe)
    tmp=args.output.with_suffix('.html.partial')
    tmp.write_text(result,encoding='utf-8')
    tmp.replace(args.output)
    print(f"{count:,} rows · {len(blocks)} groups · {args.output}")


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('input',type=Path)
    cli.add_argument('output',type=Path)
    cli.add_argument('--title',default='Regression estimates')
    cli.add_argument('--subtitle',default='')
    cli.add_argument('--note',default='')
    cli.add_argument('--suffix',default='')
    cli.add_argument('--primary',default='')
    cli.add_argument('--x',default='')
    cli.add_argument('--confidence',default='95%')
    cli.add_argument('--adjustment',default='Adjusted p')
    cli.add_argument('--family',default='Family p')
    cli.add_argument('--scale-label',default='Per SD')
    cli.add_argument('--start',choices=['methods','exposures'],default='methods')
    cli.add_argument('--stream',action='store_true')
    build(cli.parse_args())

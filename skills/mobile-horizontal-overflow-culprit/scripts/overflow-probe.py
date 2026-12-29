#!/usr/bin/env python3
"""Print what widens a page beyond the viewport. Usage: overflow-probe.py <url> [viewport_width=390]

Needs the playwright Python package with Chromium installed (python3 -m playwright install chromium)."""
import sys
from playwright.sync_api import sync_playwright

url = sys.argv[1]
w = int(sys.argv[2]) if len(sys.argv) > 2 else 390
JS = r'''(w) => {
  const rect = e => e.getBoundingClientRect();
  const label = e => `${e.tagName.toLowerCase()}${e.id ? '#' + e.id : ''}.${[...e.classList].join('.')}`;
  const wide = [...document.querySelectorAll('body *')]
    .filter(e => rect(e).right > w + 1 && !e.closest('table'))
    .slice(0, 25)
    .map(e => { const r = rect(e), cs = getComputedStyle(e);
      return `${label(e)} right=${Math.round(r.right)} width=${Math.round(r.width)} overflow-x=${cs.overflowX} white-space=${cs.whiteSpace} :: ${(e.textContent || '').trim().slice(0, 50)}`; });
  const chains = [...document.querySelectorAll('table')].filter(t => rect(t).right > w + 1).slice(0, 3).map(t => {
    const out = []; let a = t;
    while (a && a !== document.body) { const r = rect(a), cs = getComputedStyle(a);
      out.push(`  ${label(a)} width=${Math.round(r.width)} right=${Math.round(r.right)} overflow-x=${cs.overflowX} min-width=${cs.minWidth} display=${cs.display}`); a = a.parentElement; }
    return out.join('\n'); });
  return { sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, wide, chains };
}'''
with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page(viewport={'width': w, 'height': 800})
    page.goto(url, wait_until='networkidle')
    r = page.evaluate(JS, w)
    print(f"scrollWidth={r['sw']} clientWidth={r['cw']} -> {'OVERFLOWS' if r['sw'] > r['cw'] else 'fits'}")
    print('\nElements past the right edge (table descendants excluded):')
    print('\n'.join(r['wide']) or '  none')
    for i, c in enumerate(r['chains']):
        print(f"\nWide table #{i + 1} ancestor chain (a wrapper with overflow-x:auto whose right edge fits means the table is NOT the culprit):")
        print(c)
    b.close()

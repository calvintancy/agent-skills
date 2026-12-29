#!/usr/bin/env python3
"""Build an offline switcher for two to five trusted, standalone HTML prototypes."""
import argparse
import json
from pathlib import Path
import sys

PAGE = """<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data: blob:; font-src data:; media-src data:; frame-src about:; base-uri 'none'; form-action 'none'">
<title>Design Swarm · Compare directions</title>
<style>
*{box-sizing:border-box}
body{margin:0;color:#f7fafc;background:#14191e;font:14px/1.45 system-ui,sans-serif;height:100vh;height:100dvh;display:flex;flex-direction:column}
header,nav,.tools,.identity{display:flex;align-items:center;gap:8px}
header{padding:14px 20px;gap:16px;flex-wrap:wrap}
.identity{margin-right:auto;gap:12px}
strong{letter-spacing:-.02em;font-size:16px}
#status{color:#bfcbd4;font-size:13px;font-variant-numeric:tabular-nums}
nav{overflow:auto;padding:3px;max-width:100%}
button,select{font:inherit;color:inherit;cursor:pointer;background:#242c33;border:1px solid #47525d;border-radius:6px;padding:8px 12px;white-space:nowrap;min-height:38px}
button:hover,select:hover{background:#34424d}
button[aria-pressed="true"]{background:#b5f0d1;border-color:#b5f0d1;color:#0d3228;font-weight:650}
:focus-visible{outline:2px solid #ffd17e;outline-offset:2px}
main{display:flex;justify-content:center;min-height:0;flex:1;background:#d8dfe5}
iframe{width:100%;height:100%;display:block;background:white;border:none}
footer{display:flex;justify-content:space-between;align-items:center;padding:7px 20px;color:#c0cbd3;gap:12px;font-size:12px}
@media(max-width:760px){header{padding:10px 12px;gap:8px}.identity{width:100%}nav{order:3;width:100%}footer{padding:6px 12px}button,select{padding:6px 10px}}
</style></head><body>
<header>
<div class="identity"><strong>Design Swarm</strong><span id="status" aria-live="polite"></span></div>
<nav aria-label="Designs"></nav>
<div class="tools"><select aria-label="Preview width"><option value="0">Full width</option>
<option value="768">Tablet · 768</option><option value="390">Phone · 390</option></select>
<button id="reset">Reset</button></div>
</header>
<main><iframe sandbox="allow-scripts" referrerpolicy="no-referrer" title="Design preview"></iframe></main>
<footer><span>Switching resets the preview. Use arrow keys on the design buttons.</span><span id="size"></span></footer>
<script>
const variants = __VARIANTS__;
const nav = document.querySelector("nav");
const frame = document.querySelector("iframe");
const width = document.querySelector("select");
let current = 0;
function render(i) {
  current = i;
  const [name,html] = variants[i];
  document.getElementById("status").textContent = (i+1)+" / "+variants.length+" · "+name;
  Array.from(nav.children).forEach((button,j) => button.setAttribute("aria-pressed",String(i===j)));
  frame.title = "Preview of "+name;
  frame.srcdoc = html;
}
variants.forEach(([name],i)=>{
  const button=document.createElement("button");
  button.textContent=name;
  button.addEventListener("click",()=>render(i));
  button.addEventListener("keydown",e=>{
    if(!["ArrowRight","ArrowLeft","Home","End"].includes(e.key)) return;
    e.preventDefault();
    const n=variants.length;
    const j=e.key==="Home"?0:e.key==="End"?n-1:(i+(e.key==="ArrowLeft"?-1:1)+n)%n;
    nav.children[j].focus();
    render(j);
  });
  nav.append(button);
});
width.onchange=()=>{frame.style.maxWidth=+width.value?width.value+"px":"100%"};
document.getElementById("reset").onclick=()=>render(current);
new ResizeObserver(()=>{document.getElementById("size").textContent=frame.clientWidth+" × "+frame.clientHeight}).observe(frame);
render(0);
</script></body></html>
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    parser.add_argument('--option',nargs=2,metavar=('NAME','HTML'),action='append',required=True)
    args = parser.parse_args()
    if not 2 <= len(args.option) <= 5:
        parser.error('Choose two to five prototypes')
    choices, names, sources = [], set(), set()
    total = 0
    for name, filename in args.option:
        name = name.strip()
        p = Path(filename).resolve(strict=True)
        if not name or len(name)>40 or name.casefold() in names or p in sources:
            raise ValueError('Use distinct files and nonempty names up to 40 characters')
        if not p.is_file() or p.suffix.lower() not in {'.html','.htm'}:
            raise ValueError('Expected a standalone HTML file')
        total += p.stat().st_size
        if total>8*1024**2:
            raise ValueError('Keep the combined source under 8 MiB')
        html = p.read_text(encoding='utf-8-sig')
        if not html.strip():
            raise ValueError(f'Empty prototype: {p}')
        choices.append((name,html))
        names.add(name.casefold())
        sources.add(p)
    payload = json.dumps(choices,ensure_ascii=False).replace('<',r'\u003c')
    with args.output.open('x',encoding='utf-8') as output:
        output.write(PAGE.replace('__VARIANTS__',payload))


if __name__=='__main__':
    try:
        main()
    except (ValueError,OSError) as exc:
        print(exc,file=sys.stderr)
        sys.exit(2)

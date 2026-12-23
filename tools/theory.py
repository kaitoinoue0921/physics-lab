#!/usr/bin/env python3
"""理論→演習の新しい型の章を作る（未公開の枝だけで使う）。python3 tools/theory.py law → chapters/t-law.html"""
import html, importlib, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / 'src/figs'), str(ROOT / 'src/theory')]
CSS = (ROOT / 'src/theory/theory.css').read_text()
def plain(t):
    t = re.sub(r'[$\\]|<[^>]+>', '', t); assert '{' not in t, t; return html.escape(t)
def build(ch):
    import kit, dsl
    kit.FIGS.clear(); dsl.SP.clear(); dsl.META.clear(); dsl.FIGQ.clear(); dsl.PB.clear(); kit.ADD.clear(); importlib.import_module(ch); M = dsl.META
    bad = [f'{k}: {b}' for k, L in kit.FIGS.items() for F, _ in L for b in F.lint()]
    S = ''.join(f'<section class="spread" id="{s["id"]}" data-g="{s["g"]}" data-no="{s["no"]}" data-title="{plain(s["t"])}" data-mark="{s["m"]}"><div class="pg l">{s["L"]}</div><div class="pg r">{s["R"]}</div></section>' for s in dsl.SP)
    S = dsl.m(S); u = [s for s in dsl.SP if s['g'] == 'u']; x = [s for s in dsl.SP if s['g'] == 'p']
    if '$' in S: bad.append('$ が残る: ' + S[S.index('$') - 30:S.index('$') + 30])
    ids = {s['id'] for s in dsl.SP}; bad += [f'行き先なし #{a}' for a in re.findall(r'href="#([^"]+)"', S) if a not in ids]
    lab = json.dumps(dict(nav=1, last='physics-lab:last')); du = ' '.join(s['m'] for s in u); dp = ' '.join('q:' + q for q in re.findall(r'data-q="([^"]+)"', S))
    tab = f'<a href="{M["home"]}" data-g="f">覚える</a><a href="#{u[0]["id"]}" data-g="u">理解する<span data-n="{du}"></span></a>' + (f'<a href="#{x[0]["id"]}" data-g="p">解く<span data-n="{dp}"></span></a>' if x else '')
    page = f'''<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex">
<title>{M['name']}｜Physics Lab</title><link rel="stylesheet" href="../katex/katex.css"><link rel="stylesheet" href="../lab.css"><style>{CSS}</style>
<script>try{{var t=localStorage.getItem('physics-lab:theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}
window.LAB={lab}</script></head>
<body class="nav" data-subject="phys" data-ch="t-{ch}">
<header class="bar"><a class="brand" href="../">PHYSICS LAB</a><span class="cn">{M['no']} {M['name']}</span><nav class="tabs" aria-label="この章">{tab}</nav><span class="sp"></span><a class="bt" href="../">目次</a><button class="bt" id="theme" type="button">明暗</button></header>
<main class="book">{S}</main>
<nav class="pager" aria-label="ページをめくる"><button id="pv" type="button">←</button><div id="mid"><div id="strip"></div><div id="where"></div></div><button id="nx" type="button">→</button></nav>
<script src="../katex/katex.js"></script><script src="../lab.js"></script></body></html>'''
    (ROOT / f'chapters/t-{ch}.html').write_text(page)
    print(ch, len(u), '理論', len(x), '演習', len(re.findall('data-q=', S)), '問', len(page) // 1024, 'KB', *bad, sep='\n  ' if bad else ' '); return bad
if __name__ == '__main__': sys.exit(any([build(c) for c in sys.argv[1:] or sorted(f.stem for f in (ROOT / 'src/theory').glob('*.py') if f.stem not in ('dsl', 't_law', 'posvel'))]))

"""理論と演習の見開きを書くための部品。式は $…$（文中）と $$…$$（独立）。図は @fig('名前', 高さ, cap=…)
T(…)＝理論の見開き、X(…)＝演習の見開き。右ページは部品（eq, p, steps, unit, scope, lim, warn, adv, tbl, more, pic）を並べる"""
import re, sys
from kit import *
import importlib, json
from pathlib import Path
SP, META, FIGQ, PB, IT = [], {}, set(), {}, {}
def use(ch):
    """今の章の問題と図を使えるようにする。問題は 'ph-…#n' の印で呼び出す（文も答えも今のまま）"""
    if not CH: importlib.reload(sys.modules[ch]) if ch in sys.modules else importlib.import_module(ch)
    for it in json.loads((Path(__file__).parent.parent / f'content/{ch}.json').read_text())['items']:
        IT[it['id']] = it
        for i, x in enumerate(it['probs'] + ADD.get(it['id'], []), 1): PB[f"{it['id']}#{i}"] = (x['k'], x['q'], x['a'])
def m(s): return re.sub(r'\$(.+?)\$', r'\\(\1\\)', re.sub(r'\$\$(.+?)\$\$', r'\\[\1\\]', s, flags=re.S))
def V(F, x, y, s, c=INK, pre='', sub='', b=False, z=14):
    """ベクトルの記号。文字の上に小さな矢印（x は左端）"""
    F.t(x, y, f'{pre}${s}$' + (f'_{{{sub}}}' if sub else ''), c, 's', b=b, z=z); d = x + 9.6 * len(pre)
    F.l(d, y - 13, d + 9, y - 13, c, 1.3, chk=False); return F.pl([(d + 6, y - 15.5), (d + 9, y - 13), (d + 6, y - 10.5)], c, 1.3, chk=False)
def chapter_of(id, name, no, unit, home): META.update(id=id, name=name, no=no, unit=unit, home=home)
def pic(k):
    F, c = FIGS[k][0]; return f'<figure>{F.svg()}' + (f'<figcaption>{c}</figcaption>' if c else '') + '</figure>'
def h(t): return f'<h3 class="h32">{t}</h3>'
def eq(*a): return '<div class="eq1">' + ''.join(f'$${x}$$' for x in a) + '</div>'
def p(t): return f'<p class="t">{t}</p>'
def unit(t): return f'<p class="unit"><b>単位の確認</b>{t}</p>'
def warn(t): return f'<p class="warn"><b>まちがえやすい所</b>{t}</p>'
def more(t, b): return f'<details class="why1"><summary>{t}</summary><div class="ans">{b}</div></details>'
def steps(t, *a): return more('途中計算：' + t, '<ol class="stp">' + ''.join(f'<li>{x}</li>' for x in a) + '</ol>')
def adv(t, b): return f'<details class="why1 adv"><summary><i>高校の先</i>{t}</summary><div class="ans">{b}</div></details>'
def two(k, *a): return f'<div class="two"><b>{k}</b><ul>' + ''.join(f'<li>{x}</li>' for x in a) + '</ul></div>'
def scope(*a): return two('成り立つ範囲', *a)
def lim(*a): return two('極端な場合', *a)
def chain(): return '<div class="chain"><span><small>原因</small>$\\sum\\vec F$</span><i>÷ $m$</i><span><small>結果</small>$\\vec a$</span><b>$m\\vec a=\\sum\\vec F$</b></div>'
def tbl(head, *rows): return '<div class="tbl"><table class="cmp"><tr><th></th>' + ''.join(f'<th>{x}</th>' for x in head) + '</tr>' + ''.join('<tr><th>' + r[0] + '</th>' + ''.join(f'<td>{x}</td>' for x in r[1:]) + '</tr>' for r in rows) + '</table></div>'
def _hd(no, small, t): return f'<header><span class="no">{no}</span><div><small>{small}</small><h2>{t}</h2></div></header>'
def _goal(g): return f'<p class="goal"><b>できるようになること</b><i>{g[0]}</i><span>{g[1]}</span></p>'
def _defs(a): return '<dl class="defs">' + ''.join(f'<div><dt>{w}<small>{s}</small></dt><dd>{d}</dd></div>' for w, s, d in a) + '</dl>'
def _q(k, q, a): return f'<div class="cq"><p><i>{k}</i>{q}</p><details><summary>答え</summary><div class="ans">{a}</div></details></div>'
def _chk(cs, back):
    b = f'<a href="{back[0] if ".html" in back[0] else "#" + back[0]}">{back[1]}</a>' if back[0] else back[1]
    return f'<div class="chk"><div><b>何も見ずに答える</b><small>答えられないとき → {b}</small></div>' + ''.join(_q(*c) for c in cs) + '</div>'
def _ck(q): return f'<label class="ck"><input type="checkbox" data-q="{q}"><span>解けた</span></label>'
def T(id, title, focus, goal, why, fig, defs, right, checks, back, left=(), mark=None, sl=True):
    """理論の見開き。mark は「何も見ずに答えられた」の記録の鍵（一度公開したら変えない）"""
    if sl:   # 右が長くなりやすいので「成り立つ範囲」（なければ「極端な場合」）を左へ移す
        k = next((k for k in ('成り', '極端') if any(r.startswith(f'<div class="two"><b>{k}') for r in right)), '')
        mv = [r for r in right if k and r.startswith(f'<div class="two"><b>{k}')]; left = [*left, *mv]; right = [r for r in right if r not in mv]
    mark = mark or f"ph-{META['id']}-{id}"; no = sum(s['g'] == 'u' for s in SP) + 1
    L = _hd(no, f"{META['name']}　理論", title) + f'<p class="focus">{focus}</p>' + _goal(goal) + f'<p class="need"><b>なぜ要るか</b>{why}</p>' + pic(fig) + _defs(defs) + ''.join(left)
    Rr = ''.join(right) + _chk(checks, back) + f'<label class="done"><input type="checkbox" data-done="{mark}"><span>何も見ずに答えられた</span></label>'
    SP.append(dict(id=id, g='u', no=no, t=title, L=L, R=Rr, m='done:' + mark))
def qa(i): return i.replace('#', '-q')
def X(id, title, goal, q, qid, fig, bind, guess, step, others=(), back=('', ''), end='', done=None):
    """演習の見開き。qid は「解けた」の記録の鍵。done は、前からある見開きの「理解した」の鍵を引き継ぐとき"""
    no = sum(s['g'] == 'p' for s in SP) + 1; FIGQ.add(qid); q = q or PB[qid][1]
    L = _hd(no, f"{META['name']}　演習", title) + _goal(goal) + f'<div class="qbox" id="{qa(qid)}"><b>問題</b>{q}</div>' + pic(fig) + f'<div class="bind"><b>束縛条件（動ける向きを決めるもの）</b>{bind}</div>' + _chk([('予想する',) + guess], back)
    Rr = '<h3>段階を追って解く</h3>' + ''.join(f'<details class="st"><summary><i>{i + 1}</i>{a}</summary><div class="ans">{b}</div></details>' for i, (a, b) in enumerate(step)) + f'<div class="q-h one">{_ck(qid)}</div>'
    if others:
        Rr += '<h3 class="h32">ほかの問題</h3><ol class="qs">'
        for o in others:
            k, qq, a, i = (('例題 ' if PB[o][0] == '例' else '練習 ') + o.split('#')[1], *PB[o][1:], o) if isinstance(o, str) else o
            FIGQ.add(i); Rr += f'<li class="q" id="{qa(i)}"><div class="q-h"><b>{k}</b>{_ck(i)}</div><div class="q-t">{qq}</div><details><summary>答え</summary><div class="ans">{a}</div></details></li>'
        Rr += '</ol>'
    if done:   # 今までの見開きにあった式・ポイント・注意・図を、そのまま残す
        o = IT[done]; used = L + Rr
        fg = ''.join(f'<figure>{F.svg()}<figcaption>{c}</figcaption></figure>' for F, c in FIGS.get(done, []) if c not in used and c not in ''.join(s['L'] + s['R'] for s in SP))
        Rr += more('この型の式と図', f'<p>{o["focus"]}</p>{o["body"]}{fg}' + (f'<p>{o["tip"]}</p>' if o['tip'] else '')) + (warn(o['warn']) if o['warn'] else '')
    Rr += end + (f'<label class="done"><input type="checkbox" data-done="{done}"><span>この見開きは理解した</span></label>' if done else '')
    SP.append(dict(id=id, g='p', no=no, t='演習：' + title, L=L, R=Rr, m='done:' + done if done else 'q:' + qid))

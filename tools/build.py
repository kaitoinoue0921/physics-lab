#!/usr/bin/env python3
"""src/content（文章と問題）と src/figs（図）から、章のページと目次を作る。
  python3 tools/build.py      … src/figs/<章>.py がある章だけ作る
手で直すのは src/ だけ。chapters/ と index.html は直接直さない。"""
import hashlib, html, importlib, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'src/figs'), str(ROOT / 'src/theory')]
import kit, dsl
# 見た目と動きのファイルに中身から作った番号を付け、直したものがすぐ届くようにする
VER = lambda f: f'{f}?v=' + hashlib.sha1((ROOT / f).read_bytes()).hexdigest()[:8]
def one_id(page):
    """見開きの id が、画面の部品（#strip など）と同じ名前だと表示が壊れるので止める"""
    ids = re.findall(r'<[^>]* id="([^"]+)"', page); two = sorted({i for i in ids if ids.count(i) > 1})
    if two: sys.exit('id が重なる: ' + ' '.join(two))
# 「小さな実験室」のトップと同じ見た目（look.css）と書体。ほかの教科も読む lab.css の後に読む
LOOK = lambda up: '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=JetBrains+Mono&amp;family=Shippori+Mincho:wght@500;600;800&amp;family=Zen+Kaku+Gothic+New:wght@400;500;700&amp;display=swap"><link rel="stylesheet" href="' + up + VER('look.css') + '">'
BASE = 'https://kaitoinoue0921.github.io/physics-lab/'
FIELDS = [('mech', '力学', '力と運動', ['words', 'kinem', 'proj', 'force', 'motion', 'energy', 'momentum', 'circ', 'shm']),
          ('heat', '熱', '熱と気体', ['thermo']),
          ('wave', '波', '波・音・光', ['wave', 'sound', 'light']),
          ('elec', '電磁気', '電気と磁気', ['elec', 'circuit', 'magnet', 'induct']),
          ('atom', '原子', '原子と原子核', ['atom'])]
items = lambda u, *no: [i['id'] for i in content[u]['items'] if i['id'] not in no]
TIER = {'must': '必須', 'core': '差がつく', 'skip': '余裕があれば'}
PATTERN = {'kinem': 'kin', 'proj': 'kin', 'force': 'force', 'motion': 'force', 'energy': 'energy', 'momentum': 'momentum', 'circ': 'circ', 'shm': 'circ', 'thermo': 'gas', 'wave': 'wave', 'sound': 'wave', 'light': 'wave', 'circuit': 'circuit'}
ORDER = [u for f in FIELDS for u in f[3]]   # 0章は words
FIELD = {u: f for f in FIELDS for u in f[3]}
content = {u: json.loads((ROOT / f'src/content/{u}.json').read_text()) for u in ORDER if u != 'words'}
for c in content.values():
    for i in c['items']: i['title'] = re.sub(r'\$(.+?)\$', r'\\(\1\\)', i['title'])
# 理論の見開きがある章：章 → (src/theory の名前, 理論と演習に置き換えた今までの見開き)
THEORY = {'words': ('words', []), 'motion': ('law', items('motion')), 'kinem': ('line', items('kinem', 'ph-kinem-resist')), 'proj': ('plane', items('proj')), 'force': ('forces', items('force')), 'energy': ('works', items('energy')), 'momentum': ('moment', items('momentum')), 'circ': ('orbit', items('circ')), 'shm': ('swing', items('shm')), 'thermo': ('gas', items('thermo')), 'wave': ('ripple', items('wave')), 'sound': ('tone', items('sound')), 'light': ('ray', items('light')), 'elec': ('charge', items('elec')), 'circuit': ('amp', items('circuit')), 'magnet': ('mag', items('magnet')), 'induct': ('change', items('induct')), 'atom': ('quantum', items('atom'))}
content['words'] = dict(id='ph-words', name='物理の言葉', items=[], secs=[dict(name='定義・法則・単位'), dict(name='ベクトル'), dict(name='微分と積分')])   # 0章。今までの見開きはない
ready = [u for u in ORDER if u in THEORY or (ROOT / f'src/figs/{u}.py').exists()]
def plain(s):
    s = re.sub(r'<[^>]+>|\\[()\[\]]', '', s)
    s = re.sub(r'\\(lambda|theta|omega|phi|mu|rho|Delta|Phi)(?![a-zA-Z])', lambda m: dict(zip('lambda theta omega phi mu rho Delta Phi'.split(), 'λθωφμρΔΦ'))[m[1]], s)
    if '\\' in s: sys.exit('題に数式の記号が残る: ' + s)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'_(\w)', lambda m: chr(0x2080 + int(m[1])) if m[1].isdigit() else {'x': 'ₓ', 'y': 'y'}.get(m[1], m[1]), s))).strip()

def head(title, desc, path, up='', css='', js=''):
    return f'''<!doctype html>
<html lang="ja" data-look="lab"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{BASE}{path}"><meta property="og:type" content="website"><meta property="og:site_name" content="小さな実験室"><meta property="og:title" content="{title}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{BASE}{path}"><meta property="og:image" content="https://kaitoinoue0921.github.io/assets/og/physics.png"><meta name="twitter:card" content="summary_large_image"><link rel="stylesheet" href="{up}katex/katex.css"><link rel="stylesheet" href="{up}{VER("lab.css")}">{css}{LOOK(up)}
<script>{js}try{{var t=localStorage.getItem('physics-lab:theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script></head>'''

def probs(it):
    out = []
    for i, p in enumerate(it['probs'], 1):
        kind = '例題' if p['k'] == '例' else '練習'
        out.append(f'''<li class="q" id="{it['id']}-q{i}"><div class="q-h"><b>{kind} {i}</b><label class="ck"><input type="checkbox" data-q="{it['id']}#{i}"><span>解けた</span></label></div>
<div class="q-t">{p['q']}</div><details><summary>答え</summary><div class="ans">{p['a']}</div></details></li>''')
    return f'<ol class="qs">{"".join(out)}</ol>'

def spread(u, k, it, sec, nav=False):
    figs = ''.join(f'<figure>{F.svg()}<figcaption>{cap}</figcaption></figure>' for F, cap in kit.FIGS.get(it['id'], []))
    tip = f'<p class="tip"><b>ポイント</b>{it["tip"]}</p>' if it['tip'] else ''
    warn = f'<p class="warn"><b>まちがえやすい所</b>{it["warn"]}</p>' if it['warn'] else ''
    g = f' data-g="p" data-no="{k}" data-mark="done:{it["id"]}"' if nav else ''
    return f'''<section class="spread" id="{it['id']}"{g} data-title="{html.escape(plain(it['title']))}">
<div class="pg l"><header><span class="no">{k}</span><div><small>{sec}<i class="tier {it['tier']}">{TIER[it['tier']]}</i></small><h2>{it['title']}</h2></div></header>
<p class="focus">{it['focus']}</p>{figs}<div class="body">{it['body']}</div>{tip}</div>
<div class="pg r"><h3>解いてみる</h3>{probs(it)}{warn}
<label class="done"><input type="checkbox" data-done="{it['id']}"><span>この見開きは理解した</span></label></div></section>'''

def chapter_page(u):
    c = content[u]; kit.FIGS.clear(); kit.CH.clear(); kit.ADD.clear()
    importlib.import_module(u); C = dict(kit.CH)
    ids = [i['id'] for i in c['items']]
    for k in list(kit.FIGS) + list(kit.ADD) + [x[1] for x in C['cues']]: assert k in ids, k
    err = [f'{k}: {b}' for k, L in kit.FIGS.items() for F, _ in L for b in F.lint()]
    sec, names = '', {}
    for it in c['items']:
        it['probs'] = it['probs'] + kit.ADD.get(it['id'], [])
        if not it['probs']: err.append(f"{it['id']}: 問題がない")
        if it['id'] not in kit.FIGS: err.append(f"{it['id']}: 図がない")
        sec = next((s['name'] for s in c['secs'] if s['first'] == it['id']), sec); names[it['id']] = sec
    f = FIELD[u]; no = ORDER.index(u); i = ready.index(u)
    title = {it['id']: it['title'] for it in c['items']}
    core = ''.join(f'<li><b>{a}</b><p>{b}</p></li>' for a, b in C['core'])
    cues = ''.join(f'<li><a href="#{b}"><span>{a}</span><i>{title[b]}</i></a></li>' for a, b in C['cues'])
    toc, last = '', None
    for k, it in enumerate(c['items'], 1):
        if names[it['id']] != last: toc += ('</ol>' if last else '') + f'<h4>{names[it["id"]]}</h4><ol>'; last = names[it['id']]
        toc += f'<li><a href="#{it["id"]}" data-i="{it["id"]}"><b>{k}</b><span>{it["title"]}</span><i class="tier {it["tier"]}">{TIER[it["tier"]]}</i></a></li>'
    toc += '</ol>'
    pat = f'<p class="more"><a href="/works/physics-patterns/{PATTERN[u]}.html">解き方の型だけを見直す（パターン図鑑）</a></p>' if u in PATTERN else ''
    open_ = f'''<section class="spread open" id="top" data-title="この章の地図"><div class="pg l"><header><span class="no">{no}</span><div><small>{f[1]}</small><h1>{c['name']}</h1></div></header>
<p class="focus">{C['lead']}</p><h3>この章の芯</h3><ol class="core">{core}</ol></div>
<div class="pg r"><h3>見開きの一覧</h3><nav class="toc">{toc}</nav></div></section>
<section class="spread cue" id="cue" data-title="言葉から引く"><div class="pg l"><header><span class="no">?</span><div><small>{c['name']}</small><h2>問題文の言葉から引く</h2></div></header>
<p class="focus">問題文でこの言葉を見たら、どの見開きを使うか。先に自分で言ってから、右側を確かめる。</p><label class="hidei"><input type="checkbox" id="hidei"><span>行き先を隠して試す</span></label>{pat}</div><div class="pg r"><ul class="cues">{cues}</ul></div></section>'''
    prev = f'<a class="ch" href="{ready[i-1]}.html">← {content[ready[i-1]]["name"]}</a>' if i else ''
    nxt = f'<a class="ch" href="{ready[i+1]}.html">{content[ready[i+1]]["name"]} →</a>' if i + 1 < len(ready) else ''
    desc = f'高校物理「{c["name"]}」を、図と式と問題の見開き{len(ids)}枚で。' + plain(C['lead'])
    page = head(f'{c["name"]}｜Physics Lab', desc, f'chapters/{u}.html', '../') + f'''
<body data-field="{f[0]}" data-ch="{u}">
<header class="bar"><a class="brand" href="../">PHYSICS LAB</a><span class="cn">{no} {c['name']}</span><a class="bt" href="#top">目次</a><button class="bt" id="theme" type="button">明暗</button></header>
<main class="book">{open_}{''.join(spread(u, k, it, names[it['id']]) for k, it in enumerate(c['items'], 1))}</main>
<nav class="pager" aria-label="ページをめくる"><button id="pv" type="button">←</button><div id="where"></div><button id="nx" type="button">→</button></nav>
<footer class="chs">{prev}{nxt}</footer>
<script src="../katex/katex.js"></script><script src="../{VER("lab.js")}"></script></body></html>'''
    one_id(page)
    (ROOT / f'chapters/{u}.html').write_text(page)
    return err, len(ids), sum(len(i['probs']) for i in c['items'])

def theory_page(u):
    """理論（理解する）→ 演習（解く）の章。今までの見開きは id も記録の鍵も変えずに、演習の後ろへ続ける"""
    c = content[u]; mod, gone = THEORY[u]; kit.FIGS.clear(); kit.CH.clear(); kit.ADD.clear()
    for x in (dsl.SP, dsl.META, dsl.FIGQ, dsl.PB): x.clear()
    if c['items']: importlib.import_module(u)
    C = dict(kit.CH); ids = [i['id'] for i in c['items']]
    for k in list(kit.FIGS) + list(kit.ADD) + [x[1] for x in C.get('cues', [])]: assert k in ids, k
    caps = {i: [cap for _, cap in kit.FIGS[i]] for i in gone}
    importlib.import_module(mod); M = dsl.META; C = dict(kit.CH); sec, names = '', {}
    err = [f'{k}: {b}' for k, L in kit.FIGS.items() for F, _ in L for b in F.lint()]
    for it in c['items']:
        it['probs'] = it['probs'] + kit.ADD.get(it['id'], []); sec = next((s['name'] for s in c['secs'] if s['first'] == it['id']), sec); names[it['id']] = sec
    th = [s for s in dsl.SP if s['g'] == 'u']; ex = [s for s in dsl.SP if s['g'] == 'p']; rest = [i for i in c['items'] if i['id'] not in gone]
    new = dsl.m(''.join(f'<section class="spread" id="{s["id"]}" data-g="{s["g"]}" data-no="{s["no"]}" data-title="{html.escape(plain(dsl.m(s["t"])))}" data-mark="{s["m"]}"><div class="pg l">{s["L"]}</div><div class="pg r">{s["R"]}</div></section>' for s in dsl.SP))
    if '$' in new: err.append('$ が残る: ' + new[new.index('$') - 30:new.index('$') + 30])
    for i in gone:
        for q in range(1, len(next(x for x in c['items'] if x['id'] == i)['probs']) + 1):
            if f'data-q="{i}#{q}"' not in new: err.append(f'{i}#{q}: 今までの問題がない')
        if f'data-done="{i}"' not in new or f'id="{i}"' not in new: err.append(f'{i}: 今までの id か記録の鍵がない')
        for cap in caps[i]:
            if dsl.m(cap) not in new: err.append(f'{i}: 今までの図がない')
    secs = new + ''.join(spread(u, k, it, names[it['id']], True) for k, it in enumerate(rest, len(ex) + 1))
    f = FIELD[u]; no = ORDER.index(u); i = ready.index(u); allid = re.findall(r'<section class="spread" id="([^"]+)"', secs)
    err += [f'行き先なし #{a}' for a in re.findall(r'href="#([^"]+)"', secs) if a not in allid]
    if len(set(allid)) < len(allid): err.append('id が重なる')
    li = lambda id, mk, k, t, tier='': f'<li><a href="#{id}" data-i="{mk}"><b>{k}</b><span>{t}</span>{tier}</a></li>'
    TR = {i['id']: i['tier'] for i in c['items']}; tier = lambda i: f'<i class="tier {TR[i]}">{TIER[TR[i]]}</i>' if i in TR else ''
    tt = lambda s: s['t'].removeprefix('演習：')
    toc = '<h4>理解する（理論）</h4><ol>' + ''.join(li(s['id'], s['m'], s['no'], dsl.m(tt(s))) for s in th) + '</ol><h4>解く（演習）</h4><ol>' + ''.join(li(s['id'], s['m'], s['no'], dsl.m(tt(s)), tier(s['id'])) for s in ex)
    toc += ''.join(li(it['id'], it['id'], k, it['title'], tier(it['id'])) for k, it in enumerate(rest, len(ex) + 1)) + '</ol>'
    if not ex and not rest: toc = toc[:toc.index('<h4>解く')]
    title = {it['id']: it['title'] for it in rest} | {s['id']: dsl.m(s['t']) for s in th}; first = {}
    for s in ex: first.setdefault(s['m'].split(':', 1)[1].split('#')[0], s)
    cues = ''.join(f'<li><a href="#{first[b]["id"] if b in first else b}"><span>{a}</span><i>{dsl.m(tt(first[b])) if b in first else title[b]}</i></a></li>' for a, b in C['cues'])
    core = ''.join(f'<li><b>{a}</b><p>{b}</p></li>' for a, b in C['core'])
    pat = f'<p class="more"><a href="/works/physics-patterns/{PATTERN[u]}.html">解き方の型だけを見直す（パターン図鑑）</a></p>' if u in PATTERN else ''
    open_ = f'''<section class="spread open" id="top" data-title="この章の地図"><div class="pg l"><header><span class="no">{no}</span><div><small>{f[1]}</small><h1>{c['name']}</h1></div></header>
<p class="focus">{C['lead']}</p><h3>この章の芯</h3><ol class="core">{core}</ol><h3 class="h32">進め方</h3><p class="t"><b>理解する</b>で、式がなぜ成り立つかを読む。{'<b>解く</b>で、その式を使う。' if ex else 'ここに問題はなく、使うのは1章から。'}どの見開きも、答えは隠してある。</p></div>
<div class="pg r"><h3>見開きの一覧</h3><nav class="toc two2">{toc}</nav></div></section>
<section class="spread cue" id="cue" data-title="言葉から引く"><div class="pg l"><header><span class="no">?</span><div><small>{c['name']}</small><h2>問題文の言葉から引く</h2></div></header>
<p class="focus">問題文でこの言葉を見たら、どの見開きを使うか。先に自分で言ってから、右側を確かめる。</p><label class="hidei"><input type="checkbox" id="hidei"><span>行き先を隠して試す</span></label>{pat}</div><div class="pg r"><ul class="cues">{cues}</ul></div></section>'''
    du = ' '.join(s['m'] for s in th); dp = ' '.join('q:' + q for q in re.findall(r'data-q="([^"]+)"', secs)); nq = dp.count('q:')
    tab = f'<a href="{M["home"]}" data-g="f">覚える</a><a href="#{th[0]["id"]}" data-g="u">理解する<span data-n="{du}"></span></a>' + (f'<a href="#{ex[0]["id"]}" data-g="p">解く<span data-n="{dp}"></span></a>' if ex else '')
    prev = f'<a class="ch" href="{ready[i-1]}.html">← {content[ready[i-1]]["name"]}</a>' if i else ''
    nxt = f'<a class="ch" href="{ready[i+1]}.html">{content[ready[i+1]]["name"]} →</a>' if i + 1 < len(ready) else ''
    page = head(f'{c["name"]}｜Physics Lab', f'高校物理「{c["name"]}」を、理論{len(th)}枚' + (f'と演習{len(allid) - len(th)}枚' if ex else '') + 'の見開きで。' + plain(C['lead']), f'chapters/{u}.html', '../', '<link rel="stylesheet" href="../theory.css">', "window.LAB={nav:1};") + f'''
<body class="nav" data-subject="phys" data-field="{f[0]}" data-ch="{u}">
<header class="bar"><a class="brand" href="../">PHYSICS LAB</a><span class="cn">{no} {c['name']}</span><nav class="tabs" aria-label="この章">{tab}</nav><span class="sp"></span><a class="bt" href="#top">目次</a><button class="bt" id="theme" type="button">明暗</button></header>
<main class="book">{open_}{secs}</main>
<nav class="pager" aria-label="ページをめくる"><button id="pv" type="button">←</button><div id="mid"><div id="strip"></div><div id="where"></div></div><button id="nx" type="button">→</button></nav>
<footer class="chs">{prev}{nxt}</footer>
<script src="../katex/katex.js"></script><script src="../{VER("lab.js")}"></script></body></html>'''
    one_id(page)
    (ROOT / f'chapters/{u}.html').write_text(page)
    MARKS[u] = re.findall(r'data-done="([^"]+)"', secs)
    return err, len(allid), nq
MARKS = {}   # 目次の進み具合に使う「理解した」の鍵（理論のある章）

def news():
    """トップの「NEW 新しい情報」。src/news.json の先頭から3件"""
    ns = json.loads((ROOT / 'src/news.json').read_text())[:3]
    return '<div class="news"><b>NEW 新しい情報</b><ul>' + ''.join(f'<li><time>{x["date"]}</time><a href="{x["href"]}">{x["text"]}</a></li>' for x in ns) + '</ul></div>'
def index_page(stat):
    blocks = ''
    for key, name, sub, us in FIELDS:
        cards = ''
        for u in us:
            c = content[u]; no = ORDER.index(u)
            inner = f'<b class="no">{no}</b><span><strong>{c["name"]}</strong><small>{"・".join(s["name"] for s in c["secs"])}</small></span>'
            if u in stat:
                ids = ' '.join(MARKS.get(u) or [i['id'] for i in c['items']])
                cards += f'<a class="card" href="chapters/{u}.html" data-ids="{ids}">{inner}<em>見開き {stat[u][0]}{f"・問題 {stat[u][1]}" if stat[u][1] else ""}</em><i class="meter"><i></i></i></a>'
            else: cards += f'<a class="card wait" href="/works/physics-notes/#u={c["id"]}">{inner}<em>図を準備中。文字のノートで読めます</em></a>'
        blocks += f'<section class="field" data-field="{key}"><h2>{name}<small>{sub}</small></h2><div class="cards">{cards}</div></section>'
    n, q = sum(s[0] for s in stat.values()), sum(s[1] for s in stat.values())
    page = head('Physics Lab｜高校物理', '高校物理を、図と式と問題の見開きで学ぶ。力学・熱・波・電磁気・原子。', '') + f'''
<body data-field="mech" data-ch="">
<header class="bar home-bar"><a class="brand" href="./">PHYSICS LAB</a><span class="cn">高校物理</span><a class="bt" href="/">トップ</a><a class="bt" href="/juken/">他教科</a><button class="bt" id="theme" type="button">明暗</button></header>
<main class="home"><div class="hero"><h1>高校物理を、見開きでめくる。</h1><p>左のページで図と式を見て、右のページで解く。答えは問題の真下に隠してあります。0章から17章には、式がなぜ成り立つかを読む理論の見開きがあります。{len(stat) - 1}章と0章・見開き{n}枚・{q}問。</p><p><a class="go" id="resume" href="chapters/{ready[0]}.html">はじめる</a></p>{news()}</div>
{blocks}
<section class="field" data-field="mech"><h2>動かして見る<small>つまみで時刻を動かす</small></h2><div class="cards"><a class="card" href="velocity.html"><b class="no">▶</b><span><strong>いつ向きが変わる？</strong><small>速度と加速度</small></span></a><a class="card" href="displacement.html"><b class="no">▶</b><span><strong>変位と移動距離</strong><small>面積の足し方</small></span></a></div></section>
<p class="old">公式だけを見渡すときは <a href="/physics/">物理の太陽系儀と公式一覧</a> へ。これまでの <a href="/works/physics-notes/">高校物理ノート</a> と <a href="/works/physics-patterns/">パターン図鑑</a> もそのまま使えます。「理解した」の記録はノートと共通です。<a href="/juken/sync/">印をほかの端末とそろえる</a></p></main>
<script src="{VER("lab.js")}"></script></body></html>'''
    (ROOT / 'index.html').write_text(page)

if __name__ == '__main__':
    stat, bad = {}, 0
    for u in ready:
        err, a, b = (theory_page if u in THEORY else chapter_page)(u); stat[u] = (a, b); bad += len(err)
        print(u, a, b, *err, sep='\n  ' if err else ' ')
    index_page(stat)
    urls = [''] + [f'chapters/{u}.html' for u in ready] + ['velocity.html', 'displacement.html']
    (ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{BASE}{x}</loc></url>\n' for x in urls) + '</urlset>\n')
    print('合計', sum(s[0] for s in stat.values()), '見開き', sum(s[1] for s in stat.values()), '問', '／要確認', bad)
    sys.exit(bool(bad))

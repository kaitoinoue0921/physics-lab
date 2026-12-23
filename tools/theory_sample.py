#!/usr/bin/env python3
"""理論→演習の新しい型の見本（未公開の枝だけで使う）。python3 tools/theory_sample.py → chapters/sample-law.html"""
import importlib, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / 'src/figs'), str(ROOT / 'src/theory')]
import kit, t_law
bad = [f'{k}: {b}' for k, L in kit.FIGS.items() for F, _ in L for b in F.lint()]
T = {k: L[0] for k, L in kit.FIGS.items()}
items = {i['id']: i for i in json.loads((ROOT / 'src/content/motion.json').read_text())['items']}
P = items['ph-motion-law']['probs']
importlib.import_module('motion'); OLD = kit.FIGS['ph-motion-law'][0]
def fg(k): F, c = T[k]; return f'<figure>{F.svg()}' + (f'<figcaption>{c}</figcaption>' if c else '') + '</figure>'
def hd(no, small, t): return f'<header><span class="no">{no}</span><div><small>{small}</small><h2>{t}</h2></div></header>'
def defs(*a): return '<dl class="defs">' + ''.join(f'<div><dt>{w}<small>{s}</small></dt><dd>{d}</dd></div>' for w, s, d in a) + '</dl>'
def more(t, b): return f'<details class="why1"><summary>{t}</summary><div class="ans">{b}</div></details>'
GO = {1: '定義を式と言葉で言う', 2: '原因から説明する', 3: '基本の式から導く', 4: '使えない場面と理由を言う', 5: '計算の前に予想する'}
def goal(n, t): return f'<p class="goal"><b>できるようになること</b><i>{n}</i><span>{t}</span></p>'
def chk(q, a, h, back): return f'<div class="chk"><div><b>何も見ずに答える</b><small>答えられないとき → ' + (f'<a href="#{h}">{back}</a>' if h else back) + f'</small></div><p>{q}</p><details><summary>答え</summary><div class="ans">{a}</div></details></div>'
def ck(q): return f'<label class="ck"><input type="checkbox" data-q="{q}"><span>解けた</span></label>'
def done(i): return f'<label class="done"><input type="checkbox" data-done="{i}"><span>この見開きは覚えた</span></label>'
def sec(id, no, g, title, L, R, m): return f'<section class="spread" id="{id}" data-g="{g}" data-no="{no}" data-title="{title}" data-mark="{m}"><div class="pg l">{L}</div><div class="pg r">{R}</div></section>'
S = []
S.append(sec('def', 1, 'u', '定義：位置・変位・速度・加速度', hd(1, '運動の法則　理論', '定義：位置・変位・速度・加速度') +
 '<p class="focus">位置の変わり方が速度、速度の変わり方が加速度。どれも向きをもつ。</p>' + goal(1, '速度と加速度を、式と言葉の両方で言う') + fg('t1') +
 defs((r'位置 \(\vec r\)', 'm', '基準の点 O から、物体のある所へ引いた矢印。'), (r'変位 \(\Delta\vec r\)', 'm', 'はじめの位置から、あとの位置へ引いた矢印。'),
      (r'速度 \(\vec v\)', 'm/s', '位置が、その瞬間に1秒あたりどれだけ変わるか。'), (r'加速度 \(\vec a\)', 'm/s²', '速度が、その瞬間に1秒あたりどれだけ変わるか。')),
 '<h3>微分で書く</h3><p class="t">変化を \\(\\Delta t\\) で割り、\\(\\Delta t\\) を 0 に近づける。これが「その瞬間に」の意味。</p>'
 r'<div class="eq1">\[\vec v=\lim_{\Delta t\to0}\frac{\Delta\vec r}{\Delta t}=\frac{d\vec r}{dt}\]\[\vec a=\frac{d\vec v}{dt}=\frac{d^2\vec r}{dt^2}\]</div>'
 r'<p class="t"><b>計算は、向きごとに分ける。</b>\(x\) 方向なら \(v_x=\dfrac{dx}{dt}\)、\(a_x=\dfrac{dv_x}{dt}\)。符号が向きを表す。</p>'
 '<h3 class="h32">逆向きは積分</h3>'
 r'<div class="eq1">\[\vec v=\vec v_0+\int_0^{t}\vec a\,dt\qquad\vec r=\vec r_0+\int_0^{t}\vec v\,dt\]</div>' +
 more('途中計算：加速度が一定のとき', r'\(x=x_0+v_0t+\dfrac12at^2\) を \(t\) で微分すると\(v=\dfrac{dx}{dt}=v_0+at\)、もう一度微分すると \(\dfrac{dv}{dt}=a\)。<br>逆に、一定の \(a\) を積分すると \(v=v_0+at\)、さらに積分すると \(x=x_0+v_0t+\dfrac12at^2\)。') +
 '<p class="warn"><b>まちがえやすい所</b>速さが同じでも、向きが変われば速度は変わっている。カーブを一定の速さで曲がる車にも、加速度がある。</p>' + chk('投げ上げた球が、いちばん高い所に来た。速度と加速度は、それぞれどうなっているか。', r'速度は 0。加速度は下向きに 9.8 m/s²。加速度は「速度の値」ではなく「速度の変わり方」なので、速度が 0 の瞬間にも 0 ではない。', '', '単元1「微分」（これから作る）') + done('ph-motion-law-def'), 'done:ph-motion-law-def'))
S.append(sec('cause', 2, 'u', '原因と結果：力が加速度を生む', hd(2, '運動の法則　理論', '原因と結果：力が加速度を生む') +
 '<p class="focus">力が原因、加速度が結果。質量は、速度の変わりにくさ。</p>' + goal(2, '速度の変わり方を、力の向きから説明する') + fg('t2') +
 defs((r'力 \(\vec F\)', 'N', '物体の速度を変える原因になるもの。向きをもつ。'), (r'質量 \(m\)', 'kg', '速度の変わりにくさ。場所が変わっても同じで、重さ（重力の大きさ）とは別の量。'),
      (r'運動量 \(\vec p\)', 'kg·m/s', r'質量と速度をかけた量 \(m\vec v\)。向きは速度と同じ。'), (r'合力 \(\sum\vec F\)', 'N', '1つの物体にはたらく力を、矢印として全部足したもの。')),
 '<h3>式で書く</h3><p class="t">運動量が時間とともに変わる割合は、合力に等しい。</p>'
 r'<div class="eq1">\[\frac{d\vec p}{dt}=\sum\vec F\]</div>' +
 more('途中計算：質量が一定なら、よく見る形になる', r'\(\vec p=m\vec v\) を入れる。\(m\) は時間で変わらないので、微分の外に出せる。<br>\(\dfrac{d(m\vec v)}{dt}=m\dfrac{d\vec v}{dt}=m\vec a\)') +
 '<div class="chain"><span><small>原因</small>\\(\\sum\\vec F\\)</span><i>÷ \\(m\\)</i><span><small>結果</small>\\(\\vec a\\)</span><b>\\(m\\vec a=\\sum\\vec F\\)</b></div>'
 r'<p class="t"><b>向きごとに1本ずつ。</b>\(ma_x=\sum F_x\)、\(ma_y=\sum F_y\)</p>'
 r'<p class="unit"><b>単位の確認</b>左辺 kg × m/s²、右辺 N。\(1\ \mathrm{N}=1\ \mathrm{kg\cdot m/s^2}\) なので、そろっている。</p>' +
 more('実験で見る：力と質量を2倍にする', fg('t2b') + r'加速度は、力に比例し、質量に反比例する。') +
 r'<p class="warn"><b>まちがえやすい所</b>\(m\vec a\) は力の名前ではない。物体の図に矢印で描くのは、ほかの物体から受ける力だけ。</p>' + chk('球が、一定の速さで円を描いて回っている。力ははたらいているか。はたらいているなら、どちら向きか。', r'はたらいている。速さは同じでも向きが変わるので、\(\Delta\vec v\) がある。その向きは円の中心なので、合力も中心を向く。', 'def', '1 定義') + done('ph-motion-law'), 'done:ph-motion-law'))
S.append(sec('integral', 3, 'u', '積分でつなげる：力積と仕事', hd(3, '運動の法則　理論', '積分でつなげる：力積と仕事') +
 '<p class="focus">運動の法則を、時間で足せば運動量、距離で足せばエネルギーの話になる。</p>' + goal(3, '運動の法則から、力積と仕事の式を導く') + fg('t3') +
 defs(('力積', 'N·s', '力を、はたらいた時間で足し合わせた量。向きがある。'), ('仕事', 'J', '力の、進む向きの分を、進んだ距離で足し合わせた量。向きはない。'),
      ('運動エネルギー', 'J', r'\(\dfrac12mv^2\)。速さで決まり、向きによらない。')),
 '<p class="t">質量は一定とする。</p><h3 class="h32">時間で積分する</h3>' r'<div class="eq1">\[\int_{t_1}^{t_2}\sum\vec F\,dt=m\vec v_2-m\vec v_1\]</div>' +
 more('途中計算', r'\(\dfrac{d\vec p}{dt}=\sum\vec F\) の両辺を \(t_1\) から \(t_2\) まで積分する。左辺は、微分したものを積分するので、もとの \(\vec p\) の差になる。') +
 '<h3 class="h32">道のりに沿って積分する</h3>' r'<div class="eq1">\[\int_{A}^{B}\sum\vec F\cdot d\vec r=\frac12mv_B^2-\frac12mv_A^2\]</div>' +
 more('途中計算', r'一直線の運動で確かめる。\(dx=v\,dt\) なので<br>\(\displaystyle\int F\,dx=\int m\frac{dv}{dt}\,v\,dt=\int_{v_A}^{v_B}mv\,dv=\frac12mv_B^2-\frac12mv_A^2\)') +
 r'<p class="unit"><b>単位の確認</b>N·s ＝ kg·m/s（運動量と同じ）。N·m ＝ kg·m²/s² ＝ J（エネルギーと同じ）。</p>'
 r'<p class="warn"><b>まちがえやすい所</b>進む向きと直角な力は、\(\vec F\cdot d\vec r=0\) なので仕事をしない。それでも力積はある。</p>' + chk(r'一直線の運動で \(m\dfrac{dv}{dt}=F\) から、仕事と運動エネルギーの関係を導く。はじめに何を掛けるか。', r'両辺に \(v\) を掛ける。左辺は \(\dfrac{d}{dt}\left(\dfrac12mv^2\right)\)、右辺は \(F\dfrac{dx}{dt}\)。時間で積分すると \(\dfrac12mv_B^2-\dfrac12mv_A^2=\int F\,dx\)。', 'cause', '2 原因と結果') + done('ph-motion-law-int'), 'done:ph-motion-law-int'))
step = lambda n, t, b: f'<details class="st"><summary><i>{n}</i>{t}</summary><div class="ans">{b}</div></details>'
S.append(sec('practice', 1, 'p', '演習：水平な面の上で押す', hd(1, '運動の法則　演習', '水平な面の上で押す') +
 goal(5, '加速度の向きと大小を、計算の前に予想する') + f'<div class="qbox"><b>問題</b>{P[0]["q"]}</div>' + fg('t4') +
 r'<div class="bind"><b>束縛条件（動ける向きを決めるもの）</b><p>物体は、面から離れず、面にめり込まない。</p><p class="arr">高さ \(y\) は変わらない<br>→ \(v_y=\dfrac{dy}{dt}=0\)、\(a_y=\dfrac{dv_y}{dt}=0\)</p></div>'
 '<p class="t">右の段階は、1つずつ自分で書いてから開く。</p>',
 f'<h3>段階を追って解く</h3>' + step(1, '物体を1つ決め、受ける力を描く', '触れているのは、面と、押す手。それに重力を足して3本。' + fg('t4a')) +
 step(2, '束縛条件を、式に使う', r'\(y\) 方向は \(a_y=0\)。\(m\times0=N-mg\) なので \(N=mg\)。<br>垂直抗力は、面にめり込まないように、必要な分だけ出る力。') +
 step(3, '動く向きの運動方程式を立てる', r'\(x\) 方向の力は 6.0 N だけ。\(2.0\times a_x=6.0\)') +
 step(4, '答えと、単位の確認', r'\(a_x=\dfrac{6.0\ \mathrm{N}}{2.0\ \mathrm{kg}}=3.0\ \mathrm{m/s^2}\)。<b>力の向きに 3.0 m/s²</b><br>静かに押し始めたなら、積分して \(v=3.0t\)。') +
 f'<div class="q-h one">{ck("ph-motion-law#1")}</div>' + chk('面に摩擦があり、動摩擦力が 2.0 N はたらくとする。加速度は 3.0 m/s² より大きいか、小さいか。先に予想してから計算する。', r'小さい。進む向きと逆の力が加わり、合力が減るため。\(2.0\times a_x=6.0-2.0\) より \(a_x=2.0\ \mathrm{m/s^2}\)。', 'cause', '理論2 原因と結果') + f'<h3 class="h32">ほかの問題</h3><ol class="qs">' +
 f'<li class="q"><div class="q-h"><b>例題 2</b>{ck("ph-motion-law#2")}</div><div class="q-t">{P[1]["q"]}</div><details><summary>答え</summary><div class="ans">{P[1]["a"]}<figure>{OLD[0].svg()}<figcaption>{OLD[1]}</figcaption></figure></div></details></li>'
 f'<li class="q"><div class="q-h"><b>練習 3</b>{ck("ph-motion-law#3")}</div><div class="q-t">{P[2]["q"]}</div><details><summary>答え</summary><div class="ans">{P[2]["a"]}</div></details></li></ol>', 'q:ph-motion-law#1'))
CSS = '''[data-subject=phys]{--ac:#1c6b50;--acs:#e6f2ec}:root:not([data-theme=dark]){--bg:#eef1f4;--paper:#fff;--figbg:#fff}[data-theme=dark] [data-subject=phys]{--ac:#7fd6b3;--acs:#1c3530}
.defs{margin:8px 0 0}.defs>div{display:grid;grid-template-columns:128px 1fr;gap:0 12px;padding:6px 0;border-top:1px solid var(--line);align-items:center}.defs dt{font-weight:700;font-size:15px;line-height:1.5}.defs dt small{display:block;font-weight:400;font-size:12px;color:var(--sub)}.defs dd{margin:0;font-size:14.5px;line-height:1.65}
.t{font-size:15px;line-height:1.75;margin:10px 0 0}.h32{margin-top:16px}.vs{margin-top:12px}.vs th{width:44%;font-weight:700}.nav .eq1 .katex-display{margin:6px 0!important}.nav .why1{margin-top:9px}
.chain{display:flex;align-items:center;gap:10px;margin-top:12px;flex-wrap:wrap}.chain>span{border:1.5px solid var(--red);border-radius:8px;padding:3px 16px;text-align:center;line-height:1.5}.chain>span+i+span{border-color:var(--amb)}.chain>span>small{display:block;font-size:12px;color:var(--sub)}.chain>i{font-style:normal;color:var(--sub);font-size:14px}.chain>i::after{content:" →"}.chain>b{margin-left:auto;font-size:19px;background:var(--acs);border-radius:8px;padding:6px 18px}
.unit{font-size:14.5px;line-height:1.7;background:var(--soft);border-radius:8px;padding:7px 13px;margin-top:10px}.unit b{color:var(--ac);margin-right:8px}
.qbox{background:var(--acs);border-radius:8px;padding:10px 14px;line-height:1.75}.qbox b{display:block;font-size:13px;color:var(--ac)}.bind{border:1.5px solid var(--pur);border-radius:8px;padding:9px 14px;font-size:15px;line-height:1.75;margin-top:6px}.bind b{color:var(--pur);font-size:14px}.bind .arr{line-height:2.3}
.goal{display:flex;align-items:center;gap:9px;font-size:14.5px;margin:9px 0 0;line-height:1.5}.goal b{font-size:12.5px;color:var(--ac)}.goal i{font-style:normal;flex:none;width:21px;height:21px;border:1.5px solid var(--ac);color:var(--ac);border-radius:50%;text-align:center;font:700 12px/18px system-ui}
.chk{margin-top:10px;border-left:4px solid var(--ac);padding:2px 0 2px 13px}.chk>div{display:flex;justify-content:space-between;align-items:baseline;gap:10px;flex-wrap:wrap}.chk>div b{color:var(--ac);font-size:14px}.chk small{font-size:12.5px;color:var(--sub)}.chk small a{color:var(--ac)}.chk p{margin:2px 0 7px;font-size:15px;line-height:1.7}
.st{margin-top:8px}.st summary{display:flex;align-items:center;gap:10px;color:var(--ink)}.st summary i{font-style:normal;width:23px;height:23px;border-radius:50%;background:var(--ac);color:var(--paper);font:700 13px/23px system-ui;text-align:center}.st summary::after{content:"開く"!important;margin-left:auto;color:var(--ac);font-size:13px}.st[open] summary::after{content:"閉じる"!important}.st .fig{max-width:330px}.one{justify-content:flex-end!important}'''
lab = dict(nav=1, last='physics-lab:last')
n = lambda *a: ' '.join('done:' + x if '#' not in x else 'q:' + x for x in a)
page = f'''<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex">
<title>運動の法則（見本）｜Physics Lab</title><link rel="stylesheet" href="../katex/katex.css"><link rel="stylesheet" href="../lab.css"><style>{CSS}</style>
<script>try{{var t=localStorage.getItem('physics-lab:theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}
window.LAB={json.dumps(lab)}</script></head>
<body class="nav" data-subject="phys" data-ch="sample-law">
<header class="bar"><a class="brand" href="../">PHYSICS LAB</a><span class="cn">4 運動方程式</span><nav class="tabs" aria-label="この章"><a href="/physics/formulas/#motion" data-g="f">覚える</a><a href="#def" data-g="u">理解する<span data-n="{n('ph-motion-law-def','ph-motion-law','ph-motion-law-int')}"></span></a><a href="#practice" data-g="p">解く<span data-n="{n('ph-motion-law#1','ph-motion-law#2','ph-motion-law#3')}"></span></a></nav><span class="sp"></span><a class="bt" href="../">全17章</a><button class="bt" id="theme" type="button">明暗</button></header>
<main class="book">{''.join(S)}</main>
<nav class="pager" aria-label="ページをめくる"><button id="pv" type="button">←</button><div id="mid"><div id="strip"></div><div id="where"></div></div><button id="nx" type="button">→</button></nav>
<script src="../katex/katex.js"></script><script src="../lab.js"></script></body></html>'''
(ROOT / 'chapters/sample-law.html').write_text(page); print(len(page) // 1024, 'KB', *bad, sep='\n')

#!/usr/bin/env python3
"""個人サイトの高校物理ノート（works/physics-notes/items）から、章ごとの内容ファイルを1回だけ取り出す。
取り出したあとは src/content/*.json が元データ。もう一度実行すると手直しが消えるので、既にあるファイルは飛ばす。
  python3 tools/extract_notes.py <個人サイトのフォルダ>
"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
src = Path(sys.argv[1]) / 'works/physics-notes'
s = (src / 'index.html').read_text()
site, _ = json.JSONDecoder().raw_decode(s[s.index('window.SITE=') + 12:])

def tex(h):
    h = re.sub(r'<span class="tx" data-d="1">(.*?)</span>', lambda m: r'\[' + m[1] + r'\]', h, flags=re.S)
    return re.sub(r'<span class="tx" data-d="0">(.*?)</span>', lambda m: r'\(' + m[1] + r'\)', h, flags=re.S)

def block(h, start):
    """start の位置の <div …> に対応する中身を返す"""
    d = 0
    for m in re.finditer(r'<(/?)div\b[^>]*>', h[start:]):
        d += -1 if m[1] else 1
        if d == 0:
            a = h.index('>', start) + 1
            return h[a:start + m.start()], start + m.end()
    raise ValueError

for u in site['units']:
    out = ROOT / 'src/content' / (u['id'][3:] + '.json')
    if out.exists():
        continue
    items = []
    for it in u['items']:
        h = (src / 'items' / (it['id'] + '.html')).read_text()
        h = tex(re.search(r'<article.*?</header>(.*?)<footer class="item-foot">', h, re.S)[1])
        d = dict(id=it['id'], tier=it['tier'], title=it['title'], focus='', body='', probs=[], tip='', warn='')
        m = re.search(r'<p class="focus"><b>着眼点</b>(.*?)</p>', h, re.S)
        d['focus'] = m[1]
        rest = h[:m.start()] + h[m.end():]
        for cls, kind in (('exs', '例'), ('drill', '問')):
            while f'<div class="{cls}">' in rest:
                i = rest.index(f'<div class="{cls}">')
                b, e = block(rest, i)
                for q in re.finditer(r'<div class="q"><span class="n">\d+</span><div>(.*?)</div></div><details><summary>.*?</summary><div class="a">(.*?)</div></details>', b, re.S):
                    d['probs'].append(dict(k=kind, q=q[1], a=q[2]))
                n = b.count('<details')
                assert n == len(re.findall(r'<div class="q">', b)), it['id']
                rest = rest[:i] + rest[e:]
        for cls in ('tip', 'warn'):
            while f'<div class="box {cls}">' in rest:
                i = rest.index(f'<div class="box {cls}">')
                b, e = block(rest, i)
                d[cls] += re.sub(r'^<b>.*?</b>', '', b)
                rest = rest[:i] + rest[e:]
        d['body'] = rest.strip()
        items.append(d)
    secs = [dict(name=x['name'], first=x['first']) for x in u.get('secs', [])]
    out.write_text(json.dumps(dict(id=u['id'], name=u['name'], group=u['group'], secs=secs, items=items), ensure_ascii=False, indent=1))
    print(out.name, len(items), sum(len(i['probs']) for i in items))

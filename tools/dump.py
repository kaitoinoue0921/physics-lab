#!/usr/bin/env python3
"""章の内容を読みやすい文字だけで出す（図や答えを点検するとき用）"""
import json, re, sys, html
from pathlib import Path
c = json.loads((Path(__file__).resolve().parent.parent / f'src/content/{sys.argv[1]}.json').read_text())
f = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s.replace('</li>', ' ／').replace('</tr>', ' ／'))).replace('\\mathrm', '').replace('\\ ', ' ').replace('\\(', '$').replace('\\)', '$')).strip()
for i in c['items']:
    print(f"## {i['id']} [{i['tier']}] {i['title']}\n着 {f(i['focus'])}\n文 {f(i['body'])}")
    for p in i['probs']: print(f" {p['k']} {f(p['q'])}\n   → {f(p['a'])}")
    for k in ('tip', 'warn'):
        if i[k]: print(f" {k} {f(i[k])}")

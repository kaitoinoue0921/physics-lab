#!/usr/bin/env python3
"""図を PNG にして目で確かめる（LibreOffice を使う）。python3 tools/preview.py kinem /tmp/out [4列]"""
import importlib, re, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'src/figs'))
import kit
CO = dict(red='#c2412d', blue='#2563a8', amb='#b06a00', grn='#2c7a4b', pur='#6b4aa3', ink='#1d2b3a', sub='#6d7b88', line='#d9dfe3', body='#e3ebf3', soft='#eef1ee', figbg='#ffffff')
mod, out = sys.argv[1], Path(sys.argv[2]); only = sys.argv[3:]
importlib.import_module(mod); out.mkdir(parents=True, exist_ok=True)
fs = []
for k, L in kit.FIGS.items():
    for i, (F, cap) in enumerate(L):
        for b in F.lint(): print(k, b)
        if only and k not in only: continue
        s = F.svg()
        s = re.sub(r'<text ([^>]*?) class="h"([^>]*)style="([^"]*)">(.*?)</text>', lambda m: f'<text {m[1]}{m[2]} style="fill:#fff;stroke:#fff;stroke-width:4">{m[4]}</text><text {m[1]}{m[2]} style="{m[3]}">{m[4]}</text>', s)
        s = re.sub(r'var\(--(\w+)\)', lambda m: CO[m[1]], s).replace('class="i"', 'font-style="italic" font-family="Liberation Serif"')
        s = s.replace('<svg class="fig" ', f'<svg xmlns="http://www.w3.org/2000/svg" width="{F.w*2}" height="{F.h*2}" font-family="IPAGothic" ', 1).replace('>', f'><rect width="{F.w}" height="{F.h}" fill="#fff"/>', 1)
        p = out / f'{k}-{i}.svg'; p.write_text(s); fs.append(p)
subprocess.run(['soffice', f'-env:UserInstallation=file://{out}/lo', '--headless', '--convert-to', 'png', '--outdir', str(out), *map(str, fs)], capture_output=True)
pngs = [str(p.with_suffix('.png')) for p in fs]
if pngs: subprocess.run(['montage', '-label', '%t', *pngs, '-tile', '3x', '-geometry', '640x+8+8', '-background', '#ccc', str(out / 'sheet.png')])
print(len(fs), 'figs', out / 'sheet.png')

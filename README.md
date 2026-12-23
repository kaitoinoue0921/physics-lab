# physics-lab
高校物理を、図と式と問題の見開きで学ぶサイト。https://kaitoinoue0921.github.io/physics-lab/

- `src/content/<章>.json` 文章・式・問題（個人サイトの高校物理ノートから取り出し、手直ししたもの）
- `src/figs/<章>.py` 図・章のとびら・追加の問題。`kit.py` が図の部品
- `python3 tools/build.py` で `chapters/`・`index.html`・`sitemap.xml` を作る（この3つは直接直さない）
- `python3 tools/preview.py <章> <出力先>` で図をPNGにして確かめる（LibreOffice）
- `tests/ui.cjs` は PC幅・スマホ幅で全見開きを開く検査（PRで自動）
- 「理解した」は個人サイトの高校物理ノートと同じ記録（`physics:done`）、問題の印は `physics-lab:q`

図の色：力＝赤、速度＝青、加速度＝橙、強調＝緑。

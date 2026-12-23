from kit import *
chapter('回っているものには、中心へ引く力がある。',
 [('向心力という名の力はない', '重力・張力・摩擦力・抗力の合力のうち、中心向きの成分が \\(m\\dfrac{v^2}{r}\\) になる。新しい矢印は描き足さない。'),
  ('立場を先に決める', '外から見るなら「中心向きの運動方程式」。一緒に回る人から見るなら「遠心力を入れたつりあい」。混ぜない。'),
  ('天体も同じ式', '人工衛星の「糸」は万有引力。\\(m\\dfrac{v^2}{r}=G\\dfrac{Mm}{r^2}\\) の1本から、速さも周期もケプラーの第3法則も出る。')],
 [('周期・回転数', 'ph-circ-omega'), ('カーブを曲がる・糸で回す', 'ph-circ-acc'), ('糸が斜めのまま水平に回る', 'ph-circ-cone'), ('一周するための速さ・面から離れる', 'ph-circ-vert'), ('加速する電車の中', 'ph-circ-inertial'), ('回る円板の上に置く', 'ph-circ-cf'),
  ('地表の何倍・高さ \\(h\\) での重力', 'ph-circ-gravity'), ('人工衛星の速さと周期', 'ph-circ-satellite'), ('近日点と遠日点・公転周期', 'ph-circ-kepler'), ('引力圏から脱出する', 'ph-circ-ugpe'), ('楕円軌道の速さ', 'ph-circ-ellipse'), ('赤道と極の重力の違い', 'ph-circ-rotation')])

@fig('ph-circ-omega', 230, cap='同じ角速度なら、外側ほど速い。半径が 2 倍の点は、同じ時間で 2 倍の長さの弧を進む。')
def _(F):
    x, y = 120, 116; F.c(x, y, 86, 'soft').c(x, y, 43, 'none', SUB, dash='5 4'); F.dot(x, y)
    F.l(x, y, x + 86, y, INK, 1.8); t = math.radians(50); F.l(x, y, x + 86 * cos(t), y - 86 * sin(t), INK, 1.8); F.arc(x, y, 22, 0, 50, lab='$ω$', lr=34, arrow=True)
    F.c(x + 43, y, 6).c(x + 86, y, 6); F.a(x + 43, y - 6, x + 43, y - 34, B, 2.8); F.a(x + 86, y - 6, x + 86, y - 62, B, 2.8); F.t(x + 40, y + 22, '$r$').t(x + 96, y + 22, '2$r$')
    F.t(234, 62, '1周 ＝ 2π ラジアン', INK, 's').t(234, 92, '1秒で $ω$ ラジアン回る', INK, 's').t(234, 126, '$v$ ＝ $rω$', B, 's', 17, True).t(234, 160, '$T$ ＝ 2π ÷ $ω$', G, 's', 17, True)

@fig('ph-circ-acc', 240, cap='速さが同じでも、向きが変われば速度は変わる。少し後の速度から前の速度を引くと、差は中心を向いている。これが向心加速度。')
def _(F):
    x, y, r = 112, 122, 80; F.c(x, y, r, 'none', SUB, dash='5 4').dot(x, y); F.t(x + 12, y + 18, '中心', SUB, z=13)
    for d, l in ((100, '$v$'), (55, "$v'$")):
        t = math.radians(d); px, py = x + r * cos(t), y - r * sin(t); F.c(px, py, 7); F.a(px + 7 * sin(t), py + 7 * cos(t), px + 62 * sin(t), py + 62 * cos(t), B, 3).t(px + 70 * sin(t) + 4, py + 70 * cos(t) - 2, l, B)
    t = math.radians(200); px, py = x + r * cos(t), y - r * sin(t); F.c(px, py, 7); F.a(px + 7 * cos(t + pi), py - 7 * sin(t + pi), px + 46 * cos(t + pi), py - 46 * sin(t + pi), A, 3.2).t(px + 34, py + 8, '$a$', A)
    ox, oy, k = 268, 120, 74; a1, a2 = math.radians(10), math.radians(-35); p1, p2 = (ox + k * cos(a1), oy - k * sin(a1)), (ox + k * cos(a2), oy - k * sin(a2)); F.a(ox, oy, *p1, B, 3).t(p1[0] - 26, p1[1] - 6, '$v$', B); F.a(ox, oy, *p2, B, 3).t(ox + 22, oy + 38, "$v'$", B); F.a(*p1, *p2, A, 3.2).t(p1[0] + 4, oy + 26, '変化', A, 's', 13)
    F.t(310, 216, '$a$ ＝ $v$^{2} ÷ $r$', A, b=True, z=16); F.t(300, 56, '速度の矢印をそろえる', SUB, z=13)

@fig('ph-circ-cone', 260, cap='縦はつりあい、横は円運動。同じ張力 \\(T\\) を、縦の役目と横の役目に分けて使う。半径は糸の長さではなく、横の幅。')
def _(F):
    x0, y0, L = 146, 28, 164; t = math.radians(50); x, y = x0 + L * sin(t), y0 + L * cos(t); F.floor(90, 170, y0, up=True); F.d(x0, y0, x0, y + 20); F.l(x0, y0, x, y, INK, 1.8); F.el(x0, y, L * sin(t), 24, 'none', SUB, 1.6, dash='5 4'); F.arc(x0, y0, 34, 270, 320, lab='$θ$', lr=48)
    F.c(x, y, 10); k = 88; F.a(x - 8 * sin(t), y - 8 * cos(t), x - k * sin(t), y - k * cos(t), R, 3).t(x - 62, y - 66, '$T$', R, 's'); F.a(x, y + 10, x, y + 10 + 46, R, 3).t(x + 10, y + 52, '$mg$', R, 's')
    F.a(x, y - 10, x, y - k * cos(t), A, 2.6).t(x + 10, y - 44, '$T$ cos $θ$', A, 's'); F.a(x - 10, y, x - k * sin(t), y, A, 2.6).t(x - 46, y + 20, '$T$ sin $θ$', A); F.t(x0 - 4, y - 8, '$L$ sin $θ$', SUB, 'e', 13)
    F.t(322, 24, '縦 $T$cos $θ$ ＝ $mg$', INK, z=13).t(322, 48, '横 $T$sin $θ$ ＝ $mrω$^{2}', INK, z=13)

@fig('ph-circ-vert', 280, cap='最高点では、重力も中心を向く。遅すぎると重力だけで曲がりすぎ、糸がたるむ。ぎりぎりは \\(T=0\\)、つまり重力だけで回る速さ。')
def _(F):
    x, y, r = 130, 146, 92; F.c(x, y, r, 'none', SUB, dash='5 4').dot(x, y); F.l(x, y, x, y - r, INK, 1.8); F.l(x, y, x, y + r, INK, 1.4)
    F.c(x, y - r, 9).c(x, y + r, 9); F.a(x - 9, y - r, x - 66, y - r, B, 3).t(x - 60, y - r - 10, '$v$', B); F.a(x + 9, y + r, x + 92, y + r, B, 3).t(x + 80, y + r - 10, '$v_0$', B); F.a(x - 5, y - r + 8, x - 5, y - r + 48, R, 3).t(x - 14, y - r + 48, '$T$', R, 'e'); F.a(x + 5, y - r + 8, x + 5, y - r + 48, R, 3).t(x + 14, y - r + 48, '$mg$', R, 's')
    F.t(250, 58, '最高点（中心向き）', SUB, 's', 13).t(250, 84, '$mv$^{2}/$L$ ＝ $T$ ＋ $mg$', INK, 's').t(250, 112, '$T$ ≧ 0 → $v$^{2} ≧ $gL$', R, 's', b=True); F.t(250, 160, 'エネルギー保存', SUB, 's', 13).t(250, 186, '$v_0$^{2} ＝ $v$^{2} ＋ 4$gL$', INK, 's').t(250, 216, '$v_0$^{2} ≧ 5$gL$', G, 's', b=True, z=16)

@fig('ph-circ-inertial', 270, cap='同じおもりを、外からと中から見る。外では「合力が加速させる」、中では「慣性力とつりあう」。式を移項しただけで、同じ答えになる。')
def _(F):
    F.l(200, 16, 200, 256, LINE, 1.4); t = math.radians(24)
    for x0, l, s in ((100, '地面から見る', 0), (300, '電車の中から見る', 1)):
        F.t(x0, 22, l, SUB, b=True); F.r(x0 - 78, 40, 156, 146, 'soft'); hx, hy = x0 + 26, 40; L = 74; x, y = hx - L * sin(t), hy + L * cos(t); F.d(hx, hy, hx, hy + 90); F.l(hx, hy, x, y, INK, 1.8); F.c(x, y, 9)
        F.a(x + 8 * sin(t), y - 8 * cos(t), x + 50 * sin(t), y - 50 * cos(t), R, 3).t(x + 6, y - 38, '$T$', R, 'e'); F.a(x, y + 9, x, y + 52, R, 3).t(x + 8, y + 54, '$mg$', R, 's')
        if s: F.a(x - 9, y, x - 34, y, P, 3).t(x - 32, y - 12, '$ma$', P, 'm')
        F.arc(hx, hy, 34, 246, 270, lab='$θ$', lr=48, z=13)
    F.a(70, 204, 130, 204, A, 3).t(140, 209, '$a$', A, 's'); F.t(100, 240, '$T$ sin $θ$ ＝ $ma$', INK).t(300, 214, 'おもりは静止', SUB, z=13).t(300, 240, '$T$ sin $θ$ − $ma$ ＝ 0', INK)

@fig('ph-circ-cf', 240, cap='円板の上の人には、物体は止まって見える。中心へ引く摩擦力と、外向きの遠心力がつりあっている。速く回すほど遠心力が増え、上限 \\(\\mu mg\\) を超えると滑る。')
def _(F):
    x, y = 200, 110; F.el(x, y, 170, 62, 'soft'); F.dot(x, y); F.t(x - 6, y - 12, '中心', SUB, z=13); F.box(290, 118, 30, 22); F.a(274, 108, 222, 108, R, 3).t(240, 98, '摩擦力', R, z=13); F.a(306, 108, 362, 108, P, 3).t(344, 96, '遠心力 $mrω$^{2}', P, z=13)
    F.path('M70 150Q110 186 200 188', A, 2.6); F.head(204, 188, 0, A); F.t(120, 200, '$ω$', A); F.t(200, 228, '$mrω$^{2} ≦ $μmg$ の間は一緒に回る', INK, b=True)

@fig('ph-circ-gravity', 230, cap='引力は、中心からの距離で決まる。地表は 0 ではなく \\(R\\)。地表から \\(R\\) だけ上がると距離は 2 倍、引力は 1/4。')
def _(F):
    x, y, R0 = 70, 116, 44; F.c(x, y, R0, 'soft'); F.dot(x, y); F.t(x, y + 20, '$M$')
    for k, l in ((1, '$mg$'), (2, '$mg$/4'), (3, '$mg$/9')):
        px = x + R0 * k + (8 if k == 1 else 0); F.c(px, y, 8); L = 0
        F.d(x + R0 * k, y + 14, x + R0 * k, y + 60) ; F.t(x + R0 * k, y + 76, ('$R$', '2$R$', '3$R$')[k - 1], SUB)
    p = Plot(F, (232, 40, 372, 180), (0, 4.6), (0, 1.15), '$r$', '引力', xt=[(1, '$R$'), (2, '2$R$'), (3, '3$R$')], yt=[(1, '$mg$')]); p.f(lambda r: 1 / r / r, 1, 4.5, R, 3); p.dot(1, 1).dot(2, .25).dot(3, 1 / 9); p.t(2, .25, '1/4', R, 's', 6, -8).t(3, 1 / 9, '1/9', R, 's', 6, -8)

@fig('ph-circ-satellite', 250, cap='外側の衛星ほど引力が弱く、ゆっくりでないと軌道から飛び出してしまう。そのうえ道のりも長いので、周期は大きくのびる。')
def _(F):
    x, y = 116, 124; F.c(x, y, 24, 'soft').t(x, y + 5, '地球', z=13, halo=False); F.c(x, y, 44, 'none', SUB, 1.4, dash='4 4').c(x, y, 98, 'none', SUB, 1.4, dash='4 4'); F.c(x + 44, y, 7).c(x + 98, y, 7); F.a(x + 44, y - 7, x + 44, y - 74, B, 3); F.a(x + 98, y - 7, x + 98, y - 40, B, 3); F.a(x + 91, y, x + 74, y, R, 2.6, s=7); F.a(x + 37, y, x + 26, y, R, 3, s=7) if False else None
    F.t(x + 52, y - 60, '速い', B, 's', 13).t(x + 106, y - 28, '遅い', B, 's', 13)
    F.t(256, 58, '半径 4 倍にすると', SUB, 's').t(256, 92, '速さ $v$ … 1/2 倍', B, 's', b=True).t(256, 118, '道のり …… 4 倍', INK, 's').t(256, 144, '周期 $T$ … 8 倍', G, 's', b=True); F.t(300, 196, '$v$ ＝ √($GM$/$r$)', INK, z=15)

@fig('ph-circ-kepler', 240, cap='同じ時間に掃く扇形の面積はどこでも同じ。太陽に近い所は扇形が短いので、その分だけ幅を広く、つまり速く進む。')
def _(F):
    a, b = 160, 104; c = sqrt(a * a - b * b); x, y = 190, 118; sx = x - c; F.el(x, y, a, b, 'none', INK, 1.8)
    P_ = lambda E: (x + a * cos(E), y - b * sin(E))
    e = c / a; M = lambda E: E + e * sin(E)  # 焦点が左なので近日点は左（E=π）
    def solve(m):
        lo, hi = -10., 10.
        for _ in range(60):
            q = (lo + hi) / 2
            if q + e * sin(q) < m: lo = q
            else: hi = q
        return lo
    dm = .32
    for m0, cc in ((0, A), (pi, B)):
        pts = [P_(solve(m0 - dm + 2 * dm * i / 20)) for i in range(21)]; F.pg([(sx, y)] + pts, cc, cc, 1.4, op=.28)
    F.dot(sx, y, A, 8); F.t(sx + 4, y + 28, '太陽', INK, z=13); F.t(x - a + 8, y - 90, '速い', B, 'm') ; F.t(x + a + 12, y - 40, '遅い', A, 's', 13); F.t(230, y + 34, '面積は等しい', G, b=True); F.a(x - a, y - 14, x - a, y + 34, B, 0.1) if False else None
    F.dim(sx, 14, x + a, 14, '', c=SUB) if False else None; F.t(sx - 18, y - 12, '$r_1$', INK, z=13).t(270, y - 8, '$r_2$', INK, z=13)

@fig('ph-circ-ugpe', 240, cap='位置エネルギーは、深い井戸の底ほど低い。運動エネルギーで水面（0）まで登れれば、戻ってこない。地表の深さがちょうど脱出に必要な分。')
def _(F):
    p = Plot(F, (60, 40, 370, 210), (0, 6), (-1.15, .15), '$r$', '$U$', xly=-8); p.f(lambda r: -1 / r, 1, 5.9, INK, 3); p.F.d(p.X(1), p.Y(0), p.X(1), p.Y(-1)); p.t(1, 0, '$R$', dy=-8); F.dot(p.X(1), p.Y(-1), R, 6); p.t(1.15, -1.03, '地表 −$GMm$/$R$', INK, 's', 6)
    F.a(p.X(.62), p.Y(-1), p.X(.62), p.Y(0), B, 3.2).t(p.X(.62) + 2, p.Y(-.5), '', B); F.t(p.X(.54), p.Y(-.42), '½$mv$^{2}', B, 'e', 13) if False else p.t(2.1, -.22, 'ここまで登れば脱出（$E$ ≧ 0）', B, 's', 0, -0, 13) if False else None
    p.t(2.5, -.62, '½$mv$^{2} ≧ $GMm$/$R$', B, 's', b=True).t(2.5, -.8, '$v$ ≧ √(2$gR$)', G, 's', b=True)

@fig('ph-circ-ellipse', 230, cap='近い点で速く、遠い点で遅い。2つの点だけは速度が中心への線と直角なので、面積速度の式が \\(r_1v_1=r_2v_2\\) と簡単になる。')
def _(F):
    a = 144; e = .5; b = a * sqrt(1 - e * e); x, y = 200, 116; sx = x - a * e; b *= .8; F.el(x, y, a, b, 'none', INK, 1.8); F.c(sx, y, 13, 'soft').t(sx, y + 5, '$M$', z=13, halo=False)
    F.d(x - a, y, sx - 14, y).d(sx + 14, y, x + a, y); F.c(x - a, y, 7).c(x + a, y, 7); F.a(x - a, y - 7, x - a, y - 88, B, 3).t(x - a + 10, y - 82, '$v_1$', B, 's'); F.a(x + a, y + 7, x + a, y + 35, B, 3).t(x + a + 10, y + 36, '$v_2$', B, 's'); F.dim(x - a, y + 26, sx, y + 26, '$r$', 0, 18); F.dim(sx, y + 26, x + a, y + 26, '3$r$', 0, 18); F.d(sx, y + 14, sx, y + 34); F.t(200, 60, '$rv_1$ ＝ 3$rv_2$', G, b=True, z=16)

@fig('ph-circ-rotation', 230, cap='遠心力は回転軸からの距離に比例するので、赤道で最大、極で 0。重力（合力）は赤道でわずかに小さく、中間の緯度では中心から少しずれた向きになる。')
def _(F):
    x, y, r = 130, 118, 80; F.c(x, y, r, 'soft'); F.d(x, y - r - 22, x, y + r + 16); F.d(x - r, y, x + r + 80, y); F.dot(x, y, INK, 3)
    F.a(x + r, y, x + r - 58, y, R, 3).t(x + r - 44, y - 10, '万有引力', R, 'm', 13); F.a(x + r, y, x + r + 32, y, P, 3).t(x + r + 20, y - 12, '遠心力', P, 's', 13)
    t = math.radians(45); px, py = x + r * cos(t), y - r * sin(t); F.a(px, py, px - 50 * cos(t), py + 50 * sin(t), R, 3); F.a(px, py, px + 22, py, P, 3); F.dot(x, y - r, INK, 5); F.t(x + 10, y - r - 10, '極：遠心力 0', INK, 's', 13); F.t(238, 180, '赤道 $Rω$^{2} ≒ 0.034 m/s²', INK, 's', 13).t(238, 204, '$g$ の 0.3 % ほど', SUB, 's', 13)

prob('ph-circ-omega', r'回転する円板の、中心から \(0.10\ \mathrm{m}\) の点の速さが \(0.40\ \mathrm{m/s}\) だった。中心から \(0.25\ \mathrm{m}\) の点の速さは。', r'\(\omega=0.40/0.10=4.0\ \mathrm{rad/s}\) は共通。\(0.25\times4.0=1.0\)<br><b>\(1.0\ \mathrm{m/s}\)</b>')
prob('ph-circ-cone', r'円錐振り子を速く回していくと、糸と鉛直のなす角 \(\theta\) はどうなるか。\(90^\circ\) になることはあるか。', r'\(\cos\theta=\dfrac{g}{L\omega^2}\) より、\(\omega\) が大きいほど \(\theta\) は<b>大きくなる</b>。\(T\cos\theta=mg\) を満たす必要があるので、<b>\(90^\circ\) にはならない</b>')
prob('ph-circ-cf', r'質量 \(0.10\ \mathrm{kg}\) の物体が、半径 \(0.50\ \mathrm{m}\) の円周上を \(3.0\ \mathrm{m/s}\) で回っている。一緒に回る人から見た遠心力の大きさと向きは。', r'\(0.10\times\dfrac{3.0^2}{0.50}=1.8\)<br><b>\(1.8\ \mathrm{N}\)、中心から外向き</b>')
prob('ph-circ-ugpe', r'地表から打ち上げた物体が、地表から高さ \(R\)（地球の半径）まで達して止まった。打ち上げの速さを \(g,R\) で表せ。', r'\(\frac12v^2-gR=-\dfrac{gR^2}{2R}\) より \(\frac12v^2=\frac12gR\)<br><b>\(v=\sqrt{gR}\)</b>（\(mgh\) で計算した \(\sqrt{2gR}\) とは合わない）')
prob('ph-circ-ellipse', r'例題1の人工衛星の公転周期は、半径 \(r\) の円軌道の周期の何倍か。', r'半長軸は \(\dfrac{r+3r}{2}=2r\)。\(T\propto a^{3/2}\) より \(2^{3/2}=2\sqrt2\)<br><b>\(2\sqrt2\fallingdotseq2.8\) 倍</b>')
prob('ph-circ-rotation', r'赤道上の物体が受ける遠心力が、万有引力と等しくなる自転周期を求めよ。\(R=6.4\times10^6\ \mathrm{m}\)、\(g=9.8\ \mathrm{m/s^2}\)、\(\pi=3.14\) とする。', r'\(R\omega^2=g\) より \(T=2\pi\sqrt{\dfrac Rg}=6.28\times808=5.07\times10^3\)<br><b>\(5.1\times10^3\ \mathrm{s}\)</b>（地表すれすれの人工衛星の周期と同じ）')

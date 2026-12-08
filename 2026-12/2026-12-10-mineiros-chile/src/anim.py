# ============================================================ animação
f_end = int(math.ceil(TOTAL * FPS)) + 1
HIDE = Vector((0, 0, -5000))
LA = wt(5, 'Lá')                       # "Lá em cima, as sondas erram..."
S7B = wt(7, 'Eles')                    # "Eles ainda esperam mais 52 dias..."
EXPK = ((0, 0.85), (s2, 1.0), (s3, 0.55), (s4, 0.8), (LA, 1.0), (s6, 0.85), (s7, 1.05), (S7B, 0.95), (s8, 0.75))
EXP = S.view_settings
for t, e in EXPK:
    EXP.exposure = e; EXP.keyframe_insert('exposure', frame=F(t))
set_interp(S, 'CONSTANT')

# hastes das sondas que erram: descem uma depois da outra (a partir de "Lá em cima")
for k, (rod, zend) in enumerate(DR):
    t0 = LA + k * 1.1; t1 = t0 + 2.6
    for f in range(1, f_end + 1, 2):
        t = (f - 1) / FPS
        u = ease_io((t - t0) / (t1 - t0)); depth = max(0.01, -zend * u)
        if t >= s7: depth = 0.01
        rod.scale = (1, 1, depth); rod.keyframe_insert('scale', frame=f)
    set_interp(rod, 'LINEAR')
# sonda que acerta: atravessa o teto no regancho 2 e depois sobe
W0, W1, W2 = s6 + 0.2, s6 + 2.6, s6 + 4.2
for f in range(1, f_end + 1, 2):
    t = (f - 1) / FPS
    if t < W0: d = max(0.01, 640 * ease_io((t - LA - 2.0) / 6.0))
    elif t < W1: d = 640 + (-ZR - 5.0 - 640) * ease_io((t - W0) / (W1 - W0))
    elif t < W2: d = -ZR - 5.0 + 0.8
    else: d = max(0.01, (-ZR - 4.2) * (1 - ease_io((t - W2) / 3.0)))
    if t >= s7: d = 0.01
    WROD.scale = (1, 1, d); WROD.keyframe_insert('scale', frame=f)
set_interp(WROD, 'LINEAR')

# broca com bilhete na superfície: abertura (subindo) e revelação (já fora)
for f in range(1, f_end + 1, 2):
    t = (f - 1) / FPS
    if t < s2: z = 0.35 + 0.9 * ease_io(t / 4.0)
    elif s7 <= t < S7B: z = 1.0 + 0.4 * ease_io((t - s7) / 2.0)
    else: z = None
    if z is None: BIT.location = HIDE
    else: BIT.location = BITPOS + Vector((0, 0, z)); BIT.rotation_euler = (0, 0, 0.0)
    BIT.keyframe_insert('location', frame=f); BIT.keyframe_insert('rotation_euler', frame=f)
set_interp(BIT, 'LINEAR')

# poço e cápsula Fênix (revelação, segunda metade)
CAPT0, CAPT1 = S7B + 0.4, s8 - 0.6
for f in range(1, f_end + 1, 2):
    t = (f - 1) / FPS
    if t < S7B: SHAFT.location.z = -5000; CAP.location = HIDE
    else:
        SHAFT.location.z = ZR / 2 + 3
        u = ease_io((t - CAPT0) / (CAPT1 - CAPT0)); CAP.location = (RX - 3, FY - 0.9, ZR + 0.2 + (-ZR + 0.5) * u)
    SHAFT.keyframe_insert('location', frame=f); CAP.keyframe_insert('location', frame=f)
set_interp(SHAFT, 'CONSTANT'); set_interp(CAP, 'LINEAR')

# desabamento no túnel
for b, home, dl in BOULD:
    for f in range(1, f_end + 1, 2):
        t = (f - 1) / FPS
        tt = t - (s3 + 1.6 + dl)
        if t < s3 or t >= s4: b.location = HIDE
        elif tt < 0: b.location = home
        else:
            z = max(home.z - 4.9 * tt * tt * 3.0, 0.1 + (home.z - 12) * 0.08)
            b.location = (home.x, home.y, z)
        b.keyframe_insert('location', frame=f)
    set_interp(b, 'LINEAR')

V3 = lambda v: tuple(v)
def dense(t0, t1, fpos, ftgt, lens, step=0.5):
    n = max(7, int((t1 - t0) / step)); return [(t0 + (t1 - t0) * k / n, V3(fpos(t0 + (t1 - t0) * k / n)), V3(ftgt(t0 + (t1 - t0) * k / n)), lens) for k in range(n + 1)]

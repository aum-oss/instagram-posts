# ============================================================ animação
def key(o, path, t, val):
    setattr(o, path, val); o.keyframe_insert(path, frame=F(t))
def parent_keep(ch, par):
    mw = ch.matrix_world.copy(); ch.parent = par; ch.matrix_world = mw
f_end = int(math.ceil(TOTAL * FPS)) + 1
T_NOV = wt(2, 'Novembro'); T_CARG = wt(2, 'cargueiro'); T_TORP = wt(2, 'torpedos'); T_AFUN = wt(2, 'afunda')
T_SO = wt(2, 'Só'); T_POON = wt(2, 'Poon'); T_VIU = wt(3, 'viu'); T_FOI = wt(3, 'foi')
T_50 = wt(4, '50'); T_133 = wt(4, '133'); T_ACAB = wt(5, 'acabou'); T_PESC = wt(5, 'pescou'); T_CACOU = wt(5, 'caçou')
T_CHUVA = wt(5, 'chuva'); T_CORR = wt(6, 'corrente'); T_KM = wt(6, '1.200'); T_TRES = wt(7, 'três'); T_ENC = wt(7, 'encontraram')
T_SAL = wt(7, 'Salinópolis'); T_ELE = wt(7, 'Ele'); T_ANDAR = wt(7, 'conseguiu'); T_QUANDO = wt(7, 'Quando'); T_ESP = wt(7, 'Espero')

for t, c in ((0, DAY), (s2, NIGHT), (s4, DAY), (T_CHUVA - 0.6, STORM), (s6, MAPBG), (s7, DUSK), (s8, DAY)):
    w.color = c; w.keyframe_insert('color', frame=F(t))
set_interp(w, 'CONSTANT')

# jangada balança (tudo preso a ela)
for o in SUPPLY + [POON, ROD, LINEO, BUCKET, BWATER]: parent_keep(o, RAFT)
for f in range(1, f_end + 1, 3):
    t = (f - 1) / FPS
    RAFT.rotation_euler = (0.05 * math.sin(t * 1.3), 0.04 * math.sin(t * 0.9 + 1), 0.15 * math.sin(t * 0.13))
    RAFT.location = (0, 0, 0.05 * math.sin(t * 1.7))
    RAFT.keyframe_insert('rotation_euler', frame=f); RAFT.keyframe_insert('location', frame=f)
set_interp(RAFT, 'LINEAR')
# suprimentos somem quando a comida acaba
for o in SUPPLY:
    key(o, 'scale', 0, (1, 1, 1)); key(o, 'scale', T_ACAB, (1, 1, 1)); key(o, 'scale', T_ACAB + 0.4, (0, 0, 0))
# vara de pesca só na cena de pesca
for o in (ROD, LINEO):
    key(o, 'scale', 0, (0, 0, 0)); key(o, 'scale', T_PESC - 0.3, (0, 0, 0)); key(o, 'scale', T_PESC, (1, 1, 1))
    key(o, 'scale', s6, (1, 1, 1)); key(o, 'scale', s6 + 0.01, (0, 0, 0))
# balde enche com a chuva
key(BWATER, 'location', 0, (0.85, 0.75, 0.2)); key(BWATER, 'location', T_CHUVA, (0.85, 0.75, 0.2)); key(BWATER, 'location', s6, (0.85, 0.75, 0.46))
# chuva
for k, o in enumerate(RAINS):
    x0, y0 = o.location.x, o.location.y; ph = random.random()
    for f in range(1, f_end + 1, 2):
        t = (f - 1) / FPS
        if T_CHUVA - 0.6 <= t < s6:
            u = (ph + t * 1.6) % 1; o.location = (x0, y0, 6.5 - u * 6.3)
        else:
            o.location = (x0, y0, -50)
        o.keyframe_insert('location', frame=f)
    set_interp(o, 'LINEAR')
# gaivota voa em volta
gb, gl, gr = GULL
for f in range(1, f_end + 1, 2):
    t = (f - 1) / FPS
    if T_CACOU - 0.3 <= t < T_CHUVA - 0.6:
        a = (t - T_CACOU) * 1.4; p = (2.6 * math.cos(a) + 0.5, 2.6 * math.sin(a) + 1.0, 2.6 + 0.3 * math.sin(t * 3))
    else:
        p = (0, 0, -60); a = 0
    flap = 0.5 * math.sin(t * 14)
    gb.location = p; gb.rotation_euler = (0, 0, a + math.pi)
    gl.location = (p[0], p[1], p[2]); gr.location = (p[0], p[1], p[2])
    gl.rotation_euler = (0, flap, a + math.pi); gr.rotation_euler = (0, -flap, a + math.pi)
    for o in (gb, gl, gr): o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
for o in (gb, gl, gr): set_interp(o, 'LINEAR')
for o in (gl, gr):   # asas com origem no corpo
    for v in o.data.vertices: pass

# naufrágio
for k, o in enumerate(TORP):
    p = o.location.copy()
    key(o, 'location', 0, (p.x, -220, 0.05)); key(o, 'location', T_CARG + 0.4, (p.x, -220, 0.05)); key(o, 'location', T_TORP + 0.5 + k * 0.25, (p.x, -8, 0.05))
    key(o, 'scale', T_TORP + 0.45 + k * 0.25, (1, 1, 1)); key(o, 'scale', T_TORP + 0.55 + k * 0.25, (0, 0, 0))
    set_interp(o, 'LINEAR')
for k, o in enumerate(BOOM):
    t0 = T_TORP + 0.5 + k * 0.25
    key(o, 'scale', 0, (0, 0, 0)); key(o, 'scale', t0, (0, 0, 0)); key(o, 'scale', t0 + 0.5, (7, 7, 6)); key(o, 'scale', t0 + 1.4, (0, 0, 0))
for o in [SHIP] + SHIP_WIN:
    p = o.location.copy(); r = o.rotation_euler.copy()
for o in SHIP_WIN: parent_keep(o, SHIP)
def rel(o): b = o.location.copy(); return lambda dx, dy, dz: (b.x + dx, b.y + dy, b.z + dz)
RS, RH, RSUB, RB = rel(SHIP), rel(HEADW), rel(SUBO), rel(BOAT)
key(SHIP, 'location', 0, RS(0, 0, 0)); key(SHIP, 'rotation_euler', 0, (0, 0, 0))
key(SHIP, 'location', T_AFUN, RS(0, 0, 0)); key(SHIP, 'rotation_euler', T_AFUN, (0, 0, 0))
key(SHIP, 'location', T_SO, RS(0, 0, -16)); key(SHIP, 'rotation_euler', T_SO, (0.25, -0.12, 0))
# náufrago e submarino
key(HEADW, 'location', 0, RH(0, 0, -20)); key(HEADW, 'location', T_SO - 0.05, RH(0, 0, -20)); key(HEADW, 'location', T_SO, RH(0, 0, 0))
for f in range(int(F(T_SO)), int(F(s4)) + 1, 4):
    t = (f - 1) / FPS; HEADW.location = RH(0, 0, 0.08 * math.sin(t * 2)); HEADW.keyframe_insert('location', frame=f)
key(SUBO, 'location', 0, RSUB(0, 0, -12)); key(SUBO, 'location', s3 - 0.4, RSUB(0, 0, -12)); key(SUBO, 'location', s3 + 0.3, RSUB(0, 0, 0))
key(SUBO, 'location', T_FOI, RSUB(0, 0, 0)); key(SUBO, 'location', s4, RSUB(-70, -25, 0))
set_interp(SUBO, 'LINEAR')

# mapa: rota aparece ponto a ponto
for k, d in enumerate(DASH):
    t0 = T_CORR + k * (T_KM + 0.6 - T_CORR) / len(DASH)
    key(d, 'scale', 0, (0, 0, 0)); key(d, 'scale', t0, (0, 0, 0)); key(d, 'scale', t0 + 0.12, (1, 1, 1))
    set_interp(d, 'CONSTANT')
for k in range(int(s6), int(s7) + 1):
    key(WMARK, 'scale', k, (1, 1, 1)); key(WMARK, 'scale', k + 0.5, (1.4, 1.4, 1))
key(SMARK, 'scale', 0, (0, 0, 0)); key(SMARK, 'scale', T_KM, (0, 0, 0)); key(SMARK, 'scale', T_KM + 0.3, (1.6, 1.6, 1))

# resgate: barco chega na jangada
for o in FISHERS: parent_keep(o, BOAT)
key(BOAT, 'location', 0, RB(0, -45, 0)); key(BOAT, 'location', s7, RB(0, -45, 0)); key(BOAT, 'location', T_ENC + 0.8, RB(0, -14, 0))
set_interp(BOAT, 'LINEAR')
p0 = WALKER.location.copy()
key(WALKER, 'location', T_ELE, (p0.x, 50, p0.z)); key(WALKER, 'location', T_QUANDO, (p0.x, 56, p0.z)); set_interp(WALKER, 'LINEAR')

# ------------------------------------------------------------ câmera
bpy.ops.object.camera_add(); cam = bpy.context.object; S.camera = cam
cam.data.sensor_fit = 'VERTICAL'; cam.data.clip_start = 0.05; cam.data.clip_end = 9000
bpy.ops.object.empty_add(); tgt = bpy.context.object
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
F0 = FOL[0]
MCX = MX - 19
SEGS = [
    [(0.0, (0, -9, 12), (0, 0, 0.2), 30), (F0, (0, -26, 52), (0, 0, 0), 30)],
    [(s2, (NX - 20, -115, 10), (NX, 0, 1), 28), (T_TORP - 1.5, (NX - 12, -120, 11), (NX, 0, 1), 28)],
    [(T_TORP - 1.5, (NX - 70, -140, 28), (NX, -40, 0), 28), (T_AFUN, (NX - 60, -130, 24), (NX, -25, 1), 28)],
    [(T_AFUN, (NX - 25, -95, 10), (NX, 0, 1), 30), (T_SO, (NX - 22, -90, 9), (NX, 0, -2), 30)],
    [(T_SO, (NX - 14, -54, 3.5), (NX - 5, -41, 0.4), 30), (s3, (NX - 12, -52, 3.2), (NX - 5, -41, 0.4), 32)],
    [(s3, (NX + 4, -32, 9), (NX - 28, -62, 2), 26), (s4, (NX + 6, -30, 10), (NX - 40, -75, 2), 26)],
    [(s4, (-1.5, -7.5, 4.2), (0, 0.4, 0.6), 28), (s5, (1.8, -6.8, 3.8), (0, 0.4, 0.6), 28)],
    [(s5, (-4.5, -4.8, 3.0), (0.5, 0.8, 0.9), 26), (T_CHUVA - 0.6, (-4.0, -5.5, 3.2), (0.5, 0.8, 0.9), 26), (s6, (-5.0, -7.5, 4.2), (0.3, 0.5, 0.7), 26)],
    [(s6, (MX, -23, MZ + 215), (MX, -20, MZ), 25), (s7, (MX, -23, MZ + 205), (MX, -20, MZ), 25)],
    [(s7, (BX + 26, -42, 8), (BX + 3, -10, 0.6), 28), (T_TRES, (BX + 22, -38, 7), (BX + 3, -12, 0.6), 28)],
    [(T_TRES, (BX + 22, -34, 8), (BX + 1.5, -10, 1.0), 28), (T_ELE, (BX + 20, -31, 7.5), (BX + 1.5, -10, 1.0), 28)],
    [(T_ELE, (BX + 12, 36, 3.0), (BX + 4, 55, 1.4), 30), (T_QUANDO, (BX + 11, 40, 3.0), (BX + 4, 58, 1.4), 30)],
    [(T_QUANDO, (BX - 25, -35, 13), (BX, 60, 3), 26), (s8, (BX - 20, -28, 11), (BX, 60, 3), 26)],
    [(s8, (0, -30, 60), (0, 0, 0), 30), (TOTAL + 0.5, (0, -38, 90), (0, 0, 0), 30)],
]
def lerp(a, b, u): return tuple(x + (y - x) * u for x, y in zip(a, b))
starts = [sg[0][0] for sg in SEGS]
for f in range(1, f_end + 1):
    t = (f - 1) / FPS
    k = max(i for i, s in enumerate(starts) if s <= t + 1e-6)
    ks = SEGS[k]
    if t >= ks[-1][0]: p, g, l = ks[-1][1], ks[-1][2], ks[-1][3]
    else:
        j = max(i for i, kk in enumerate(ks) if kk[0] <= t)
        a, b = ks[j], ks[j + 1]
        u = ease_io((t - a[0]) / (b[0] - a[0]))
        p, g = lerp(a[1], b[1], u), lerp(a[2], b[2], u); l = a[3] + (b[3] - a[3]) * u
    cam.location = p; cam.keyframe_insert('location', frame=f)
    tgt.location = g; tgt.keyframe_insert('location', frame=f)
    cam.data.lens = l; cam.data.keyframe_insert('lens', frame=f)
for o in (cam, tgt): set_interp(o, 'LINEAR')
set_interp(cam.data, 'LINEAR')

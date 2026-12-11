# ============================================================ animação
from mathutils import Vector
def key(o, path, t, val):
    setattr(o, path, val); o.keyframe_insert(path, frame=F(t))
def mkey(m, t, rgb):
    m.diffuse_color = (*rgb, 1); m.keyframe_insert('diffuse_color', frame=F(t))
HIDE = (0, 0, -500)
T_TOK = wt(2, 'Tokaimura'); T_TRES = wt(2, 'Três'); T_LIM = wt(2, 'limite'); T_16 = wt(2, '16')
T_SET = wt(3, 'sétimo'); T_CLAR = wt(4, 'clarão'); T_OS3 = wt(5, 'Os'); T_NP = wt(5, 'parou')
T_ALG = wt(6, 'alguém'); T_VOL = wt(7, 'voluntários'); T_DREN = wt(7, 'drenar'); T_FIN = wt(7, 'finalmente')
f_end = int(math.ceil(TOTAL * FPS)) + 1

for t, c in ((0, LAB), (s2, SKY), (T_TRES, LAB), (s6, NIGHTC), (T_DREN, LAB), (T_FIN, DAWN), (s8, SKY)):
    w.color = c; w.keyframe_insert('color', frame=F(t))
set_interp(w, 'CONSTANT')
EXP = S.view_settings
for t, e in ((0, 0.55), (s2, 0.6), (T_TRES, 0.55), (s6, 0.35), (T_DREN, 0.5), (T_FIN, 0.5), (s8, 0.62)):
    EXP.exposure = e; EXP.keyframe_insert('exposure', frame=F(t))
set_interp(S, 'CONSTANT')

# clarão azul e sala tingida
for m, normal, flash, after in ((WALL, hexc('c9ccc8'), hexc('9fe6ff'), hexc('6f9fc4')), (FLOOR, hexc('8e958f'), hexc('6fb8e8'), hexc('5f7f9a')),
                               (SOL, hexc('c9d65a'), hexc('e8fbff'), hexc('7fe0ff')), (STEEL, hexc('a7b0ba'), hexc('d8f4ff'), hexc('8fb4cf'))):
    mkey(m, 0, normal); mkey(m, T_CLAR - 0.05, normal); mkey(m, T_CLAR + 0.12, flash); mkey(m, T_CLAR + 0.9, after)
    mkey(m, s6 - 0.01, after); mkey(m, s6, normal)
    if m is SOL:
        mkey(m, T_DREN, hexc('7fe0ff')); mkey(m, T_FIN + 0.6, normal)
for t, c in ((0, hexc('5d6a78')), (s6, hexc('5fd0ff')), (T_FIN, hexc('5d6a78'))):
    mkey(GLOWM, t, c)
for t, c in ((0, hexc('5d6a78')), (s6, hexc('2b3442')), (T_FIN, hexc('5d6a78'))):
    mkey(BWIN, t, c)
for t, c in ((0, hexc('ff3b30')), (s6 + 0.5, hexc('3b6bff')), (s6 + 1.0, hexc('ff3b30')), (s6 + 1.5, hexc('3b6bff')), (s6 + 2.0, hexc('ff3b30')), (s6 + 2.5, hexc('3b6bff')), (s6 + 3.0, hexc('ff3b30'))):
    mkey(SIREN, t, c)
for m in (mat('lamp0', (0, 0, 0)),):
    pass
for m in (WALL, FLOOR, SOL, STEEL, GLOWM, BWIN, SIREN):
    set_interp(m, 'CONSTANT')

# visibilidade de grupos
def vis(objs, ranges):
    for o in objs:
        home = o.location.copy()
        key(o, 'location', 0, HIDE)
        for a, b in ranges:
            key(o, 'location', a, home); key(o, 'location', b, HIDE)
        set_interp(o, 'CONSTANT')
vis(CARS, [(s6, s8)])
vis(FW, [(s8, TOTAL + 1)])

# camisa em corte e água drenando
for o in (WATR_F, WATR_B):
    for v in o.data.vertices: v.co.z -= 0.5
    o.location.z = 0.5
def cut(t0, t1):
    for o in (JACK_F, WATR_F, INN_F):
        key(o, 'scale', t0 - 0.01, (1, 1, 1)); key(o, 'scale', t0, (0, 0, 0)); key(o, 'scale', t1, (0, 0, 0)); key(o, 'scale', t1 + 0.01, (1, 1, 1))
cut(s5, T_OS3); cut(T_DREN, T_FIN + 1.2)
for o in (JACK_F, WATR_F, INN_F): set_interp(o, 'CONSTANT')
for o in (WATR_B,):
    key(o, 'scale', 0, (1, 1, 1)); key(o, 'scale', T_DREN + 0.4, (1, 1, 1)); key(o, 'scale', T_FIN - 0.2, (1, 1, 0.03))
    key(o, 'scale', T_FIN + 1.2, (1, 1, 0.03)); key(o, 'scale', T_FIN + 1.21, (1, 1, 1))
key(VALVE, 'rotation_euler', T_DREN, (math.pi / 2, 0, 0)); key(VALVE, 'rotation_euler', T_DREN + 1.5, (math.pi / 2, 4.5, 0))
for v in FLOW.data.vertices: v.co.z += 0.08
FLOW.location.z = 0.0
key(FLOW, 'scale', 0, (0, 0, 0)); key(FLOW, 'scale', T_DREN + 1.0, (0, 0, 0)); key(FLOW, 'scale', T_DREN + 1.4, (1, 1, 1))
key(FLOW, 'scale', T_FIN - 0.2, (1, 1, 1)); key(FLOW, 'scale', T_FIN + 0.1, (0, 0, 0))

# balde despejando no funil
HOLD = Vector((TX - 0.62, TY - 0.3, 1.35)); TIP = Vector((TX - 0.05, TY - 0.18, 1.9))
pours = [0.6] + [s3 + 1.2 + k * ((T_SET - s3 - 1.2) / 3) for k in range(4)]
for f in range(1, f_end + 1, 2):
    t = (f - 1) / FPS
    u = 0.0
    for p0 in pours:
        if p0 <= t < p0 + 2.4:
            x = (t - p0) / 2.4; u = ease_io(x / 0.35) if x < 0.35 else (1.0 if x < 0.7 else 1 - ease_io((x - 0.7) / 0.3))
    pos = HOLD.lerp(TIP, u)
    if s4 <= t: pos, u = HOLD, 0.0
    POUR.location = pos; POUR.rotation_euler = (0, 1.9 * u, 0.0)
    POUR.keyframe_insert('location', frame=f); POUR.keyframe_insert('rotation_euler', frame=f)
set_interp(POUR, 'LINEAR')
# baldes da fila somem um a um (usados)
for k, b in enumerate(BK):
    home = b.location.copy()
    key(b, 'location', 0, home)
    tk = s3 + 1.2 + min(k, 3) * ((T_SET - s3 - 1.2) / 3) if k >= 3 else None
    if k >= 3:
        key(b, 'location', tk - 0.01, home); key(b, 'location', tk, HIDE); key(b, 'location', s6, HIDE); key(b, 'location', s6 + 0.01, home)
    set_interp(b, 'CONSTANT')

# nêutrons no corte
for k, o in enumerate(NEU_S):
    a, dz, ph = NEU_D[k]
    for f in range(1, f_end + 1, 2):
        t = (f - 1) / FPS
        if s5 <= t < T_OS3:
            r = 0.42 + ((ph + (t - s5) * 0.7) % 1.0) * 1.6
            o.location = (TX + r * math.cos(a) * 0.9, TY - abs(r * math.sin(a)) * 0.8 - 0.1, 1.05 + dz * r * 0.6)
        else:
            o.location = HIDE
        o.keyframe_insert('location', frame=f)
    set_interp(o, 'LINEAR')

# voluntários caminhando até a porta
for k, o in enumerate(VOL):
    start = o.location.copy(); end = Vector((EX - 4 - 0.1 * k, -5.6 - 0.9 * k, 0))
    for f in range(1, f_end + 1, 3):
        t = (f - 1) / FPS
        if T_VOL - 1.2 <= t < T_DREN:
            u = ease_io((t - (T_VOL - 1.2)) / (T_DREN - T_VOL + 1.2)); p = start.lerp(end, u)
            p.z = 0.04 * abs(math.sin(t * 9 + k))
            o.location = p; o.rotation_euler = (0, 0, math.atan2(end.x - start.x, -(end.y - start.y)) + math.pi)
        else:
            o.location = HIDE
        o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
    set_interp(o, 'LINEAR')
for o in FW: o.rotation_euler = (0, 0, 0)

# ------------------------------------------------------------ câmera
bpy.ops.object.camera_add(); cam = bpy.context.object; S.camera = cam
cam.data.sensor_fit = 'VERTICAL'; cam.data.clip_start = 0.05; cam.data.clip_end = 2000
bpy.ops.object.empty_add(); tgt = bpy.context.object
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
F0 = FOL[0]
SEGS = [
    [(0.0, (TX - 2.9, TY - 2.9, 2.3), (TX - 0.35, TY - 0.2, 1.4), 26), (F0, (TX - 2.4, TY - 2.4, 2.2), (TX - 0.35, TY - 0.2, 1.45), 29)],
    [(s2, (EX - 45, -80, 48), (EX, 0, 2), 30), (T_TRES, (EX - 16, -42, 16), (EX, 0, 3), 32)],
    [(T_TRES, (TX - 4.6, TY - 6.6, 3.6), (-1.2, 3.2, 1.0), 24), (T_LIM, (TX - 3.6, TY - 6.0, 3.2), (-1.0, 3.2, 1.0), 26)],
    [(T_LIM, (-4.1, -0.8, 0.95), (-3.4, 0.8, 0.22), 30), (s3, (-1.8, -0.9, 0.85), (-2.6, 0.8, 0.22), 30)],
    [(s3, (TX - 3.2, TY - 2.2, 1.9), (TX - 0.35, TY - 0.2, 1.3), 26), (s4, (TX - 2.5, TY - 2.6, 2.1), (TX - 0.3, TY - 0.2, 1.45), 29)],
    [(s4, (TX - 0.7, TY - 2.7, 1.9), (TX, TY, 1.2), 30), (s5, (TX - 0.9, TY - 3.5, 2.2), (TX, TY, 1.2), 26)],
    [(s5, (TX - 0.2, TY - 3.0, 1.6), (TX, TY - 0.4, 1.1), 26), (T_OS3, (TX + 0.3, TY - 2.7, 1.4), (TX, TY - 0.4, 1.1), 28)],
    [(T_OS3, (TX - 4.2, TY - 6.6, 3.0), (TX - 0.6, TY, 1.0), 24), (s6, (TX - 3.0, TY - 5.6, 2.6), (TX - 0.6, TY, 1.0), 26)],
    [(s6, (EX - 30, -48, 15), (EX, 0, 3), 30), (T_ALG, (EX - 12, -34, 6), (EX, -4, 3), 30), (s7, (EX - 7, -19, 3), (EX - 4, -4.5, 1.6), 32)],
    [(s7, (EX - 26, -21, 3.2), (EX - 12, -9, 1.2), 28), (T_DREN, (EX - 11, -18, 2.6), (EX - 5, -6, 1.4), 30)],
    [(T_DREN, (TX + 1.9, TY - 2.4, 1.1), (TX + 0.6, TY, 0.75), 26), (T_FIN, (TX + 1.5, TY - 2.2, 1.2), (TX + 0.5, TY, 0.8), 28)],
    [(T_FIN, (EX - 9, -32, 10), (EX, 0, 3), 28), (s8, (EX - 38, -80, 36), (EX, 0, 3), 28)],
    [(s8, (EX - 4, -17, 2.4), (EX - 4.5, -5, 2.6), 26), (TOTAL + 0.5, (EX - 4, -20, 3.0), (EX - 4.5, -5, 2.8), 24)],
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

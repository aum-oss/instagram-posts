# ============================================================ animação
def key(o, path, t, val):
    setattr(o, path, val); o.keyframe_insert(path, frame=F(t))
def vis(o, on, off=None, full=(1, 1, 1), d=0.3):
    key(o, 'scale', 0, (0, 0, 0)); key(o, 'scale', on - 0.01, (0, 0, 0)); key(o, 'scale', on + d, full)
    if off is not None: key(o, 'scale', off - 0.01, full); key(o, 'scale', off, (0, 0, 0))
f_end = int(math.ceil(TOTAL * FPS)) + 1
T_E1 = wt(3, 'explode'); T_E2 = wt(4, 'explodem'); T_FUNDO = wt(4, 'kursk')
T_MINI = wt(6, 'minissubmarinos'); T_ABREM = wt(8, 'abrem'); T_NING = wt(8, 'ninguém'); T_BIL = wt(9, 'bilhete')
EXP = S.view_settings
for t, c, e in ((0, DEEP, -0.3), (s2, GREY, 0.45), (T_FUNDO - 0.2, DEEP, -0.3), (s5, INDOOR, -0.6), (s6, DEEP, -0.3), (s7, GREY, 0.45), (s8, DEEP, -0.3), (s9, BLACKW, -0.4), (s10, DEEP, -0.4)):
    S.world.color = c; S.world.keyframe_insert('color', frame=F(t)); EXP.exposure = e; EXP.keyframe_insert('exposure', frame=F(t))
set_interp(S.world, 'CONSTANT'); set_interp(S, 'CONSTANT')
HATCH = Vector((0, -9, 2.18 + 2.0))
# submarino no fundo (desce depois da 2a explosão)
for f in range(1, f_end + 1, 2):
    t = (f - 1) / FPS
    if T_FUNDO - 0.2 <= t < s5:
        u = ease_io((t - T_FUNDO + 0.2) / (s5 - T_FUNDO + 0.2)); z = 2.0 + 48 * (1 - u); pitch = -0.35 * (1 - u) + 0.0
        subU.location = (0, 20 * (1 - u), z); subU.rotation_euler = (pitch, 0, 0)
    else:
        subU.location = (0, 0, 2.0); subU.rotation_euler = (0, 0, 0)
    subU.keyframe_insert('location', frame=f); subU.keyframe_insert('rotation_euler', frame=f)
# bolhas subindo
for k, b in enumerate(bubbles):
    x0, y0 = random.uniform(-2, 2), random.uniform(-12, 10); t = random.uniform(0, 3)
    while t < TOTAL:
        per = random.uniform(3, 6)
        b.location = (x0, y0, 3.5); b.keyframe_insert('location', frame=F(t))
        b.location = (x0 + random.uniform(-1, 1), y0, 20); b.keyframe_insert('location', frame=F(t + per)); t += per
    set_interp(b, 'LINEAR')
# superfície: submarino navegando
for f in range(int(F(s2)) - 2, int(F(T_FUNDO)) + 3, 2):
    t = (f - 1) / FPS; y = (t - s2) * 2.5
    shake = 0.25 * math.sin(t * 40) * (1 if (T_E1 < t < T_E1 + 0.8 or T_E2 < t < T_E2 + 1.5) else 0)
    sink = max(0.0, t - T_E2) * 1.4
    subS.location = (SX + shake, y, -0.6 - sink); subS.rotation_euler = (-0.06 * max(0.0, t - T_E2), shake * 0.05, 0)
    subS.keyframe_insert('location', frame=f); subS.keyframe_insert('rotation_euler', frame=f)
for k, e in enumerate(escort):
    key(e, 'location', s2, (SX + 70 + k * 40, -60 + k * 50, 0.2)); key(e, 'location', T_FUNDO, (SX + 70 + k * 40, -30 + k * 50, 0.2))
def bow_at(t):
    return Vector((SX, (t - s2) * 2.5 + 17, 1.0))
for k, (fl, te, sz) in enumerate(((sflash[0], T_E1, 5), (sflash[1], T_E2, 14))):
    p = bow_at(te); fl.location = p
    key(fl, 'scale', 0, (0, 0, 0)); key(fl, 'scale', te - 0.01, (0, 0, 0)); key(fl, 'scale', te + 0.25, (sz, sz, sz)); key(fl, 'scale', te + 1.2, (0, 0, 0))
for k, pl in enumerate(splume):
    p = bow_at(T_E2); t0 = T_E2 + 0.2 + k * 0.15
    key(pl, 'location', t0, (p.x + random.uniform(-3, 3), p.y + random.uniform(-3, 3), 2)); key(pl, 'location', t0 + 3, (p.x + random.uniform(-6, 6), p.y, 16 + k))
    key(pl, 'scale', 0, (0, 0, 0)); key(pl, 'scale', t0, (0, 0, 0)); key(pl, 'scale', t0 + 2.5, (4, 4, 4))
# compartimento: gotas caindo
for d in drips:
    x0, y0 = d.location.x, d.location.y; t = s5 + random.uniform(0, 1)
    while t < s6:
        d.location = (x0, y0, 3.4); d.keyframe_insert('location', frame=F(t)); d.location = (x0, y0, 0.05); d.keyframe_insert('location', frame=F(t + 0.7)); t += random.uniform(1.0, 2.0)
    set_interp(d, 'LINEAR')
for tr in torches:
    r0 = tr.rotation_euler.copy()
    for f in range(int(F(s5)), int(F(s6)) + 2, 4):
        t = (f - 1) / FPS; tr.rotation_euler = (r0.x + 0.1 * math.sin(t * 1.3), 0, 0.2 * math.sin(t * 0.9)); tr.keyframe_insert('rotation_euler', frame=f)
# minissubmarino tentando encaixar
for f in range(1, f_end + 1, 2):
    t = (f - 1) / FPS
    if s6 <= t < s7:
        ph = (t - s6) / 2.6; cyc = ph % 1.0
        off = 1.2 + 2.5 * abs(math.sin(cyc * math.pi)); side = 0.8 * math.sin(ph * 2.1)
        mini.location = (HATCH.x + side, HATCH.y + 0.6 * math.sin(ph * 3), HATCH.z + 1.1 + off); mini.rotation_euler = (0.1 * math.sin(ph * 4), 0.15 * math.sin(ph * 3), 0); sc = 1.0
    else: sc = 0.0
    mini.scale = (sc, sc, sc)
    for p_ in ('location', 'rotation_euler', 'scale'): mini.keyframe_insert(p_, frame=f)
# navios estrangeiros chegando
key(nor, 'location', 0, (FX - 40, -160, 0.2)); key(nor, 'location', s7, (FX - 40, -160, 0.2)); key(nor, 'location', s8, (FX - 10, -40, 0.2))
key(uk, 'location', 0, (FX + 30, -200, 0.2)); key(uk, 'location', s7, (FX + 30, -200, 0.2)); key(uk, 'location', s8, (FX + 22, -70, 0.2))
nor.rotation_euler = (0, 0, math.pi / 2); uk.rotation_euler = (0, 0, math.pi / 2)
# mergulhadores e escotilha
for k, dv in enumerate(divers):
    for f in range(1, f_end + 1, 2):
        t = (f - 1) / FPS
        if s8 - 0.1 <= t < s9:
            u = ease_io((t - s8) / 2.5); p = Vector((HATCH.x + (-1.1 if k == 0 else 1.1) + 4 * (1 - u) * (1 if k else -1), HATCH.y + 0.4, HATCH.z + 0.1 + 3 * (1 - u) + 0.06 * math.sin(t * 2 + k)))
            sc = 1.0
        else: p = HATCH; sc = 0.0
        dv.location = p; dv.rotation_euler = (0.2, 0, (math.pi / 2) * (1 if k == 0 else -1)); dv.scale = (sc, sc, sc)
        for p_ in ('location', 'rotation_euler', 'scale'): dv.keyframe_insert(p_, frame=f)
key(hatch, 'rotation_euler', 0, (0, 0, 0)); key(hatch, 'rotation_euler', T_ABREM, (0, 0, 0)); key(hatch, 'rotation_euler', T_ABREM + 1.5, (0, -1.7, 0))
key(hatch, 'location', T_ABREM, (0, -9, 2.18)); key(hatch, 'location', T_ABREM + 1.5, (0.55, -9, 2.6))

# ------------------------------------------------------------ câmera
bpy.ops.object.camera_add(); cam = bpy.context.object; S.camera = cam
cam.data.sensor_fit = 'VERTICAL'; cam.data.clip_end = 3000
bpy.ops.object.empty_add(); tgt = bpy.context.object
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
H = tuple(HATCH)
SEGS = [
    [(0.0, (9, -22, 4), (0, -4, 2.5), 26), (s2, (6, -18, 3.4), (0, -6, 2.6), 28)],
    [(s2, (SX + 26, -4, 7), (SX, 6, 1), 26), (s3, (SX + 22, 12, 6), (SX, 20, 1), 26)],
    [(s3, (SX + 16, 26, 5), (SX, 32, 1), 26), (s4, (SX + 15, 31, 5), (SX, 35, 1), 26)],
    [(s4, (SX + 20, 30, 7), (SX, 36, 2), 24), (T_E2 + 1.5, (SX + 36, 20, 16), (SX, 38, 6), 24), (T_FUNDO - 0.2, (SX + 36, 22, 16), (SX, 40, 4), 24),
     (T_FUNDO - 0.1, (16, -16, 30), (0, 14, 30), 24), (s5, (14, -26, 6), (0, -2, 2.5), 24)],
    [(s5, (CX + 3.5, -5.5, 2.4), (CX - 0.5, 2, 1.0), 24), (s6, (CX + 2.5, -4, 1.9), (CX - 0.5, 2, 1.0), 26)],
    [(s6, (H[0] + 9, H[1] - 10, H[2] + 3), (H[0], H[1], H[2] + 2), 26), (s7, (H[0] + 7, H[1] - 8, H[2] + 2), (H[0], H[1], H[2] + 2), 28)],
    [(s7, (FX + 12, -60, 6), (FX - 20, -130, 4), 26), (s8, (FX + 14, -20, 7), (FX - 4, -50, 4), 26)],
    [(s8, (H[0] + 6, H[1] - 7, H[2] + 3), (H[0], H[1], H[2] + 0.5), 26), (T_ABREM, (H[0] + 3.5, H[1] - 4, H[2] + 2.2), (H[0], H[1], H[2]), 28), (T_NING, (H[0] + 1.2, H[1] - 1.5, H[2] + 2.6), (H[0], H[1], H[2] - 1), 26), (s9, (H[0] + 1.0, H[1] - 1.2, H[2] + 2.4), (H[0], H[1], H[2] - 1), 26)],
    [(s9, (PX + 0.3, -1.8, 3.2), (PX, 0, 0), 26), (s10, (PX + 0.1, -1.0, 2.4), (PX, 0.05, 0), 28)],
    [(s10, (8, -26, 5), (0, -4, 2), 26), (TOTAL + 0.5, (26, -50, 14), (0, 0, 2), 24)],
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
    if s2 <= t < T_FUNDO - 0.15:
        y = (t - s2) * 2.5; w_ = ease_io((t - s4) / 2.0) if t > s4 else 0.0
        p = (SX + 24 + 14 * w_, y - 14 - 8 * w_, 6 + 8 * w_); g = (SX, y + 10, 1 + 4 * w_); l = 26
    cam.location = p; cam.keyframe_insert('location', frame=f)
    tgt.location = g; tgt.keyframe_insert('location', frame=f)
    cam.data.lens = l; cam.data.keyframe_insert('lens', frame=f)

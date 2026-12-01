# ============================================================ animação
def key(o, path, t, val):
    setattr(o, path, val); o.keyframe_insert(path, frame=F(t))
def vis(o, on, off=None, full=(1, 1, 1), d=0.25):
    key(o, 'scale', 0, (0, 0, 0)); key(o, 'scale', on - 0.01, (0, 0, 0)); key(o, 'scale', on + d, full)
    if off is not None: key(o, 'scale', off - 0.01, full); key(o, 'scale', off, (0, 0, 0))
f_end = int(math.ceil(TOTAL * FPS)) + 1
T_DECOLA = wt(2, 'decola'); T_BATE = wt(3, 'bate'); T_PARAM = wt(3, 'param')
T_TORRE = wt(4, 'torre'); T_CALC = wt(4, 'calcula'); T_RESP = wt(4, 'resposta'); T_HUD = wt(4, 'hudson')
T_TOCA = wt(5, 'toca'); T_ASAS = wt(6, 'asas'); T_BALSAS = wt(6, 'balsas'); T_SULLY6 = wt(6, 'sully')
T_SIM = wt(7, 'simulador'); T_35 = wt(7, '35'); T_TODAS = wt(7, 'todas'); T_DEC = wt(7, 'decisão')
T_FILME = wt(8, 'filme')
for t, c in ((0, SKY), (s2, SKY), (s3, SKY2), (s4, INDOOR), (T_TORRE - 0.2, MAPBG), (s5, SKY), (s7, MAPBG), (s8, DUSK)):
    w.color = c; w.keyframe_insert('color', frame=F(t))
set_interp(w, 'CONSTANT')

# ---- avião no Hudson (rumo sul = -y; nariz +y local, então gira pi)
def A_pose(t):
    if t < s2:   # gancho: planando baixo sobre o rio
        u = t / s2; return (0, 230 - 120 * u, 22 - 9 * u), 0.04
    if t < s5:
        return (0, 400, 60), 0.0
    if t < T_TOCA:
        u = ease_io((t - s5) / (T_TOCA - s5)); y = 330 * (1 - u) ** 1.2; z = 0.4 + 46 * (1 - u) ** 1.6
        return (0, y, z), 0.04 + 0.08 * u
    u = min(1, (t - T_TOCA) / 2.5); y = -26 * (1 - (1 - u) ** 2); z = 0.4 - 0.25 * u
    drift = max(0, t - T_TOCA - 2.5) * 0.35
    return (drift * 0.3, y - drift, z), 0.12 * (1 - u)
for f in range(1, f_end + 1, 2):
    t = (f - 1) / FPS; p, pitch = A_pose(t)
    bob = 0.05 * math.sin(t * 1.6) if t > T_TOCA + 2.5 else 0
    plane.location = (p[0], p[1], p[2] + bob); plane.rotation_euler = (pitch, 0.02 * math.sin(t * 1.1), math.pi)
    plane.keyframe_insert('location', frame=f); plane.keyframe_insert('rotation_euler', frame=f)
# respingos no toque
for k, sp in enumerate(splash):
    base = sp.location.copy(); sp.parent = None
    sp.location = (base.x, -(base.y) - 2, -0.1)
    key(sp, 'scale', 0, (0, 0, 0)); key(sp, 'scale', T_TOCA - 0.05, (0, 0, 0)); key(sp, 'scale', T_TOCA + 0.4, (1.4, 1.4, 0.9)); key(sp, 'scale', T_TOCA + 2.2, (0, 0, 0))
    key(sp, 'location', T_TOCA, (base.x * 0.6, -(base.y) - 2, -0.1)); key(sp, 'location', T_TOCA + 1.2, (base.x * 1.6, -(base.y) - 8, 1.6 + k % 3))
# passageiros nas asas e escorregadores
random.seed(7)
for i, pm in enumerate(pax):
    sx = 1 if i < 7 else -1; d = 1.6 + (i % 7) * 0.55
    pm.parent = plane; pm.location = (sx * d, -0.4 - (d - 3) * 0.36 + random.uniform(-0.25, 0.25), -0.28); pm.rotation_euler = (0, 0, random.uniform(-0.8, 0.8))
    on = T_ASAS + 0.15 * (i % 7)
    key(pm, 'scale', 0, (0, 0, 0)); key(pm, 'scale', on, (0, 0, 0)); key(pm, 'scale', on + 0.3, (1, 1, 1))
for sl in SLIDES:
    sl.parent = plane; vis(sl, T_ASAS - 0.4)
# balsas
FSTART = [(-38, -60), (40, -10), (-30, 20)]; FEND = [(-7, -32), (8, -18), (-8, -12)]
for k, fb in enumerate(ferries):
    for f in range(1, f_end + 1, 3):
        t = (f - 1) / FPS
        if t < T_BALSAS: p = FSTART[k]; sc = 0.0 if t < s6 else 1.0
        else:
            u = ease_io((t - T_BALSAS) / 6.0); p = (FSTART[k][0] + (FEND[k][0] - FSTART[k][0]) * u, FSTART[k][1] + (FEND[k][1] - FSTART[k][1]) * u); sc = 1.0
        ang = math.atan2(FEND[k][1] - FSTART[k][1], FEND[k][0] - FSTART[k][0])
        fb.location = (p[0], p[1], 0.35 + 0.05 * math.sin(t * 1.4 + k)); fb.rotation_euler = (0, 0, ang); fb.scale = (sc, sc, sc)
        fb.keyframe_insert('location', frame=f); fb.keyframe_insert('rotation_euler', frame=f); fb.keyframe_insert('scale', frame=f)

# ---- decolagem
def plane2_pos(t):
    u = t - s2
    if t < T_DECOLA: return (LX, -170 + 0.7 * u * u, 0.95), 0.0
    u0 = T_DECOLA - s2; y0 = -170 + 0.7 * u0 * u0; v0 = 1.4 * u0; d = t - T_DECOLA
    return (LX, y0 + v0 * d + 1.2 * d * d, 0.95 + 0.9 * d * d + 1.2 * d), min(0.22, 0.1 * d)
_p2 = plane2_pos
for f in range(int(F(s2)) - 2, int(F(s3)) + 3, 2):
    t = (f - 1) / FPS; u = t - s2
    if t < T_DECOLA: y = -170 + 0.7 * u * u; z = 0.95; pitch = 0.0
    else:
        u0 = T_DECOLA - s2; y0 = -170 + 0.7 * u0 * u0; v0 = 1.4 * u0; d = t - T_DECOLA
        y = y0 + v0 * d + 1.2 * d * d; z = 0.95 + 0.9 * d * d + 1.2 * d; pitch = min(0.22, 0.1 * d)
    plane2.location = (LX, y, z); plane2.rotation_euler = (pitch, 0, 0)
    plane2.keyframe_insert('location', frame=f); plane2.keyframe_insert('rotation_euler', frame=f)
for (e, fn) in ENGS2 + ENGS3 + ENGS:
    for f in range(1, f_end + 1, 2):
        t = (f - 1) / FPS
        rate = 30.0 if t < T_PARAM else max(0.0, 30.0 - (t - T_PARAM) * 25)
        fn.rotation_euler = (math.pi / 2, 0, 0)
    # rotação acumulada
    ang = 0.0; prev = 0.0
    for f in range(1, f_end + 1, 2):
        t = (f - 1) / FPS
        rate = 30.0 if t < T_PARAM else max(0.0, 30.0 - (t - T_PARAM) * 25)
        if t >= s5: rate = 0.0
        ang += rate * (t - prev); prev = t
        fn.rotation_euler = (math.pi / 2, ang, 0); fn.keyframe_insert('rotation_euler', frame=f)
    set_interp(fn, 'LINEAR')

# ---- céu: nuvens passando e gansos
for c_ in [o for o in bpy.data.objects if o.name.startswith('cloud')]:
    p = c_.location.copy()
    key(c_, 'location', s3 - 0.1, p.copy()); key(c_, 'location', s4 + 0.1, (p.x, p.y - 260, p.z))
    set_interp(c_, 'LINEAR')
random.seed(11)
for k, g in enumerate(geese):
    ox, oz = random.uniform(-7, 7), random.uniform(-2.5, 2.5)
    if k < 4: ox, oz = random.choice([-2.3, 2.3]) + random.uniform(-0.2, 0.2), -0.75 + random.uniform(-0.2, 0.2)
    key(g, 'location', s3 - 0.1, (GX + ox, 140 + k * 3, oz)); key(g, 'location', T_BATE, (GX + ox, 1.6 if k < 4 else random.uniform(-8, 8), oz))
    key(g, 'location', T_BATE + 1.5, (GX + ox * 2.2, -90, oz + random.uniform(-3, 3)))
    set_interp(g, 'LINEAR')
    key(g, 'rotation_euler', s3, (0, 0, math.pi)); 
    if k < 4: key(g, 'scale', T_BATE - 0.01, (1.4, 1.4, 1.4)); key(g, 'scale', T_BATE + 0.05, (0, 0, 0))
for ei, ss in enumerate(smokes):
    ex = GX + (-2.3 if ei == 0 else 2.3)
    for k, sm in enumerate(ss):
        t0 = T_BATE + k * 0.35
        key(sm, 'scale', 0, (0, 0, 0)); key(sm, 'scale', t0, (0, 0, 0)); key(sm, 'scale', t0 + 1.8, (3.2, 3.2, 3.2)); key(sm, 'scale', s4, (0, 0, 0))
        key(sm, 'location', t0, (ex, -0.4, -0.75)); key(sm, 'location', t0 + 2.5, (ex + random.uniform(-1, 1), -22, -0.2 + random.uniform(0, 1.5)))
for f in range(int(F(s3)) - 2, int(F(s4)) + 3, 2):
    t = (f - 1) / FPS; shake = 0.04 * math.sin(t * 40) if T_BATE < t < T_BATE + 1.2 else 0
    plane3.location = (GX, 0, shake); plane3.rotation_euler = (0.04 - (0.06 if t > T_PARAM else 0) * min(1, (t - T_PARAM) / 2) if t > T_PARAM else 0.04, shake * 2, 0)
    plane3.keyframe_insert('location', frame=f); plane3.keyframe_insert('rotation_euler', frame=f)

# ---- mapa
def draw(o, t0, t1, off=None):
    key(o.data, 'bevel_factor_end', 0, 0.0); key(o.data, 'bevel_factor_end', t0, 0.0); key(o.data, 'bevel_factor_end', t1, 1.0)
    if off is not None: key(o.data, 'bevel_factor_end', off - 0.01, 1.0); key(o.data, 'bevel_factor_end', off, 0.0)
draw(plga, T_TORRE + 0.2, T_TORRE + 1.6, s5); draw(pteb, T_TORRE + 1.0, T_TORRE + 2.4, s5)
for a_, b_ in xmarks:
    for o in (a_, b_): vis(o, T_CALC + 0.3, s5)
draw(pr, T_TORRE - 0.1, T_HUD + 1.2, s7)
key(pr.data, 'bevel_factor_end', T_TORRE + 0.2, 0.42); key(pr.data, 'bevel_factor_end', T_RESP, 0.42)
draw(ps1, T_SIM, T_SIM + 3.0); vis(tok, T_SIM + 3.0)
draw(ps2, T_35, T_35 + 2.4); vis(t35, T_35); vis(crash, T_35 + 2.4, None, (1, 1, 0.3))
key(pr.data, 'bevel_factor_end', T_DEC - 0.01, 0.0); key(pr.data, 'bevel_factor_end', T_DEC + 1.5, 1.0)
def along(pts, u):
    u = max(0.0, min(1.0, u)) * (len(pts) - 1); i = min(int(u), len(pts) - 2); k = u - i
    a, b = pts[i], pts[i + 1]; return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k), math.atan2(b[1] - a[1], b[0] - a[0])
for f in range(1, f_end + 1, 2):
    t = (f - 1) / FPS
    if T_TORRE - 0.3 <= t < s5:
        u = 0.42 if t < T_RESP else 0.42 + 0.58 * ease_io((t - T_RESP) / (s5 - T_RESP)); sc = 1.0
    else: u = 0.42; sc = 0.0
    (x, y), ang = along(P_REAL, u)
    mapplane.location = (x, y, 2.0); mapplane.rotation_euler = (0, 0, ang - math.pi / 2); mapplane.scale = (sc, sc, sc)
    for p_ in ('location', 'rotation_euler', 'scale'): mapplane.keyframe_insert(p_, frame=f)

# ------------------------------------------------------------ câmera
bpy.ops.object.camera_add(); cam = bpy.context.object; S.camera = cam
cam.data.sensor_fit = 'VERTICAL'; cam.data.clip_end = 4000
bpy.ops.object.empty_add(); tgt = bpy.context.object
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
SEGS = [
    [(0.0, (12, 196, 15), (0, 228, 21), 28), (s2, (12, 82, 9), (0, 110, 13), 28)],
    [(s2, (LX + 13, -186, 2.5), (LX, -168, 1.4), 26), (T_DECOLA - 1.0, (LX + 15, -72, 2.6), (LX, -54, 1.8), 26), (s3, (LX + 18, -14, 9), (LX, 12, 12), 26)],
    [(s3, (GX + 14, 26, 4), (GX, 0, 0), 28), (T_BATE - 0.6, (GX + 6, 9, 1), (GX + 1, 0, -0.5), 26), (T_PARAM, (GX + 9, -10, 2), (GX, 2, -0.4), 26), (s4, (GX + 12, -16, 4), (GX, 2, 0), 26)],
    [(s4, (KX + 0.2, -2.6, 2.1), (KX, 2.4, 1.3), 26), (T_TORRE - 0.3, (KX + 0.2, -2.2, 2.0), (KX, 2.4, 1.3), 26),
     (T_TORRE - 0.2, (MX + 12, 28, 170), (MX + 12, 30, 0), 24), (s5, (MX + 10, 20, 175), (MX + 10, 22, 0), 24)],
    [(s5, (16, 120, 12), (0, 260, 30), 28), (T_TOCA - 1.5, (14, -14, 2.5), (0, 8, 2), 26), (T_TOCA, (18, -8, 3), (0, 6, 1), 26), (s6, (20, -20, 4), (0, -22, 0.6), 26)],
    [(s6, (12, -42, 3.5), (0, -26, 0.4), 28), (T_ASAS + 1.0, (7, -35, 2.4), (0, -26, 0.4), 30), (T_BALSAS + 1.5, (16, -48, 6), (0, -24, 0), 26), (s7, (12, -44, 4), (0, -24, 0.5), 28)],
    [(s7, (MX + 30, 40, 110), (MX + 30, 42, 0), 24), (T_35, (MX + 30, 42, 100), (MX + 30, 44, 0), 24), (T_DEC, (MX + 12, 28, 170), (MX + 12, 30, 0), 24), (s8, (MX + 12, 26, 172), (MX + 12, 28, 0), 24)],
    [(s8, (14, -60, 6), (0, -24, 1), 28), (TOTAL + 0.5, (60, -140, 40), (0, 20, 10), 26)],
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
    if t < s2:
        P_, _ = A_pose(t); P_ = Vector(P_); p = tuple(P_ + Vector((11, -24, -2.5))); g = tuple(P_ + Vector((0, -3, 0))); l = 28
    elif s2 <= t < s3:
        P_ = plane2_pos(t)[0]; p = (LX + 13, P_[1] + 16, 1.8 + 0.35 * P_[2]); g = (LX, P_[1], P_[2] + 0.6); l = 26
    elif s5 <= t < T_TOCA - 1.5:
        P_, _ = A_pose(t); P_ = Vector(P_); p = tuple(P_ + Vector((12, -26, -1.5))); g = tuple(P_ + Vector((0, -2, 0))); l = 28
    cam.location = p; cam.keyframe_insert('location', frame=f)
    tgt.location = g; tgt.keyframe_insert('location', frame=f)
    cam.data.lens = l; cam.data.keyframe_insert('lens', frame=f)

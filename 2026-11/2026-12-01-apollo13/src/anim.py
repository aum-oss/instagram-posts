
# ============================================================ animação
def key(o, path, t, val):
    setattr(o, path, val); o.keyframe_insert(path, frame=F(t))
def mkey(m, t, rgb):
    m.diffuse_color = (*rgb, 1); m.keyframe_insert('diffuse_color', frame=F(t))
def parent_keep(child, par):
    bpy.context.view_layer.update()
    child.parent = par; child.matrix_parent_inverse = par.matrix_world.inverted()

T_EXP = wt(3, 'explode'); T_RADIO = wt(3, 'rádio'); T_MUDAM = wt(4, 'mudam'); T_BOTE = wt(4, 'bote')
T_DESL = wt(5, 'desligado'); T_TEMP = wt(5, 'temperatura'); T_RESP = wt(6, 'respiração'); T_VEN = wt(6, 'venenoso')
T_QUAD = wt(7, 'quadrados'); T_RED = wt(7, 'redondo'); T_SACO = wt(8, 'saco'); T_PAP = wt(8, 'papelão'); T_FITA = wt(8, 'fita')
T_GAMB = wt(8, 'gambiarra'); T_CONS = wt(8, 'construíram'); T_LIMPO = wt(8, 'limpo')
T_CAIU = wt(9, 'caiu'); T_FILME = wt(9, 'filme')
f_end = int(math.ceil(TOTAL * FPS)) + 1

for t, c in ((0, SPACE), (T_RADIO, CABIN), (T_BOTE, SPACE), (s5, CABIN), (s9, SKY)):
    w.color = c; w.keyframe_insert('color', frame=F(t))
set_interp(w, 'CONSTANT')

# nave: tudo preso ao corpo principal para tremer junto
for o in (lm, panel, hole): parent_keep(o, ship)
for f in range(1, f_end + 1, 2):
    t = (f - 1) / FPS
    amp = 0.0
    if T_EXP <= t < T_EXP + 2.5: amp = 0.06 * (1 - (t - T_EXP) / 2.5)
    ship.rotation_euler = (math.sin(t * 2.1) * 0.03 + random.uniform(-amp, amp), math.sin(t * 1.3) * 0.02 + random.uniform(-amp, amp), t * 0.012 + (0.25 if t > T_EXP else 0) * min(1, max(0, t - T_EXP) / 6))
    ship.keyframe_insert('rotation_euler', frame=f)
# explosão
key(flash, 'scale', 0, (0, 0, 0)); key(flash, 'scale', T_EXP - 0.02, (0, 0, 0)); key(flash, 'scale', T_EXP + 0.15, (3.5, 3.5, 3.5)); key(flash, 'scale', T_EXP + 0.6, (0, 0, 0))
p0 = panel.location.copy()
key(panel, 'location', T_EXP - 0.02, p0.copy()); key(panel, 'rotation_euler', T_EXP - 0.02, (0, 0, 0))
key(panel, 'location', T_EXP + 3.0, (p0.x - 2.0, p0.y - 14.0, p0.z + 3.0)); key(panel, 'rotation_euler', T_EXP + 3.0, (2.5, 1.2, 0.8))
key(panel, 'location', T_EXP + 8.0, (p0.x - 5.0, p0.y - 34.0, p0.z + 7.0)); key(panel, 'rotation_euler', T_EXP + 8.0, (5.5, 2.8, 1.8))
key(hole, 'scale', 0, (0, 0, 0)); key(hole, 'scale', T_EXP - 0.02, (0, 0, 0)); key(hole, 'scale', T_EXP + 0.05, (1, 1, 1))
for k, g in enumerate(gas):
    t0 = T_EXP + k * 0.12
    key(g, 'scale', 0, (0, 0, 0)); key(g, 'scale', t0, (0, 0, 0)); key(g, 'location', t0, (-2.6 + random.uniform(-1.5, 1.5), -2.0, random.uniform(-0.6, 0.6)))
    r = random.uniform(0.5, 1.3)
    key(g, 'scale', t0 + 2.5, (r, r, r)); key(g, 'location', t0 + 2.5, (-2.6 + random.uniform(-5, 4), -2.0 - random.uniform(5, 12), random.uniform(-4, 4)))
    key(g, 'scale', t0 + 9, (0, 0, 0)); key(g, 'location', t0 + 9, (-2.6 + random.uniform(-9, 7), -2.0 - random.uniform(15, 25), random.uniform(-7, 7)))

# cabine: astronautas mudam do CM para o LM
for k, a in enumerate(astros):
    pa = a.location.copy()
    dest = (LMX - 0.9 + k * 0.9, 0.1, 2.35 + (k % 2) * 0.3)
    key(a, 'location', 0, pa.copy()); key(a, 'location', T_MUDAM + k * 0.5, pa.copy())
    key(a, 'location', T_MUDAM + k * 0.5 + 1.4, (CX - 1.5, 0.1, 2.7))
    key(a, 'location', T_MUDAM + k * 0.5 + 2.8, dest)
    key(a, 'rotation_euler', 0, (0, 0.15 * (k - 1), 0)); key(a, 'rotation_euler', T_RESP, (0, 0.15 * (k - 1), 0))
    key(a, 'rotation_euler', T_VEN + 1.0, (0.25, 0.15 * (k - 1) + 0.35 * (1 if k != 1 else -1), 0.2))
    key(a, 'rotation_euler', T_LIMPO, (0, 0.15 * (k - 1), 0))
    key(a, 'location', T_RESP, dest); key(a, 'location', T_VEN + 1.0, (dest[0], dest[1], dest[2] - 0.25)); key(a, 'location', T_LIMPO, dest)
# luzes: piscam vermelho na explosão, depois apagam
for m in leds + LEDS:
    c0 = tuple(m.diffuse_color)[:3]
    mkey(m, 0, c0); mkey(m, T_DESL - 0.1, c0)
    mkey(m, T_DESL + random.uniform(0.2, 1.5), hexc('202226'))
    set_interp(m, 'CONSTANT')
for t, c in ((0, hexc('8a7a5a')), (T_TEMP, hexc('8a7a5a')), (T_TEMP + 2.0, hexc('7d8fa3'))):
    mkey(WALL2, t, c)
# medidores
def bar(o, t, v):
    o.scale.z = v; o.keyframe_insert('scale', frame=F(t))
bar(thbar, 0, 3.0); bar(thbar, T_TEMP, 3.0); bar(thbar, T_TEMP + 1.8, 0.45)
for t, c in ((0, hexc('ffd23f')), (T_TEMP, hexc('ffd23f')), (T_TEMP + 1.5, hexc('7fd0ff'))): mkey(THERM, t, c)
bar(co2bar, 0, 0.5); bar(co2bar, T_RESP, 0.5); bar(co2bar, T_VEN + 0.5, 3.9); bar(co2bar, T_CONS, 3.9); bar(co2bar, T_LIMPO + 0.5, 0.5)
for t, c in ((0, hexc('41c46f')), (T_RESP + 1.5, hexc('ffd23f')), (T_VEN, hexc('e0281e')), (T_CONS + 0.5, hexc('e0281e')), (T_LIMPO + 0.3, hexc('41c46f'))): mkey(CO2, t, c)

# filtro quadrado tenta entrar no encaixe redondo
c0 = can.location.copy()
key(can, 'location', s7, c0.copy()); key(can, 'location', T_QUAD + 0.2, (FX - 0.6, 0.6, 2.5))
key(can, 'location', T_RED - 0.1, (FX + 0.75, 0.9, 2.5)); key(can, 'location', T_RED + 0.15, (FX + 0.5, 0.85, 2.5))
key(can, 'location', T_RED + 0.35, (FX + 0.78, 0.9, 2.5)); key(can, 'location', T_RED + 0.6, (FX + 0.45, 0.85, 2.5))
key(can, 'rotation_euler', T_RED - 0.1, (0, 0, 0)); key(can, 'rotation_euler', T_RED + 0.3, (0, 0.12, 0.05)); key(can, 'rotation_euler', T_RED + 0.6, (0, -0.08, 0))
FINAL = (FX - 1.6, 0.4, 2.5)
key(can, 'location', s8 + 0.2, (FX + 0.45, 0.85, 2.5)); key(can, 'location', s8 + 1.2, FINAL); key(can, 'rotation_euler', s8 + 1.2, (0, 0, 0))
# gambiarra: saco, papelão, fita, mangueira
key(bag, 'scale', 0, (0, 0, 0)); key(bag, 'scale', T_SACO - 0.05, (0, 0, 0)); key(bag, 'location', T_SACO - 0.05, (FINAL[0], FINAL[1] - 3, FINAL[2] + 3))
key(bag, 'scale', T_SACO + 0.6, (1, 1, 1)); key(bag, 'location', T_SACO + 0.6, FINAL)
for k, cd in enumerate(cards):
    sx = -1 if k == 0 else 1
    key(cd, 'scale', 0, (0, 0, 0)); key(cd, 'scale', T_PAP - 0.05, (0, 0, 0))
    key(cd, 'location', T_PAP - 0.05, (FINAL[0] + sx * 4, FINAL[1] - 2, FINAL[2] + 2)); key(cd, 'rotation_euler', T_PAP - 0.05, (0.8, 0, sx * 0.8))
    key(cd, 'scale', T_PAP + 0.5 + k * 0.2, (1, 1, 1)); key(cd, 'location', T_PAP + 0.5 + k * 0.2, (FINAL[0], FINAL[1] - 1.12 if k == 0 else FINAL[1] + 1.12, FINAL[2]))
    key(cd, 'rotation_euler', T_PAP + 0.5 + k * 0.2, (0, 0, 0))
for k, tp in enumerate(tapes):
    z = FINAL[2] - 0.9 + k * 0.9
    key(tp, 'scale', 0, (0, 0, 0)); key(tp, 'scale', T_FITA - 0.05 + k * 0.25, (0, 0, 0))
    key(tp, 'location', T_FITA - 0.05 + k * 0.25, (FINAL[0], FINAL[1] - 2.5, z)); key(tp, 'scale', T_FITA + 0.3 + k * 0.25, (1, 1, 1))
    key(tp, 'location', T_FITA + 0.3 + k * 0.25, (FINAL[0], FINAL[1], z))
hd = hose.data
hd.bevel_factor_end = 0.0; hd.keyframe_insert('bevel_factor_end', frame=F(T_GAMB - 0.3))
hd.bevel_factor_end = 1.0; hd.keyframe_insert('bevel_factor_end', frame=F(T_GAMB + 1.6))

# oceano: cápsula desce com 3 paraquedas
for P in chutes:
    for o in P: parent_keep(o, capsule)
key(capsule, 'location', s9, (OX, 0, 34)); key(capsule, 'location', T_CAIU + 0.6, (OX, 0, 0.9))
key(capsule, 'location', T_CAIU + 2.0, (OX, 0, 0.6)); key(capsule, 'location', TOTAL + 0.5, (OX, 0, 0.75))
key(capsule, 'rotation_euler', s9, (0, 0, 0)); key(capsule, 'rotation_euler', T_CAIU + 0.6, (0.05, 0.08, 0.6)); key(capsule, 'rotation_euler', TOTAL + 0.5, (0.12, 0.05, 1.2))
for k, f_ in enumerate(splash):
    ang = k / len(splash) * 2 * math.pi
    key(f_, 'scale', 0, (0, 0, 0)); key(f_, 'scale', T_CAIU + 0.55, (0, 0, 0)); key(f_, 'location', T_CAIU + 0.55, (OX, 0, 0.3))
    key(f_, 'scale', T_CAIU + 1.1, (1.4, 1.4, 1.4)); key(f_, 'location', T_CAIU + 1.1, (OX + 2.6 * math.cos(ang), 2.6 * math.sin(ang), 1.4))
    key(f_, 'scale', T_CAIU + 2.2, (0.6, 0.6, 0.3)); key(f_, 'location', T_CAIU + 2.2, (OX + 3.6 * math.cos(ang), 3.6 * math.sin(ang), 0.1))

# ------------------------------------------------------------ câmera
bpy.ops.object.camera_add(); cam = bpy.context.object; S.camera = cam
cam.data.sensor_fit = 'VERTICAL'; cam.data.clip_end = 3000
bpy.ops.object.empty_add(); tgt = bpy.context.object
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
CAB = (CX + 1.2, 0.5, 2.7); LMC = (LMX + 1.0, 0.5, 2.6)
SEGS = [
    [(0.0, (9, -15, 5), (0, 0, 0.5), 24), (s2, (11, -16, 4), (0.5, 0, 0.5), 24), (s3, (6, -17, 2.5), (-1, 0, 0), 26)],
    [(s3, (2, -14, 2), (-2.2, 0, 0), 28), (T_EXP + 2, (4, -20, 3), (-2.6, -2, 0), 26), (T_RADIO, (5, -22, 3.5), (-3, -3, 0), 26)],
    [(T_RADIO, (LMC[0] - 3.5, -11, 3.8), (LMC[0] - 3.5, 0.5, 2.6), 22), (s4, (CAB[0] - 1, -17, 4.0), CAB, 22)],
    [(s4, (CAB[0] - 1, -17, 4.0), CAB, 22), (T_MUDAM + 3.0, (CAB[0] + 0.5, -16, 4.0), CAB, 22), (T_BOTE, (LMC[0], -11, 3.6), LMC, 22)],
    [(T_BOTE, (16, -8, 4), (3, 0, 0.5), 24), (s5, (14, -11, 3), (2, 0, 0.5), 24)],
    [(s5, (LMC[0], -11.5, 3.6), LMC, 22), (s7, (LMC[0] + 0.3, -10, 3.3), LMC, 22)],
    [(s7, (FX - 0.6, -14, 3.4), (FX - 0.4, 0, 2.5), 24), (s8, (FX + 0.1, -13, 3.2), (FX - 0.1, 0, 2.5), 24),
     (T_GAMB + 1.5, (FX - 0.4, -14, 3.4), (FX - 0.1, 0, 2.5), 24)],
    [(T_CONS, (LMC[0], -11, 3.6), LMC, 22), (s9, (LMC[0] + 0.3, -10, 3.4), LMC, 22)],
    [(s9, (OX + 6, -30, 18), (OX, 0, 22), 26), (T_CAIU + 0.6, (OX + 8, -26, 6), (OX, 0, 3), 24), (T_FILME, (OX + 9, -30, 7), (OX, 0, 3), 24),
     (TOTAL + 0.5, (OX + 10, -44, 12), (OX, 0, 4), 24)],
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

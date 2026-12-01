# ============================================================ animação
def key(o, path, t, val):
    setattr(o, path, val); o.keyframe_insert(path, frame=F(t))
def vis(o, on, off=None, full=(1, 1, 1), d=0.3):
    key(o, 'scale', 0, (0, 0, 0)); key(o, 'scale', on - 0.01, (0, 0, 0)); key(o, 'scale', on + d, full)
    if off is not None: key(o, 'scale', off - 0.01, full); key(o, 'scale', off, (0, 0, 0))
f_end = int(math.ceil(TOTAL * FPS)) + 1
T_VEND = wt(3, 'vendem'); T_VIZ = wt(4, 'vizinhos'); T_DIST = wt(4, 'distribui')
T_VIG = wt(7, 'vigilância'); T_ONIB = wt(7, 'ônibus'); T_DISP = wt(8, 'dispara'); T_CES = wt(8, 'césio-137')
T_DEMO = wt(9, 'demolidas'); T_TON = wt(9, 'toneladas'); T_ENT = wt(9, 'enterradas')
EXP = S.view_settings
for t, c, e in ((0, NIGHT, -0.5), (s2, DAY, 0.55), (s4, NIGHT, -0.5), (s5, INDOOR, 0.45), (s6, DAY, 0.55), (s10, DUSK, 0.35)):
    S.world.color = c; S.world.keyframe_insert('color', frame=F(t)); EXP.exposure = e; EXP.keyframe_insert('exposure', frame=F(t))
set_interp(S.world, 'CONSTANT'); set_interp(S, 'CONSTANT')
# brilho pulsando
for f in range(1, f_end + 1, 3):
    t = (f - 1) / FPS; p = 1 + 0.18 * math.sin(t * 3.2)
    halo.scale = (p, p, p); halo.keyframe_insert('scale', frame=f)
    khalo.scale = (p, p, 0.3 * p); khalo.keyframe_insert('scale', frame=f)
# catadores e carrinho
for f in range(int(F(s3)) - 2, int(F(s4)) + 3, 2):
    t = (f - 1) / FPS; u = (t - s3) / (s4 - s3); x = BX - 30 + 38 * u
    barrow.location = (x, -1.2, 0); barrow.rotation_euler = (0, 0, -math.pi / 2)
    headB.location = (x, -1.2, 1.05); headB.rotation_euler = (0, 0, -math.pi / 2)
    cat1.location = (x - 1.6, -1.2 + 0.0, 0.03 * abs(math.sin(t * 6))); cat1.rotation_euler = (0, 0, -math.pi / 2)
    cat2.location = (x - 0.8, 0.0, 0.03 * abs(math.sin(t * 6 + 1))); cat2.rotation_euler = (0, 0, -math.pi / 2)
    for o in (barrow, headB, cat1, cat2):
        o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
for o in (cat1, cat2, barrow, headB):
    key(o, 'scale', 0, (1, 1, 1)); key(o, 'scale', s4, (1, 1, 1)); key(o, 'scale', s4 + 0.01, (0, 0, 0))
key(headB, 'scale', 0, (0.45, 0.45, 0.45)); key(headB, 'scale', s4, (0.45, 0.45, 0.45))
# vizinhos chegam e recebem pedacinhos
for k, nb in enumerate(neighbors):
    p = nb.location.copy(); far = (p.x + (k - 2.5) * 3, p.y - 10, 0)
    key(nb, 'location', 0, p.copy()); key(nb, 'location', s2, p.copy())
    key(nb, 'location', s4, far); key(nb, 'location', T_VIZ - 0.3, far); key(nb, 'location', T_VIZ + 2.0, p.copy())
    nb.rotation_euler = (0, 0, math.atan2(-(CX + 0.4 - p.x), (-0.1 - p.y)) * -1); nb.keyframe_insert('rotation_euler', frame=1)
for k, bt in enumerate(bits):
    tgt_ = neighbors[k].location.copy()
    key(bt, 'scale', 0, (0, 0, 0)); key(bt, 'scale', T_DIST - 0.01, (0, 0, 0)); key(bt, 'scale', T_DIST + 0.1, (1, 1, 1))
    key(bt, 'location', T_DIST, (CX + 0.4, -0.1, 1.08)); key(bt, 'location', T_DIST + 1.2 + k * 0.15, (tgt_.x + 0.25, tgt_.y - 0.25, 1.0))
# alertas nas casas
for k, a_ in enumerate(alerts):
    vis(a_, s6 + 0.6 + k * 0.5, s7)
# ônibus
for f in range(int(F(s7)) - 2, int(F(s8)) + 3, 2):
    t = (f - 1) / FPS; x = BX - 60 + (t - s7) * 9
    bus.location = (x, 1.7, 0); bus.rotation_euler = (0, 0, -math.pi / 2); bus.keyframe_insert('location', frame=f); bus.keyframe_insert('rotation_euler', frame=f)
# Gabriela caminha com a sacola até a vigilância
for f in range(1, f_end + 1, 2):
    t = (f - 1) / FPS
    if t < T_VIG - 0.4: p = (EX - 14, -1.5, 0); sc = 0.0
    else:
        u = min(1.0, (t - T_VIG + 0.4) / (s8 - T_VIG + 0.4)); p = (EX - 14 + 14 * u, -1.5 + 6.5 * u * u, 0.03 * abs(math.sin(t * 6))); sc = 1.0 if t < s8 + 4 else 0.0
    gab.location = p; gab.rotation_euler = (0, 0, -1.0); gab.scale = (sc, sc, sc)
    bagm.location = (p[0] + 0.4, p[1] - 0.1, 0.75); bagglow.location = bagm.location; bagm.scale = gab.scale; bagglow.scale = (sc, sc, sc)
    for o in (gab, bagm, bagglow):
        o.keyframe_insert('location', frame=f); o.keyframe_insert('scale', frame=f)
    gab.keyframe_insert('rotation_euler', frame=f)
# físico com o medidor
for f in range(int(F(s8)) - 2, int(F(s9)) + 3, 2):
    t = (f - 1) / FPS; u = min(1.0, (t - s8) / (T_DISP - s8 + 0.5)); x = EX - 18 + 12 * u
    phys.location = (x, 2 + 2 * u, 0.03 * abs(math.sin(t * 6)) if u < 1 else 0); phys.rotation_euler = (0, 0, -1.2)
    meter.location = (x + 0.45, 2 + 2 * u - 0.2, 1.0); meter.rotation_euler = (0, 0, -1.2)
    for o in (phys, meter): o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
for f in range(1, f_end + 1, 2):
    t = (f - 1) / FPS
    if t < T_DISP: a = 1.3 - 0.05 * math.sin(t * 7) * (t > s8)
    else: a = -1.25 + 0.06 * math.sin(t * 23)
    needle_piv.rotation_euler = (0, a, 0); needle_piv.keyframe_insert('rotation_euler', frame=f)
for o in [o for o in bpy.data.objects if o.name.startswith(('gface', 'tick')) or o.name == 'needle']:
    pass
# demolição
for k, hs in enumerate(HOUSES[4:16]):
    t0 = T_DEMO + k * 0.25
    key(hs, 'scale', 0, (1, 1, 1)); key(hs, 'scale', t0, (1, 1, 1)); key(hs, 'scale', t0 + 0.6, (1, 1, 0.05))
# contêineres descendo para a vala
for k, c_ in enumerate(conts):
    gx, gy = FX - 9 + (k % 6) * 3.6, 4 + (k // 6) * 5
    t0 = T_TON + k * 0.35
    key(c_, 'location', 0, (gx, gy, 14)); key(c_, 'location', t0, (gx, gy, 14)); key(c_, 'location', t0 + 1.4, (gx, gy, 0.08))
    vis(c_, t0, None, (1, 1, 1), 0.05)

# ------------------------------------------------------------ câmera
bpy.ops.object.camera_add(); cam = bpy.context.object; S.camera = cam
cam.data.sensor_fit = 'VERTICAL'; cam.data.clip_end = 3000
bpy.ops.object.empty_add(); tgt = bpy.context.object
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
G = (CX + 0.4, -0.1, 1.08)
SEGS = [
    [(0.0, (CX + 1.6, -2.6, 1.7), (CX + 0.3, 0.2, 1.1), 30), (s2, (CX + 1.0, -1.9, 1.5), (CX + 0.3, 0.2, 1.1), 32)],
    [(s2, (12, -18, 6), (0, 4, 2), 26), (s2 + 6, (6, -8, 3.2), (0, 3.6, 2.4), 28), (s3, (3, -3.5, 2.6), (0, 3.6, 2.6), 30)],
    [(s3, (BX - 22, -7, 2.2), (BX - 28, -1, 1), 28), (T_VEND, (BX - 6, -8, 2.6), (BX - 2, -1, 1), 28), (s4, (BX + 2, -9, 3), (BX + 6, -1, 1), 28)],
    [(s4, (CX + 1.8, -2.8, 1.7), (CX + 0.3, 0.2, 1.1), 30), (T_VIZ, (CX + 5, -8, 3.2), (CX, -2, 1), 26), (T_DIST + 1.5, (CX + 4, -9, 4), (CX - 0.5, -3, 0.8), 26), (s5, (CX + 3, -9, 4), (CX - 0.5, -3, 0.8), 26)],
    [(s5, (DX + 2.0, -1.4, 1.6), (DX + 0.1, -0.5, 0.8), 28), (s6, (DX + 1.4, -1.0, 1.35), (DX + 0.1, -0.4, 0.8), 30)],
    [(s6, (BX - 4, -34, 14), (BX + 6, 0, 4), 26), (s7, (BX + 14, -34, 13), (BX + 10, 0, 4), 26)],
    [(s7, (BX - 46, -10, 3), (BX - 54, 1.7, 1.5), 28), (T_VIG - 0.4, (BX - 20, -10, 3), (BX - 28, 1.7, 1.5), 28),
     (T_VIG - 0.3, (EX - 6, -9, 2.6), (EX - 10, 0, 1.2), 26), (s8, (EX - 2, -8, 3), (EX - 2, 6, 1.6), 26)],
    [(s8, (EX - 20, -8, 2.6), (EX - 16, 2, 1.2), 28), (T_DISP - 0.5, (EX - 4, -20, 3.4), (EX - 3, 0, 2.6), 26), (T_CES, (EX - 2, -18, 3.2), (EX - 2, -12, 3), 26), (s9, (EX - 2, -17, 3.2), (EX - 2, -12, 3), 26)],
    [(s9, (BX - 14, -22, 12), (BX - 4, 0, 2), 26), (T_TON - 0.2, (BX + 6, -24, 12), (BX + 6, 0, 2), 26),
     (T_TON - 0.1, (FX + 2, -12, 16), (FX, 8, 0), 24), (s10, (FX + 4, -10, 18), (FX, 8, 0), 24)],
    [(s10, (FX + 4, -10, 18), (FX, 8, 0), 24), (TOTAL + 0.5, (FX + 10, -24, 28), (FX, 9, -1), 24)],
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
    if s3 <= t < s4:
        bx = BX - 30 + 38 * (t - s3) / (s4 - s3); p = (bx + 5, -4.2, 2.2); g = (bx - 0.5, -0.6, 1.0); l = 26
    elif s7 <= t < T_VIG - 0.4:
        bx = BX - 60 + (t - s7) * 9; p = (bx + 11, -2.4, 2.0); g = (bx, 1.7, 1.8); l = 26
    cam.location = p; cam.keyframe_insert('location', frame=f)
    tgt.location = g; tgt.keyframe_insert('location', frame=f)
    cam.data.lens = l; cam.data.keyframe_insert('lens', frame=f)

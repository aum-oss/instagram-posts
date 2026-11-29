
# ============================================================ animação
def key(o, path, t, val):
    setattr(o, path, val); o.keyframe_insert(path, frame=F(t))
def mkey(m, t, rgb):
    m.diffuse_color = (*rgb, 1); m.keyframe_insert('diffuse_color', frame=F(t))
def show(o, t_on, t_off=None, d=0.3, full=(1, 1, 1)):
    key(o, 'scale', 0, (0, 0, 0)); key(o, 'scale', t_on - 0.01, (0, 0, 0)); key(o, 'scale', t_on + d, full)
    if t_off is not None: key(o, 'scale', t_off - 0.01, full); key(o, 'scale', t_off, (0, 0, 0))
def hide(o, t_off):
    full = tuple(o.scale); key(o, 'scale', 0, full); key(o, 'scale', t_off - 0.01, full); key(o, 'scale', t_off, (0, 0, 0))
f_end = int(math.ceil(TOTAL * FPS)) + 1
T_AGUA = wt(2, 'água'); T_IMP = wt(2, 'impossível')
T_CAVAR = wt(3, 'cavar'); T_COLH = wt(3, 'colheres'); T_FURA = wt(3, 'furadeira')
T_MUS = wt(4, 'música'); T_ACC = wt(4, 'acordeão'); T_PAP = wt(4, 'papelão')
T_CORR = wt(5, 'corredor'); T_COLAM = wt(5, 'colam'); T_BOTE = wt(5, 'bote'); T_COLET = wt(5, 'coletes')
T_CAB = wt(6, 'cabeças'); T_GUARD = wt(6, 'guardas')
T_SOB = wt(7, 'sobem'); T_DESC = wt(7, 'descem'); T_ENCH = wt(7, 'enchem'); T_SOM = wt(7, 'somem'); T_WEST = wt(7, 'um', 1); T_GRADE = wt(7, 'grade')
T_FBI = wt(8, 'fbi'); T_MARSH = wt(8, 'marshals')
T_CARTA = wt(9, 'carta:'); T_PERI = wt(9, 'perícia'); T_2015 = wt(9, '2015'); T_BRA = wt(9, 'brasil')
T_FILME = wt(10, 'filme'); T_VOCE = wt(10, 'você')

# céu / exposição
EXP = S.view_settings
for t, c, e in ((0, SKYDAY, 0.55), (s3, INDOOR, 0.55), (s5, INDOOR, 0.45), (s6, NIGHT, -0.8), (s7, NIGHT, -1.1), (T_WEST - 0.3, NIGHT, -0.8),
                (s8, FOG, 0.5), (s9, WARM, 0.55), (s10, DUSKC, 0.35)):
    w.color = c; w.keyframe_insert('color', frame=F(t)); EXP.exposure = e; EXP.keyframe_insert('exposure', frame=F(t))
set_interp(w, 'CONSTANT'); set_interp(S, 'CONSTANT')
for t, c in ((0, hexc('3d6076')), (s7, hexc('16263a')), (s8, hexc('47677c')), (s10, hexc('6a6a78'))):
    mkey(SEA, t, c)
set_interp(SEA, 'CONSTANT')
mkey(LAMP, 0, hexc('ffd65a'))

# ---- celas: cavando
D0 = digger.location.copy()
for f in range(int(F(s3)) - 2, int(F(s5)) + 3, 2):
    t = (f - 1) / FPS
    digger.location = (D0.x, D0.y + 0.05 * abs(math.sin(t * 7)), D0.z); digger.keyframe_insert('location', frame=f)
    spoon.location = (CELLS[1] + 0.85, 1.42 + 0.06 * abs(math.sin(t * 7)), 0.42 + 0.05 * math.sin(t * 7)); spoon.keyframe_insert('location', frame=f)
hide(digger, s6); hide(spoon, T_FURA)
show(drill, T_FURA, s4)
for g in vents:
    p = g.location.copy(); key(g, 'location', 0, p.copy()); key(g, 'location', s4 - 0.6, p.copy()); key(g, 'location', s4, (p.x, p.y - 0.6, 0.02))
    key(g, 'rotation_euler', s4 - 0.6, (0, 0, 0)); key(g, 'rotation_euler', s4, (-math.pi / 2, 0, 0))
for cd in cards:
    show(cd, T_PAP, None, 0.4)
show(muser, s4 - 0.01, s6, 0.01); show(accd, s4 - 0.01, s6, 0.01); show(player2, s4 - 0.01, s6, 0.01)
for f in range(int(F(s4)), int(F(s5)) + 2, 2):
    t = (f - 1) / FPS
    accd.scale = (1 + 0.35 * math.sin(t * 6), 1, 1); accd.keyframe_insert('scale', frame=f)
for k, n in enumerate(notes):
    p0 = n.location.copy(); t0 = T_MUS + k * 0.35
    key(n, 'scale', 0, (0, 0, 0)); key(n, 'scale', t0, (0, 0, 0)); key(n, 'scale', t0 + 0.2, (1, 1, 1))
    key(n, 'location', t0, p0.copy()); key(n, 'location', s5, (p0.x + random.uniform(-0.6, 0.6), p0.y, 2.9)); key(n, 'scale', s5 - 0.2, (1, 1, 1)); key(n, 'scale', s5, (0, 0, 0))
# noite: cabeças falsas e guarda
for dh in dheads: show(dh, T_CAB, None, 0.35)
GX0 = CX - 12
for f in range(int(F(s6)), int(F(s7)) + 2, 2):
    t = (f - 1) / FPS
    u = (t - (T_GUARD - 2.5)) / (s7 - T_GUARD + 2.0)
    x = GX0 + 24 * max(0.0, min(1.0, u))
    guard.location = (x, -2.8 + 0.03 * abs(math.sin(t * 6)), 0); guard.keyframe_insert('location', frame=f)
    beam.location = (x + 0.8 + 0.4 * math.sin(t * 1.3), -0.6, 0.03); beam.keyframe_insert('location', frame=f)
show(beam, s6, s7, 0.01, (1, 1, 1))
show(west, T_WEST - 0.3, None, 0.01)
W0 = west.location.copy()
for f in range(int(F(T_WEST)) - 10, int(F(s8)) + 3, 2):
    t = (f - 1) / FPS
    west.location = (W0.x, W0.y + 0.07 * abs(math.sin(t * 5)), W0.z); west.keyframe_insert('location', frame=f)

# ---- em cima do bloco: capas viram bote
for c_ in coats:
    p = c_.location.copy(); r = c_.rotation_euler.copy()
    key(c_, 'location', 0, p.copy()); key(c_, 'location', T_COLAM, p.copy()); key(c_, 'location', T_BOTE + 0.6, (UX, 0, 0.3))
    key(c_, 'scale', 0, (1, 1, 1)); key(c_, 'scale', T_BOTE + 0.2, (1, 1, 1)); key(c_, 'scale', T_BOTE + 0.7, (0, 0, 0))
key(raft, 'scale', 0, (0, 0, 0)); key(raft, 'scale', T_BOTE + 0.3, (0, 0, 0)); key(raft, 'scale', T_BOTE + 1.0, (1.0, 2.0, 1.0))
for k, v in enumerate(vests): show(v, T_COLET + k * 0.15, None, 0.3)
for k, wk in enumerate(workers):
    p = wk.location.copy()
    for f in range(int(F(s5)) - 2, int(F(s6)) + 3, 3):
        t = (f - 1) / FPS
        wk.location = (p.x, p.y, 0.04 * abs(math.sin(t * 5 + k))); wk.keyframe_insert('location', frame=f)

# ---- a fuga (ilha, noite)
def path_at(u):
    u = max(0.0, min(1.0, u)) * (len(PATH) - 1); i = min(int(u), len(PATH) - 2); k = u - i
    return Vector(PATH[i]).lerp(Vector(PATH[i + 1]), k)
RA0 = Vector((24.5, -18.5, 0.05)); RAEND = Vector((70, -130, 0.05))
for j, e in enumerate(esc):
    for f in range(1, f_end + 1, 2):
        t = (f - 1) / FPS
        if t < T_SOB: p = Vector(PATH[0]); sc = 0.0
        elif t < T_ENCH:
            u = (t - T_SOB) / (T_ENCH - T_SOB) - j * 0.06; p = path_at(u); sc = 1.0
            if t < T_SOB + 0.4: sc = (t - T_SOB) / 0.4
        else:
            u = ease_io((t - T_ENCH) / (T_SOM - T_ENCH + 1.0))
            ra = RA0.lerp(RAEND, ease_io((t - T_SOM) / (T_WEST - T_SOM + 0.4))) if t > T_SOM else RA0
            p = path_at(1.0).lerp(ra + Vector((-0.6 + j * 0.6, 0, 0.25)), u); sc = 1.0 if t < T_WEST else 0.0
        e.location = (p.x, p.y, p.z + 0.04 * abs(math.sin(t * 7 + j))); e.scale = (sc, sc, sc)
        e.rotation_euler = (0, 0, math.radians(-30)); e.keyframe_insert('location', frame=f); e.keyframe_insert('scale', frame=f); e.keyframe_insert('rotation_euler', frame=f)
for f in range(1, f_end + 1, 2):
    t = (f - 1) / FPS
    if t < T_ENCH: sc = 0.0
    elif t < T_ENCH + 1.0: sc = ease_io(t - T_ENCH)
    elif t < T_WEST: sc = 1.0
    else: sc = 0.0
    ra = RA0.lerp(RAEND, ease_io((t - T_SOM) / (T_WEST - T_SOM + 0.4))) if t > T_SOM else RA0
    raftA.location = (ra.x, ra.y, ra.z + 0.08 * math.sin(t * 2)); raftA.scale = (0.9 * sc, 1.8 * sc, 0.9 * sc)
    raftA.rotation_euler = (0.05 * math.sin(t * 1.7), 0, math.radians(-20)); raftA.keyframe_insert('location', frame=f); raftA.keyframe_insert('scale', frame=f); raftA.keyframe_insert('rotation_euler', frame=f)
# lanchas de busca
for k, b in enumerate(boats):
    for f in range(1, f_end + 1, 3):
        t = (f - 1) / FPS
        if s8 - 0.1 <= t < s9 + 0.1:
            a = (t - s8) * 0.12 + k * 2.1; R = 58 + k * 9
            b.location = (math.cos(a) * R * 1.2, math.sin(a) * R * 0.7 - 6, 0.25); b.rotation_euler = (0, 0, a + math.pi / 2); sc = 1.0
        else: sc = 0.0
        b.scale = (sc, sc, sc); b.keyframe_insert('location', frame=f); b.keyframe_insert('rotation_euler', frame=f); b.keyframe_insert('scale', frame=f)

# ---- a carta
key(letter, 'location', 0, (LX, 0, 6.0)); key(letter, 'location', T_CARTA - 0.8, (LX, 0, 6.0)); key(letter, 'location', T_CARTA + 0.6, (LX - 0.4, -0.2, 0.03))
key(letter, 'rotation_euler', 0, (0.4, 0.2, 0.8)); key(letter, 'rotation_euler', T_CARTA - 0.8, (0.4, 0.2, 0.8)); key(letter, 'rotation_euler', T_CARTA + 0.6, (0, 0, -0.08))
for b in bros:
    p = b.location.copy(); b.rotation_euler = (0, 0, 0)

# ------------------------------------------------------------ câmera
bpy.ops.object.camera_add(); cam = bpy.context.object; S.camera = cam
cam.data.sensor_fit = 'VERTICAL'; cam.data.clip_end = 4000
bpy.ops.object.empty_add(); tgt = bpy.context.object
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
SEGS = [
    [(0.0, (120, -170, 28), (-8, 14, 10), 30), (s2, (85, -120, 18), (-4, 8, 8), 30), (T_AGUA, (62, -60, 2.5), (0, 0, 6), 24), (T_IMP, (55, -75, 12), (-20, 30, 10), 26), (s3, (52, -80, 16), (-30, 40, 12), 26)],
    [(s3, (CX + 1.5, -6.5, 2.2), (CX + 0.4, 0.8, 0.9), 26), (T_COLH - 0.3, (CX - 0.5, -1.0, 1.5), (CX + 0.8, 1.2, 0.5), 22), (T_FURA, (CX - 0.3, -0.4, 1.0), (CX + 0.9, 1.4, 0.45), 26), (s4, (CX - 0.25, -0.35, 0.95), (CX + 0.9, 1.4, 0.45), 26)],
    [(s4, (CX - 1, -9, 3.2), (CX, 0.5, 1.3), 24), (T_ACC, (CX + 2.2, -4.6, 1.8), (CX + 2.8, 0, 1.1), 26), (T_PAP - 0.3, (CX + 0.2, -0.7, 1.1), (CX + 0.85, 1.5, 0.4), 26), (s5, (CX + 0.25, -0.6, 1.05), (CX + 0.85, 1.5, 0.4), 26)],
    [(s5, (UX - 9, -13, 5), (UX, 2, 1.5), 24), (T_COLAM, (UX - 4, -10, 7), (UX, 0, 0.5), 24), (T_BOTE + 0.5, (UX + 3, -7.5, 4.5), (UX, 0, 0.6), 24), (s6, (UX + 6, -6, 3.5), (UX + 1, 0, 0.5), 24)],
    [(s6, (CX - 7, -8, 3.5), (CX - 2, 0.5, 0.8), 24), (T_CAB + 0.5, (CX - 2.0, -3.4, 1.9), (CX - 0.75, 0.8, 0.7), 26), (T_GUARD, (CX + 3, -9, 3.5), (CX, 0, 1.0), 24), (s7, (CX + 5, -9, 3.5), (CX + 2, 0, 1.0), 24)],
    [(s7, (26, -34, 20), (8, 0, 9), 24), (T_DESC, (38, -38, 12), (16, -8, 4), 24), (T_ENCH, (40, -38, 7), (23, -16, 0.6), 26), (T_SOM, (46, -44, 9), (35, -45, 0.5), 24), (T_WEST - 0.3, (60, -60, 14), (55, -100, 0), 24)],
    [(T_WEST - 0.3, (WEST_X - 0.5, -6, 2.4), (WEST_X + 0.6, 0.8, 0.7), 26), (T_GRADE, (WEST_X - 0.3, -0.5, 1.2), (WEST_X + 0.85, 1.3, 0.5), 24), (s8, (WEST_X - 0.25, -0.45, 1.15), (WEST_X + 0.85, 1.3, 0.5), 24)],
    [(s8, (40, -190, 95), (0, -10, 0), 26), (T_FBI, (70, -150, 55), (0, -10, 2), 26), (T_MARSH, (110, -160, 40), (0, -5, 4), 26), (s9, (120, -150, 36), (0, 0, 5), 26)],
    [(s9, (LX - 0.4, -1.5, 9), (LX - 0.4, -0.1, 0), 26), (T_CARTA + 0.6, (LX - 0.4, -0.9, 5.8), (LX - 0.4, -0.1, 0), 26), (T_PERI, (LX - 0.2, -0.8, 5.2), (LX - 0.4, 0.2, 0), 26), (T_2015 - 0.3, (LX + 1.5, -2.5, 4.0), (LX + 2.6, 1.2, 0), 26)],
    [(T_2015 - 0.3, (BX, -16.0, 2.4), (BX, 0, 2.4), 24), (T_BRA - 0.6, (BX, -15.0, 2.4), (BX, 0, 2.3), 24), (s10, (BX, -9.0, 1.8), (BX, 0, 1.3), 24)],
    [(s10, (30, -60, 6), (0, 0, 7), 26), (T_FILME, (70, -120, 18), (-30, 30, 14), 28), (TOTAL + 0.5, (110, -175, 28), (-60, 80, 18), 30)],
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

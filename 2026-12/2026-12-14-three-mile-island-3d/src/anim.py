# ============================================================ animação
def key(o, path, t, val):
    setattr(o, path, val); o.keyframe_insert(path, frame=F(t))
def mkey(m, t, rgb):
    m.diffuse_color = (*rgb, 1); m.keyframe_insert('diffuse_color', frame=F(t))
f_end = int(math.ceil(TOTAL * FPS)) + 1
T_APAG1 = wt(1, 'apagada'); T_USINA = wt(2, 'Usina'); T_BOMB = wt(2, 'As'); T_DESL = wt(2, 'desligou')
T_VALV = wt(2, 'Uma'); T_ABRIU = wt(2, 'abriu'); T_APAG2 = wt(3, 'apagou'); T_SOQ = wt(3, 'Só')
T_LUZ = wt(4, 'A', 2); T_NIVEL = wt(4, 'E', 1); T_OPS = wt(4, 'os'); T_RED = wt(4, 'reduziram')
T_MET = wt(6, 'metade'); T_GRAV = wt(6, 'Grávidas'); T_NING = wt(7, 'Ninguém'); T_12 = wt(7, 'E')

# céu / fundo por cena
for t, c in ((0, ROOM), (s2, NIGHT), (T_BOMB, LAB), (s3, ROOM), (T_SOQ, LAB), (T_LUZ, ROOM), (T_RED, LAB),
             (T_GRAV, DAY), (T_NING, DAWN), (T_12, DAY), (s8, DAWN)):
    w.color = c; w.keyframe_insert('color', frame=F(t))
set_interp(w, 'CONSTANT')

# lâmpada da válvula: apaga no gancho e de novo na cena 3
ON, OFF = hexc('ff7a6a'), hexc('6a3a3a')
for t, c in ((0, ON), (T_APAG1 + 0.2, OFF), (s3, ON), (T_APAG2 + 0.1, OFF)):
    mkey(LAMPV, t, c)
set_interp(LAMPV, 'CONSTANT')
# lâmpadas do painel piscam (alarmes) a partir da cena 3
for k, l in enumerate(LAMPS[::5]):
    pass
ALARM = mat('alarm', hexc('ffd23f'))
AL = LAMPS[3::7]
for o in AL: o.data.materials[0] = ALARM
tt = 0.0
while tt < TOTAL:
    on = (int(tt * 3) % 2 == 0) and tt >= s3
    mkey(ALARM, tt, hexc('ff5a2a') if on else hexc('5a3a20')); tt += 1 / 3
set_interp(ALARM, 'CONSTANT')
# nível do pressurizador "alto" no painel
key(LVL, 'scale', 0, (1, 1, 0.45)); key(LVL, 'scale', T_NIVEL, (1, 1, 0.45)); key(LVL, 'scale', T_NIVEL + 1.2, (1, 1, 0.95))
key(PZW, 'scale', 0, (1, 1, 6.5)); key(PZW, 'scale', T_VALV, (1, 1, 6.5)); key(PZW, 'scale', T_RED, (1, 1, 7.6))
# alavanca baixa
key(LEVER, 'rotation_euler', T_OPS, (0, 0, 0)); key(LEVER, 'rotation_euler', T_RED, (0.9, 0, 0))
# barras de controle descem (desligamento)
for r in CRODS:
    p = r.location.copy()
    key(r, 'location', T_DESL - 0.2, p.copy()); key(r, 'location', T_DESL + 0.5, (p.x, p.y, 3.8))
# bombas giram até parar
for f_ in FANS:
    key(f_, 'rotation_euler', s2, (0, 0, 0)); key(f_, 'rotation_euler', T_BOMB + 0.4, (0, 40, 0)); key(f_, 'rotation_euler', T_BOMB + 1.6, (0, 46, 0))
    set_interp(f_, 'LINEAR')
# água do reator baixa, núcleo esquenta e derrete pela metade
key(RW, 'scale', 0, (1, 1, 6.5)); key(RW, 'scale', T_SOQ, (1, 1, 6.5)); key(RW, 'scale', s5, (1, 1, 5.0)); key(RW, 'scale', T_MET, (1, 1, 1.6))
for t, c in ((0, hexc('ff9a3c')), (s5, hexc('ff9a3c')), (s6, hexc('ff3b1a')), (T_MET + 0.6, hexc('ffe9b0'))):
    mkey(CORE, t, c)
for k, r in enumerate(RODS):
    p = r.location.copy()
    key(r, 'scale', T_MET - 0.4, (1, 1, 1)); key(r, 'scale', T_MET + 1.2, (1.4, 1.4, 0.55))
    key(r, 'location', T_MET - 0.4, p.copy()); key(r, 'location', T_MET + 1.2, (p.x, p.y, 2.0 + 0.94))
# vapor saindo pela válvula até o tanque, enquanto ela está aberta
path = [(PZX + 1.6, 1.0, 11.0), (PZX + 3.5, 1.0, 11.0), (PZX + 3.5, 1.0, 2.4)]
def ppos(u):
    u = u % 1; L1 = 1.9; L2 = 8.6; d = u * (L1 + L2)
    if d < L1: return (path[0][0] + d, 0.6, 11.0)
    return (path[1][0], 0.6, 11.0 - (d - L1))
for k, o in enumerate(PUFFS):
    for f in range(1, f_end + 1, 2):
        t = (f - 1) / FPS
        if t >= T_ABRIU:
            o.location = ppos(k / len(PUFFS) + (t - T_ABRIU) * 0.35); sc = 0.9 + 0.5 * math.sin(k + t * 3)
            o.scale = (sc, sc, sc)
        else:
            o.location = (PZX, 0, -100)
        o.keyframe_insert('location', frame=f); o.keyframe_insert('scale', frame=f)
    set_interp(o, 'LINEAR')
key(VALV, 'rotation_euler', T_ABRIU - 0.1, (0, 0, 0)); key(VALV, 'rotation_euler', T_ABRIU + 0.3, (0, 0.5, 0))
# água de emergência flui até ser reduzida
for k, o in enumerate(INJB):
    for f in range(1, f_end + 1, 2):
        t = (f - 1) / FPS
        if T_DESL <= t < T_RED + 0.6:
            u = (k / len(INJB) + (t - T_DESL) * 0.5) % 1
            o.location = (RX - 6.5 + u * 4.2, 0.3, 5.0)
        else:
            o.location = (RX, 0, -100)
        o.keyframe_insert('location', frame=f)
    set_interp(o, 'LINEAR')
# carros saindo da cidade
for c, lane, y0 in CARS:
    key(c, 'location', 0, (CX + lane, y0 - 120, 0.75)); key(c, 'location', TOTAL + 1, (CX + lane, y0 - 120 + (TOTAL + 1) * 4.5, 0.75))
    set_interp(c, 'LINEAR')
# pluma de vapor das torres balança
for k, p in enumerate(PLUME):
    q = p.location.copy()
    key(p, 'location', 0, q.copy()); key(p, 'location', TOTAL + 1, (q.x + 12, q.y - 4, q.z + 6))
    set_interp(p, 'LINEAR')

# ------------------------------------------------------------ câmera
bpy.ops.object.camera_add(); cam = bpy.context.object; S.camera = cam
cam.data.sensor_fit = 'VERTICAL'; cam.data.clip_start = 0.05; cam.data.clip_end = 6000
bpy.ops.object.empty_add(); tgt = bpy.context.object
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
F0 = FOL[0]
LP = (PX, 4.8, 2.95)
SEGS = [
    [(0.0, (PX - 0.3, 0.6, 2.5), (PX, 4.8, 2.62), 22), (F0, (PX - 0.2, 1.2, 2.5), (PX, 4.8, 2.62), 24)],
    [(s2, (-260, -260, 140), (0, 50, 20), 26), (T_USINA, (-180, -170, 80), (0, 50, 25), 28)],
    [(T_USINA, (-60, -120, 30), (0, 60, 28), 26), (T_BOMB, (-40, -95, 24), (0, 60, 30), 28)],
    [(T_BOMB, (RX - 4, -14, 7.5), (RX - 2, 1, 6.5), 26), (T_VALV, (RX - 2, -15, 6.5), (RX + 1, 1, 5.5), 26)],
    [(T_VALV, (PZX + 1.2, -12, 9.0), (PZX + 1.8, 1, 10.2), 24), (s3, (PZX + 1.6, -11, 8.8), (PZX + 2.0, 1, 9.8), 24)],
    [(s3, (PX + 0.6, -3.5, 2.6), (PX, 4.8, 2.3), 26), (T_APAG2 - 0.3, (PX + 0.3, -0.5, 2.6), (PX, 4.8, 2.3), 28), (T_SOQ, (PX + 0.1, 0.4, 2.6), (PX, 4.8, 2.35), 30)],
    [(T_SOQ, (PZX + 1.4, -12, 9.0), (PZX + 2.0, 1, 10.0), 24), (T_LUZ, (PZX + 1.0, -14, 7.5), (PZX + 2.0, 1, 7.6), 22)],
    [(T_LUZ, (PX - 0.4, -1.0, 2.6), (PX, 4.8, 2.3), 26), (T_NIVEL, (PX - 0.2, 0.0, 2.6), (PX, 4.8, 2.35), 28)],
    [(T_NIVEL, (PX + 2.2, 0.2, 2.7), (PX + 3.0, 4.8, 2.7), 28), (T_OPS, (PX + 2.5, 0.8, 2.7), (PX + 3.1, 4.8, 2.7), 30)],
    [(T_OPS, (PX + 0.2, -3.2, 2.3), (PX + 0.3, 4, 1.4), 26), (T_RED, (PX + 0.8, 0.8, 2.3), (PX + 1.2, 4, 1.7), 30)],
    [(T_RED, (RX - 4.5, -13, 6.5), (RX - 3.0, 1, 4.5), 26), (s5, (RX - 3.5, -12.5, 6.2), (RX - 2.5, 1, 4.3), 26)],
    [(s5, (RX + 0.5, -12, 5.2), (RX + 0.5, 1, 3.6), 26), (T_GRAV, (RX + 0.3, -9.5, 4.6), (RX + 0.3, 1, 3.0), 28)],
    [(T_GRAV, (CX + 30, -120, 40), (CX, 40, 0), 26), (T_NING, (CX + 18, -80, 24), (CX, 60, 0), 26)],
    [(T_NING, (-200, -220, 60), (0, 60, 25), 26), (T_12, (-160, -180, 50), (0, 60, 25), 26)],
    [(T_12, (CIN[0] - 4, CIN[1] - 40, 4), (CIN[0], CIN[1] - 8, 6.5), 26), (s8, (CIN[0] - 2, CIN[1] - 28, 4.5), (CIN[0], CIN[1] - 8, 6.5), 26)],
    [(s8, (-150, -240, 90), (0, 60, 25), 26), (TOTAL + 0.5, (-120, -200, 70), (0, 60, 25), 28)],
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

# ============================================================ animação
from mathutils import Vector
def key(o, path, t, val):
    setattr(o, path, val); o.keyframe_insert(path, frame=F(t))
def mkey(m, t, rgb):
    m.diffuse_color = (*rgb, 1); m.keyframe_insert('diffuse_color', frame=F(t))
f_end = int(math.ceil(TOTAL * FPS)) + 1
T_1446 = wt(2, '14h46'); T_TERR = wt(2, 'terremoto'); T_REAT = wt(2, 'reatores'); T_PIOR = wt(2, 'pior')
T_SEM = wt(3, 'Sem'); T_GER = wt(3, 'geradores'); T_SOQ = wt(4, 'Só'); T_TSU = wt(5, 'tsunami')
T_15 = wt(5, '15'); T_10 = wt(5, '10'); T_PROT = wt(5, 'proteção'); T_AGUA = wt(5, 'água'); T_SUB = wt(5, 'subsolo')
T_REL = wt(6, 'relógio'); T_DER = wt(7, 'derreteram'); T_EXP = wt(7, 'explosões'); T_MAIS = wt(7, 'Mais'); T_ALEM = wt(7, 'Além')

for t, c in ((0, SKY), (s3, LAB), (T_SEM, SKY), (T_GER, LAB), (s4, SKY), (T_AGUA, LAB), (s7 + 0.0, LAB), (T_EXP, GREY), (T_MAIS, DUSK), (T_ALEM, GREY)):
    w.color = c; w.keyframe_insert('color', frame=F(t))
set_interp(w, 'CONSTANT')

# energia: janelas, lâmpadas e geradores apagam quando a água chega
for m, on, off in ((WIN, hexc('ffd76a'), hexc('3a3d44')), (LAMP, hexc('fff3c4'), hexc('2c2f36')), (GEN, hexc('2f8f5b'), hexc('1f3b2e'))):
    mkey(m, 0, on); mkey(m, T_SUB - 0.25, on); mkey(m, T_SUB - 0.1, off); mkey(m, T_SUB, on); mkey(m, T_SUB + 0.15, off)
    set_interp(m, 'CONSTANT')
for t, c in ((0, hexc('ff9a3c')), (s6, hexc('ff9a3c')), (T_REL, hexc('ff5a2a')), (T_DER, hexc('ffe9b0'))):
    mkey(CORE, t, c)

# terremoto: prédios tremem
QUAKE = (T_1446, T_1446 + 5.0)
for o in REACT + TURBS + [r for i, r in enumerate(ROOFS)]:
    p = o.location.copy()
    key(o, 'location', QUAKE[0] - 0.05, p.copy())
    tt = QUAKE[0]
    while tt < QUAKE[1]:
        amp = 0.35 * (1 - (tt - QUAKE[0]) / (QUAKE[1] - QUAKE[0]))
        key(o, 'location', tt, (p.x + random.uniform(-amp, amp), p.y + random.uniform(-amp, amp), p.z)); tt += 0.1
    key(o, 'location', QUAKE[1], p.copy())

# torres de energia caem
for k, tw in enumerate(TOWERS):
    key(tw, 'rotation_euler', T_SEM + 0.2 + k * 0.25, (0, 0, 0)); key(tw, 'rotation_euler', T_SEM + 1.4 + k * 0.25, (0, 1.45, 0))

# tsunami (location = centro; frente = y+20)
HIDEW = (0, -420, -200)
WK = [(0, (0, -150, 0), 15), (FOL[0], (0, -105, 0), 15), (FOL[0] + 0.01, HIDEW, 15), (T_PIOR - 0.01, HIDEW, 15),
      (T_PIOR, (0, -700, 0), 10), (s3, (0, -660, 0), 10), (s3 + 0.01, HIDEW, 10), (T_SOQ - 0.01, HIDEW, 5),
      (T_SOQ, (0, -460, 0), 6), (T_15, (0, -170, 0), 15), (T_PROT, (0, -95, 0), 15), (T_PROT + 1.6, (0, -50, 0), 11),
      (T_PROT + 1.61, HIDEW, 15)]
for t, p, h in WK:
    key(WV, 'location', t, p); key(WV, 'scale', t, (1, 1, h / 15))
    key(CREST, 'location', t, (p[0], p[1] + 2, p[2] + h if p[2] > -100 else -200))
for o in (WV, CREST): set_interp(o, 'LINEAR')
key(FLOOD, 'scale', 0, (1, 1, 0.01)); key(FLOOD, 'scale', T_PROT + 0.6, (1, 1, 0.01)); key(FLOOD, 'scale', T_AGUA + 1.0, (1, 1, 15.0))
key(FLOOD, 'scale', s6, (1, 1, 14.5)); key(FLOOD, 'scale', s8, (1, 1, 11.0))
key(GW, 'scale', 0, (1, 1, 0.01)); key(GW, 'scale', T_AGUA, (1, 1, 0.01)); key(GW, 'scale', T_SUB + 0.8, (1, 1, 3.6))

# geradores funcionando (vibram) e bolhas do circuito de água
for g in GENS:
    p = g.location.copy(); tt = T_GER - 0.2
    while tt < T_SUB:
        key(g, 'location', tt, (p.x, p.y, p.z + random.uniform(0, 0.03))); tt += 0.08
    key(g, 'location', T_SUB + 0.1, p.copy())
LOOP = [(RX + 2.4, 5.5), (RX + 5.5, 5.5), (RX + 5.5, 1.0), (RX + 2.4, 1.0)]
def loop_pos(u):
    seg = [(LOOP[i], LOOP[(i + 1) % 4]) for i in range(3)]
    L = [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in seg]; tot = sum(L); d = (u % 1) * tot
    for (a, b), l in zip(seg, L):
        if d <= l:
            x = d / l; return (a[0] + (b[0] - a[0]) * x, 0.3, a[1] + (b[1] - a[1]) * x)
        d -= l
    return (LOOP[-1][0], 0.3, LOOP[-1][1])
for k, o in enumerate(FLOWB):
    for f in range(1, f_end + 1, 2):
        t = (f - 1) / FPS
        if s3 <= t < T_SEM or s6 <= t < T_REL:
            spd = 0.35 if t < T_SEM else max(0.0, 0.35 * (1 - (t - s6) / (T_REL - s6)))
            o.location = loop_pos(k / 10 + (t - s3) * spd)
        else:
            o.location = (RX, 0, -100)
        o.keyframe_insert('location', frame=f)
    set_interp(o, 'LINEAR')
# água do reator baixa e combustível derrete
key(RW, 'scale', 0, (1, 1, 6.0)); key(RW, 'scale', s6 + 0.3, (1, 1, 6.0)); key(RW, 'scale', T_DER, (1, 1, 0.8))
for k, r in enumerate(RODS):
    p = r.location.copy()
    key(r, 'scale', T_DER - 0.6, (1, 1, 1)); key(r, 'scale', T_DER + 1.2, (1.6, 1.6, 0.35))
    key(r, 'location', T_DER - 0.6, p.copy()); key(r, 'location', T_DER + 1.2, (p.x, p.y, 2.4))

# explosões de hidrogênio (unidades 1, 3 e 4)
for i, k in enumerate((0, 2, 3)):
    t0 = T_EXP + i * 0.7
    rf = ROOFS[2 * k]; p = rf.location.copy()
    key(rf, 'location', t0 - 0.02, p.copy()); key(rf, 'rotation_euler', t0 - 0.02, (0, 0, 0))
    key(rf, 'location', t0 + 1.5, (p.x + random.uniform(-6, 6), p.y + random.uniform(-6, 6), p.z + 38))
    key(rf, 'rotation_euler', t0 + 1.5, (random.uniform(-1, 1), random.uniform(-1, 1), 0.4))
    key(rf, 'scale', t0 + 1.0, (1, 1, 1)); key(rf, 'scale', t0 + 1.6, (0, 0, 0))
    for kk, d in DEB:
        if kk != k: continue
        q = d.location.copy()
        key(d, 'scale', t0 - 0.02, (0, 0, 0)); key(d, 'scale', t0, (1, 1, 1)); key(d, 'location', t0, q.copy())
        key(d, 'location', t0 + 2.5, (q.x + random.uniform(-30, 30), q.y + random.uniform(-30, 20), random.uniform(10, 14)))
        key(d, 'rotation_euler', t0 + 2.5, (random.uniform(-6, 6), random.uniform(-6, 6), 0))
    for kk, s_ in SMK:
        if kk != k: continue
        q = s_.location.copy(); rr = random.uniform(6, 11)
        key(s_, 'scale', t0 - 0.02, (0, 0, 0)); key(s_, 'scale', t0 + 1.2, (rr, rr, rr)); key(s_, 'location', t0, q.copy())
        key(s_, 'scale', TOTAL + 1, (rr * 2, rr * 2, rr * 1.8)); key(s_, 'location', TOTAL + 1, (q.x + 25, q.y + 10, q.z + 45))
for kk, s_ in SMK:
    s_.scale = (0, 0, 0); s_.keyframe_insert('scale', frame=1)
for kk, d in DEB:
    d.scale = (0, 0, 0); d.keyframe_insert('scale', frame=1)

# ------------------------------------------------------------ câmera
bpy.ops.object.camera_add(); cam = bpy.context.object; S.camera = cam
cam.data.sensor_fit = 'VERTICAL'; cam.data.clip_start = 0.1; cam.data.clip_end = 5000
bpy.ops.object.empty_add(); tgt = bpy.context.object
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
F0 = FOL[0]
SEGS = [
    [(0.0, (-185, 110, 60), (-70, -110, 0), 26), (F0, (-175, 95, 55), (-70, -100, 0), 26)],
    [(s2, (-150, -150, 85), (0, 30, 15), 26), (T_REAT, (-70, -95, 50), (0, 30, 18), 28)],
    [(T_REAT, (-45, -38, 36), (0, 40, 25), 26), (T_PIOR - 1.0, (-38, -32, 35), (0, 40, 25), 26), (T_PIOR, (-20, -22, 34), (0, -900, 10), 45), (s3, (-18, -20, 34), (0, -900, 10), 55)],
    [(s3, (RX + 1.5, -14, 5.0), (RX + 1.8, 1, 3.8), 26), (T_SEM, (RX + 1.8, -12.5, 4.8), (RX + 1.8, 1, 3.8), 28)],
    [(T_SEM, (160, 60, 22), (120, 170, 20), 30), (T_GER, (150, 70, 20), (120, 170, 18), 30)],
    [(T_GER, (GX - 6, -8, 2.8), (GX, 2, 1.4), 24), (s4, (GX - 4, -7, 2.4), (GX, 2, 1.3), 26)],
    [(s4, (-115, -52, 9), (-40, -300, 4), 26), (s5, (-108, -50, 9), (-40, -300, 4), 28)],
    [(s5, (-200, 130, 75), (-70, -250, 0), 26), (T_15, (-190, 110, 65), (-70, -170, 0), 26), (T_10, (-180, 95, 55), (-70, -120, 0), 26)],
    [(T_10, (-170, 20, 16), (-148, -40, 8), 28), (T_AGUA, (-175, 70, 32), (-148, -40, 9), 28)],
    [(T_AGUA, (GX - 6, -8, 2.6), (GX, 2, 1.2), 24), (s6, (GX - 5, -7.5, 2.8), (GX, 2, 1.2), 26)],
    [(s6, (RX + 1.5, -14, 5.0), (RX + 1.5, 1, 3.6), 26), (T_EXP, (RX + 1.0, -11, 4.4), (RX + 1.0, 1, 3.0), 28)],
    [(T_EXP, (-100, -90, 45), (0, 40, 32), 26), (T_MAIS, (-120, -110, 55), (0, 40, 35), 26)],
    [(T_MAIS, (CX - 70, -130, 45), (CX, 0, 0), 26), (T_ALEM, (CX - 40, -100, 30), (CX, 0, 0), 26)],
    [(T_ALEM, (-200, -260, 120), (0, 30, 20), 26), (s8, (-160, -220, 100), (0, 30, 20), 26)],
    [(s8, (-90, -120, 24), (0, 25, 16), 26), (TOTAL + 0.5, (-75, -105, 22), (0, 25, 16), 28)],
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
    p = list(p)
    if QUAKE[0] <= t < QUAKE[1]:
        amp = 1.2 * (1 - (t - QUAKE[0]) / (QUAKE[1] - QUAKE[0]))
        p = [p[0] + random.uniform(-amp, amp), p[1] + random.uniform(-amp, amp), p[2] + random.uniform(-amp, amp)]
    if T_EXP <= t < T_EXP + 2.5:
        amp = 1.0 * (1 - (t - T_EXP) / 2.5)
        p = [p[0] + random.uniform(-amp, amp), p[1], p[2] + random.uniform(-amp, amp)]
    cam.location = p; cam.keyframe_insert('location', frame=f)
    tgt.location = g; tgt.keyframe_insert('location', frame=f)
    cam.data.lens = l; cam.data.keyframe_insert('lens', frame=f)
for o in (cam, tgt): set_interp(o, 'LINEAR')
set_interp(cam.data, 'LINEAR')

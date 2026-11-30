
# ============================================================ animação
def key(o, path, t, val):
    setattr(o, path, val); o.keyframe_insert(path, frame=F(t))
def mkey(m, t, rgb):
    m.diffuse_color = (*rgb, 1); m.keyframe_insert('diffuse_color', frame=F(t))
f_end = int(math.ceil(TOTAL * FPS)) + 1
T_CONG = wt(3, 'congela'); T_DERIVA = wt(3, 'deriva')
T_ESMAG = wt(4, 'esmagar'); T_AFUND = wt(4, 'afundar'); T_SOZ = wt(4, 'sozinhos'); T_NING = wt(4, 'ninguém')
T_QUEB = wt(5, 'quebrar'); T_BOTES = wt(5, 'botes'); T_ILHA = wt(5, 'ilha')
T_HORIZ = wt(8, 'horizonte'); T_CONTA = wt(9, 'conta'); T_VIVOS = wt(9, 'vivos')
T_2022 = wt(10, '2022'); T_DOC = wt(10, 'documentário')

for t, c in ((0, POLAR), (s6, STORM), (s7, POLAR), (s8, DUSK), (s10, DEEPW)):
    w.color = c; w.keyframe_insert('color', frame=F(t))
set_interp(w, 'CONSTANT')

# navio: navega, congela, é esmagado e afunda
EB = end.location.copy()
for f in range(1, int(F(s5)) + 2, 2):
    t = (f - 1) / FPS
    x = -12 + 12 * ease_io(t / s3) if t < s3 else 0.0
    roll = math.sin(t * 1.1) * 0.03 if t < T_CONG else 0.0
    if t > T_ESMAG: roll = 0.28 * ease_io((t - T_ESMAG) / 3.0) + math.sin(t * 9) * 0.015 * (1 if t < T_AFUND else 0)
    z = 0.3; pitch = 0.0
    if t > T_AFUND:
        u = ease_io((t - T_AFUND) / 4.5); z = 0.3 - 11 * u; pitch = -0.45 * u
    end.location = (EB.x + x, EB.y, EB.z + z - 0.3); end.rotation_euler = (roll, pitch, 0)
    end.keyframe_insert('location', frame=f); end.keyframe_insert('rotation_euler', frame=f)
# gelo fechando
key(icesheet, 'location', 0, (0, 30, -1.2)); key(icesheet, 'location', T_CONG - 0.1, (0, 30, -1.2)); key(icesheet, 'location', T_CONG + 2.5, (0, 30, -0.2))
key(icesheet, 'location', T_QUEB - 0.1, (0, 30, -0.2)); key(icesheet, 'location', T_QUEB + 1.0, (0, 30, -1.2))
for fl in floes:
    p = fl.location.copy(); d = Vector((p.x, p.y - 8, 0)).normalized()
    key(fl, 'location', 0, p.copy()); key(fl, 'location', T_CONG, (p.x - d.x * 4, p.y - d.y * 4, p.z))
camp_floe = floe((10, -4, -0.15), 11, ICE, 'campfloe'); camp_floe.scale = (1, 0.8, 1)
key(camp_floe, 'scale', 0, (0, 0, 0)); key(camp_floe, 'scale', T_QUEB - 0.2, (0, 0, 0)); key(camp_floe, 'scale', T_QUEB, (1, 0.8, 1))
# tripulação aparece no gelo
for k, m_ in enumerate(crew):
    key(m_, 'scale', 0, (0, 0, 0)); key(m_, 'scale', T_ESMAG - 0.6 + k * 0.08, (0, 0, 0)); key(m_, 'scale', T_ESMAG - 0.3 + k * 0.08, (1, 1, 1))
    m_.rotation_euler = (0, 0, math.atan2(-m_.location.y, -m_.location.x) + math.pi / 2); m_.keyframe_insert('rotation_euler', frame=1)
for o in tents + crates:
    key(o, 'scale', 0, (0, 0, 0)); key(o, 'scale', T_SOZ - 0.1, (0, 0, 0)); key(o, 'scale', T_SOZ + 0.5, (1, 1, 1))
    key(o, 'scale', T_BOTES + 1.5, (1, 1, 1)); key(o, 'scale', s6, (1, 1, 1))
# botes partem para a ilha com 9 homens
BP = [b.location.copy() for b in boats3]
def boat_pos(k, t):
    a = BP[k]; dest = Vector((70 - k * 4, 48 + k * 3, 0.05))
    u = ease_io((t - (T_BOTES + 0.8)) / (s6 - T_BOTES - 0.8)) if t > T_BOTES + 0.8 else 0.0
    return a.lerp(dest, u)
for k, b in enumerate(boats3):
    key(b, 'scale', 0, (0, 0, 0)); key(b, 'scale', T_BOTES - 0.3, (0, 0, 0)); key(b, 'scale', T_BOTES + 0.2, (1, 1, 1))
    for f in range(int(F(T_BOTES)), int(F(s6)) + 2, 3):
        t = (f - 1) / FPS; p = boat_pos(k, t)
        b.location = p; b.rotation_euler = (math.sin(t * 2 + k) * 0.05, 0, 0.6); b.keyframe_insert('location', frame=f); b.keyframe_insert('rotation_euler', frame=f)
for i, m_ in enumerate(crew[:9]):
    k = i % 3; ox = -1.6 + (i // 3) * 1.6; off = Vector((ox * math.cos(0.6), ox * math.sin(0.6), -0.28))
    for f in range(int(F(T_BOTES + 0.2)), int(F(s6)) + 2, 3):
        t = (f - 1) / FPS; m_.location = boat_pos(k, t) + off; m_.keyframe_insert('location', frame=f)
    m_.scale = (0.8, 0.8, 0.8); m_.keyframe_insert('scale', frame=F(T_BOTES + 0.2))
for m_ in crew[9:]:
    key(m_, 'scale', T_BOTES + 0.1, (1, 1, 1)); key(m_, 'scale', T_BOTES + 0.4, (0, 0, 0))

# bote James Caird nas ondas
for f in range(int(F(s6)) - 2, int(F(s7)) + 3, 2):
    t = (f - 1) / FPS
    caird.location = (WX + (t - s6) * 0.6, 0, 1.4 + 1.6 * math.sin(t * 1.25))
    caird.rotation_euler = (0.08 * math.sin(t * 1.7), 0.22 * math.cos(t * 1.25), 0)
    caird.keyframe_insert('location', frame=f); caird.keyframe_insert('rotation_euler', frame=f)
# travessia das montanhas
def trail(u):
    u = max(0.0, min(1.0, u)) * (len(TRAIL) - 1); i = min(int(u), len(TRAIL) - 2); k = u - i
    a, b = Vector(TRAIL[i]), Vector(TRAIL[i + 1]); p = a.lerp(b, k); p.z = hmt(p.x, p.y); return p
for j, wk in enumerate(walkers):
    for f in range(int(F(s7)) - 2, int(F(s8)) + 3, 2):
        t = (f - 1) / FPS
        p = trail((t - s7) / (s8 - s7) * 0.9 + 0.05 - j * 0.04)
        wk.location = (p.x, p.y, p.z + 0.04 * abs(math.sin(t * 5 + j))); wk.rotation_euler = (0, 0, math.radians(-40))
        wk.keyframe_insert('location', frame=f); wk.keyframe_insert('rotation_euler', frame=f)
# neve caindo na ilha
for fl in flakes:
    x0, y0 = fl.location.x, fl.location.y; t = s8 + random.uniform(0, 2)
    while t < s10:
        per = random.uniform(2.5, 4)
        fl.location = (x0, y0, 14); fl.keyframe_insert('location', frame=F(t))
        fl.location = (x0 + random.uniform(-1, 1), y0, -0.2); fl.keyframe_insert('location', frame=F(t + per))
        t += per
    set_interp(fl, 'LINEAR')
# navio de resgate e bote
key(yelcho, 'location', 0, (EX + 90, -70, 0.6)); key(yelcho, 'location', T_HORIZ - 0.5, (EX + 90, -70, 0.6))
key(yelcho, 'location', T_CONTA, (EX + 40, -42, 0.6)); key(yelcho, 'location', TOTAL, (EX + 34, -38, 0.6))
key(rboat, 'location', 0, (EX + 36, -36, -0.1)); key(rboat, 'location', T_CONTA - 1, (EX + 36, -36, -0.1)); key(rboat, 'location', T_VIVOS, (EX + 2, -2, -0.1))
for k, wtr in enumerate(waiters):
    p = wtr.location.copy()
    key(wtr, 'location', T_VIVOS - 0.2 + k * 0.03, p.copy())
    key(wtr, 'location', T_VIVOS + 0.1 + k * 0.03, (p.x, p.y, p.z + 0.3)); key(wtr, 'location', T_VIVOS + 0.4 + k * 0.03, p.copy())
    key(wtr, 'location', T_VIVOS + 0.7 + k * 0.03, (p.x, p.y, p.z + 0.25)); key(wtr, 'location', T_VIVOS + 1.0 + k * 0.03, p.copy())

# ------------------------------------------------------------ câmera
bpy.ops.object.camera_add(); cam = bpy.context.object; S.camera = cam
cam.data.sensor_fit = 'VERTICAL'; cam.data.clip_end = 3000
bpy.ops.object.empty_add(); tgt = bpy.context.object
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
SEGS = [
    [(0.0, (-30, -26, 8), (-6, 0, 4), 24), (s2, (-24, -28, 7), (-3, 0, 4), 24), (s3, (4, -32, 8), (0, 0, 4), 24)],
    [(s3, (10, -30, 10), (0, 0, 3.5), 24), (T_DERIVA, (22, -55, 32), (0, 0, 0), 24), (s4, (18, -36, 16), (0, 0, 2), 24)],
    [(s4, (20, -28, 8), (3, -2, 2.5), 24), (T_AFUND, (17, -25, 6), (1, 0, 1.5), 24), (T_SOZ, (19, -16, 3.5), (9, -5, 1.2), 28),
     (T_NING - 0.4, (19, -17, 4), (9, -5, 1.2), 28), (s5, (10, -70, 60), (9, 0, 0), 24)],
    [(s5, (18, -17, 3), (10, -5, 1), 28), (T_QUEB, (22, -20, 5), (12, -4, 0.5), 26), (T_BOTES + 0.5, (24, -19, 4), (15, -8, 0.6), 26), (s6, (58, 28, 5), (68, 47, 0.6), 26)],
    [(s6, (WX + 6, -9, 4), (WX + 1, 0, 1.6), 28), (s7, (WX + 3, -10, 3.2), (WX + 6, 0, 1.6), 28)],
    [(s7, (MX - 24, -16, 5), (MX - 12, -6, 2.5), 28), (s7 + (s8 - s7) * 0.5, (MX - 12, -8, 14), (MX - 1, 5, 11.5), 28), (s8, (MX - 4, 4, 19.5), (MX + 7, 16, 17), 28)],
    [(s8, (EX + 2, -10, 3.2), (EX, 4, 1.4), 26), (T_HORIZ, (EX + 4, -8, 3.5), (EX + 30, -36, 1), 26), (s9, (EX + 2, -9, 3), (EX, 4, 1.2), 26)],
    [(s9, (EX + 2, -9, 3), (EX, 4, 1.2), 26), (s10, (EX - 1, -7, 2.4), (EX, 4, 1.3), 26)],
    [(s10, (DX - 34, -34, 34), (DX, 0, 2), 24), (T_2022 + 1.5, (DX - 18, -10, 5), (DX - 3, 0, 1.6), 26),
     (T_DOC, (DX - 13, -4, 3.6), (DX - 5, -1.5, 1.4), 28), (TOTAL + 0.5, (DX - 20, -16, 7), (DX, 0, 1.6), 24)],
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

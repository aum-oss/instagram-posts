# ============================================================ animação
def key(o, path, t, val):
    setattr(o, path, val); o.keyframe_insert(path, frame=F(t))
f_end = int(math.ceil(TOTAL * FPS)) + 1
T_FURAM = wt(4, 'furam'); T_PORTA = s6 + 1.0; T_REC = wt(7, 'recuperados'); T_DET = wt(7, 'detalhe:')
EXP = S.view_settings
for t, c, e in ((0, DUSK, 0.35), (s2, DAY, 0.55), (s4, INDOOR, 0.45), (s5, NIGHT, -0.1), (s6, INDOOR, 0.5), (s7, INDOOR, 0.35), (s8, NIGHT, -0.1)):
    S.world.color = c; S.world.keyframe_insert('color', frame=F(t)); EXP.exposure = e; EXP.keyframe_insert('exposure', frame=F(t))
set_interp(S.world, 'CONSTANT'); set_interp(S, 'CONSTANT')
LFULL = BKX + 4 - HX
def tun_len(t):
    if t < s2: return LFULL
    if t < s3: return 0.0
    if t < s4: return LFULL * ease_io((t - s3) / (s4 - s3 - 0.8))
    return LFULL
for f in range(1, f_end + 1, 2):
    t = (f - 1) / FPS; L = max(0.001, tun_len(t))
    tunnel.location = (HX + L / 2, -0.05, DEPTH); tunnel.scale = (L, 1, 1)
    tunnel.keyframe_insert('location', frame=f); tunnel.keyframe_insert('scale', frame=f)
    for k, p_ in enumerate(props):
        on = 1.0 if (p_.location.x - HX) < L - 0.5 else 0.0; p_.scale = (on, on, on); p_.keyframe_insert('scale', frame=f)
    for b in bulbs:
        on = 1.0 if (b.location.x - HX) < L - 0.5 else 0.0; b.scale = (on, on, on); b.keyframe_insert('scale', frame=f)
    sh = 1.0 if t < s2 or t >= s3 else 0.0; shaft.scale = (1, 1, sh); shaft.keyframe_insert('scale', frame=f)
    # cavadores na ponta do túnel
    for j, dg in enumerate(diggers):
        if s3 <= t < s4:
            x = HX + max(0.5, L - 0.6 - j * 1.4); sc = 1.0
        elif t < s2:
            x = HX + 6 + j * 15; sc = 1.0
        else: x = HX; sc = 0.0
        dg.location = (x, -0.5, DEPTH - 0.65 + 0.03 * abs(math.sin(t * 7 + j))); dg.rotation_euler = (0, 0, -math.pi / 2); dg.scale = (sc, sc, sc)
        for p_ in ('location', 'rotation_euler', 'scale'): dg.keyframe_insert(p_, frame=f)
    # bacias de dinheiro indo do banco para a casa
    for j, tb in enumerate(tubs):
        if t < s2 or (s5 <= t < s6):
            u = ((t * 0.05 + j / len(tubs)) % 1.0); x = BKX + 2 - (BKX + 2 - HX - 1) * u; sc = 1.0
        else: x = HX; sc = 0.0
        tb.location = (x, -0.5, DEPTH - 0.6); tb.scale = (sc, sc, sc); tb.keyframe_insert('location', frame=f); tb.keyframe_insert('scale', frame=f)
# caminhonete indo e vindo, sacos de terra
for f in range(int(F(s2)) - 2, int(F(s3)) + 3, 3):
    t = (f - 1) / FPS; u = (t - s2) / (s3 - s2)
    truck.location = (HX - 16 + 10 * ease_io(min(1, u * 1.6)), 5.6, 0); truck.keyframe_insert('location', frame=f)
# caixa-forte: broca e buraco
key(drill, 'location', 0, (VX - 0.5, -2.5, -1.2)); key(drill, 'location', T_FURAM - 0.3, (VX - 0.5, -2.5, -1.2)); key(drill, 'location', T_FURAM + 1.2, (VX - 0.5, -2.5, 0.5)); key(drill, 'location', s5, (VX - 0.5, -2.5, -1.5))
for f in range(int(F(s4)), int(F(s5)) + 2, 2):
    t = (f - 1) / FPS; drill.rotation_euler = (0, 0, t * 20); drill.keyframe_insert('rotation_euler', frame=f)
key(holeV, 'scale', 0, (0, 0, 1)); key(holeV, 'scale', T_FURAM + 1.0, (0, 0, 1)); key(holeV, 'scale', T_FURAM + 1.6, (1, 1, 1))
for o in conts:
    if o.name.startswith('stk'): key(o, 'scale', 0, (1, 1, 1)); key(o, 'scale', s5, (1, 1, 1)); key(o, 'scale', s5 + 0.01, (0, 0, 0))
# segunda-feira: porta abre, funcionários entram
key(door, 'location', 0, (VX + 6.85, -2, 2.2)); key(door, 'location', T_PORTA, (VX + 6.85, -2, 2.2)); key(door, 'location', T_PORTA + 1.2, (VX + 7.6, -4.3, 2.2))
for k, e in enumerate(emps):
    key(e, 'location', 0, (VX + 10 + k, -2 + (k - 1) * 0.8, 0)); key(e, 'location', T_PORTA + 0.8, (VX + 10 + k, -2 + (k - 1) * 0.8, 0)); key(e, 'location', T_PORTA + 3.5, (VX + 2.5 + k * 0.9, -2.2 + (k - 1) * 0.9, 0))
    e.rotation_euler = (0, 0, -math.pi / 2); e.keyframe_insert('rotation_euler', frame=1)
# as notas: só ~20 de 164 milhões voltaram
random.seed(5)
keep = set(random.sample(range(40), 5))
for k, st in enumerate(stacks):
    key(st, 'scale', 0, (1, 1, 1))
    if k not in keep:
        t0 = T_REC - 1.2 + random.uniform(0, 1.2); key(st, 'scale', t0, (1, 1, 1)); key(st, 'scale', t0 + 0.3, (0, 0, 0))

# ------------------------------------------------------------ câmera
bpy.ops.object.camera_add(); cam = bpy.context.object; S.camera = cam
cam.data.sensor_fit = 'VERTICAL'; cam.data.clip_end = 3000
bpy.ops.object.empty_add(); tgt = bpy.context.object
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
SEGS = [
    [(0.0, (BKX - 6, -13, -2.2), (BKX - 12, 0, DEPTH + 0.3), 26), (s2, (BKX - 12, -12, -2.0), (BKX - 18, 0, DEPTH + 0.3), 26)],
    [(s2, (HX + 12, -10, 3.4), (HX - 2, 8, 3.2), 26), (s2 + 6, (HX + 9, -8, 2.8), (HX - 2, 8, 3.6), 26), (s3, (HX + 7, -7, 2.6), (HX - 1, 8, 4.0), 26)],
    [(s3, (HX + 8, -14, -1.5), (HX + 4, 0, DEPTH + 0.5), 26), (s4 - 1.5, (BKX - 4, -16, -1.5), (BKX - 10, 0, DEPTH + 0.5), 26), (s4, (BKX - 2, -16, -1.5), (BKX - 6, 0, DEPTH + 0.5), 26)],
    [(s4, (VX + 3.5, -8, 2.6), (VX - 0.5, -2.5, 0.3), 26), (s5, (VX + 2.5, -6.5, 2.0), (VX - 0.5, -2.5, 0.2), 28)],
    [(s5, (BKX - 4, -14, -2.5), (BKX - 10, 0, DEPTH), 26), (s6, (HX + 12, -14, -2.5), (HX + 6, 0, DEPTH), 26)],
    [(s6, (VX - 4, -9, 3.4), (VX + 2, 0, 1.2), 24), (s7, (VX - 2, -8, 3.0), (VX, -2, 0.4), 26)],
    [(s7, (MX + 1, -18, 9), (MX, 0, 0.5), 24), (T_REC, (MX + 1, -16, 8), (MX, 0, 0.5), 24), (s8, (MX + 1, -15, 7.5), (MX, 0, 0.5), 24)],
    [(s8, (BKX + 4, -40, 10), (2, 10, 1), 24), (TOTAL + 0.5, (8, -62, 18), (2, 10, 0), 24)],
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

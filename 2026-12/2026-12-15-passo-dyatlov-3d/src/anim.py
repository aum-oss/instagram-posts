# ============================================================ animação
def key(o, path, t, val):
    setattr(o, path, val); o.keyframe_insert(path, frame=F(t))
def mkey(m, t, rgb):
    m.diffuse_color = (*rgb, 1); m.keyframe_insert('diffuse_color', frame=F(t))
f_end = int(math.ceil(TOTAL * FPS)) + 1
T_ERR = wt(1, 'Errado'); T_FEV = wt(2, 'Fevereiro'); T_NOVE = wt(2, 'Nove'); T_SEM = wt(2, 'Semanas')
T_ELES = wt(2, 'Eles'); T_TEO = wt(3, 'Teorias'); T_CORP = wt(4, 'Os'); T_MAI = wt(4, 'maioria')
T_RESP = wt(5, 'resposta'); T_CAV = wt(6, 'cavaram'); T_DUR = wt(6, 'Durante'); T_VENTO = wt(6, 'vento')
T_PLACA = wt(6, 'placa'); T_SOLT = wt(6, 'soltou'); T_CAIU = wt(6, 'caiu'); T_PAN = wt(6, 'pânico')
T_FUG = wt(6, 'fugiram'); T_2020 = wt(6, 'Em', 1); T_NADA = wt(7, 'nada')

for t, c in ((0, NIGHT), (T_FEV, DAWN), (T_NOVE, NIGHT), (T_NADA, DEEP), (s8, NIGHT)):
    w.color = c; w.keyframe_insert('color', frame=F(t))
set_interp(w, 'CONSTANT')

# G5: só o degrau fica aceso no fim
mkey(CUTM, 0, hexc('6f86a3')); mkey(CUTM, T_CAV - 0.3, hexc('6f86a3')); mkey(CUTM, T_CAV + 0.3, hexc('ffb03a'))
mkey(CUTM, T_DUR, hexc('ffb03a')); mkey(CUTM, T_DUR + 0.4, hexc('6f86a3'))
mkey(CUTM, T_NADA - 0.2, hexc('6f86a3')); mkey(CUTM, T_NADA + 0.3, hexc('ffb03a'))
for m, c in ((SNOW, '6f86a3'), (TENT, '8a7a4a'), (SLAB, 'c9d6e6'), (TREE, '1f3a2e'), (PRINT, '2a3850')):
    mkey(m, T_NADA - 0.2, hexc(c)); mkey(m, T_NADA + 0.3, tuple(x * 0.35 for x in hexc(c))); mkey(m, s8, tuple(x * 0.35 for x in hexc(c))); mkey(m, s8 + 0.4, hexc(c))

# estados da barraca/placa/corte em cada local
# U = em pé, sem placa | F = encontrada (amassada, placa caída) ; slit = corte visível
DOWNROT = (0.12, 0, 0)
def site_state(S_, t, state, slit, up_scale=0.06):
    ox = S_['ox']; tent, sl, slab = S_['tent'], S_['slit'], S_['slab']
    key(sl, 'scale', t, (1, 1, 1) if slit else (0, 0, 0))
    if state == 'F':
        key(tent, 'scale', t, (1, 1, 0.45))
        key(slab, 'location', t, (ox, 0.6, TZ + 0.95)); key(slab, 'rotation_euler', t, DOWNROT); key(slab, 'scale', t, (0.8, 0.9, 0.55))
    else:
        key(tent, 'scale', t, (1, 1, 1))
        key(slab, 'location', t, (ox, SLAB_UP[1], SLAB_UP[2])); key(slab, 'rotation_euler', t, (math.atan(K), 0, 0)); key(slab, 'scale', t, (1, 1, up_scale) if up_scale > 0.07 else (0, 0, 0))
E = 0.04
for S_ in SITES:
    site_state(S_, 0, 'U', True)
    site_state(S_, T_NOVE - E, 'U', True); site_state(S_, T_NOVE, 'U', False)
    site_state(S_, T_SEM - E, 'U', False); site_state(S_, T_SEM, 'F', True)
    site_state(S_, s6 - E, 'F', True); site_state(S_, s6, 'U', False)
    site_state(S_, T_VENTO - 0.3, 'U', False); site_state(S_, T_VENTO, 'U', False, 0.08); site_state(S_, T_PLACA, 'U', False, 1.0); site_state(S_, T_SOLT, 'U', False, 1.0)
    site_state(S_, T_CAIU + 0.35, 'F', False); site_state(S_, T_PAN + 0.2, 'F', False); site_state(S_, T_PAN + 0.5, 'F', True)
    for o in (S_['tent'], S_['slab']): set_interp(o, 'LINEAR')
    set_interp(S_['slit'], 'CONSTANT')
    # pulos instantâneos entre estados (sem interpolar)
    for t0 in (T_NOVE, T_SEM, s6):
        pass

# grupo: acampando (nove) -> some -> fuga (eles tinham fugido) -> longe -> fuga no pânico
def place(o, t, x, y, rz=0.0, hide=False):
    key(o, 'location', t, (x, y, (zs(y) + 0.45) if not hide else -500)); key(o, 'rotation_euler', t, (0, 0, rz))
CAMP = [(-6 + k * 1.3, -4.5 - (k % 3) * 0.9) for k in range(9)]
for k, o in enumerate(GROUP):
    x0, y0 = CAMP[k]
    place(o, 0, x0, y0, hide=True)
    place(o, T_NOVE - 0.05, x0, y0, hide=True); place(o, T_NOVE, x0, y0, 0.2 * (k - 4))
    place(o, T_SEM - 0.05, x0, y0, 0.2 * (k - 4)); place(o, T_SEM, x0, y0, hide=True)
    # fuga 1 (26–29 s): descendo
    fx = -3 + k * 0.8
    place(o, T_ELES - 0.05, fx, -5 - k * 0.6, hide=True); place(o, T_ELES, fx, -5 - k * 0.6, math.pi)
    place(o, s3, fx * 1.2, -40 - k * 1.5, math.pi)
    place(o, s3 + 0.05, 0, 0, hide=True)
    # longe, perto da floresta (38–48 s)
    place(o, T_CORP - 0.05, 0, 0, hide=True); place(o, T_CORP, fx * 3, -200 - k * 4, math.pi)
    place(o, s5, fx * 3.5, -240 - k * 4, math.pi); place(o, s5 + 0.05, 0, 0, hide=True)
    # fuga no pânico (63–68 s)
    place(o, T_PAN - 0.05, 0, 0, hide=True); place(o, T_PAN + 0.3, fx * 0.5, -3.0, math.pi)
    place(o, T_2020, fx * 1.4, -45 - k * 1.5, math.pi); place(o, T_2020 + 0.05, 0, 0, hide=True)
for o in GROUP: set_interp(o, 'LINEAR')
# pegadas só depois da fuga
for k, p in enumerate(PRINTS):
    key(p, 'scale', 0, (0, 0, 0)); key(p, 'scale', T_ELES + k * 0.02, (0, 0, 0)); key(p, 'scale', T_ELES + k * 0.02 + 0.1, (1, 1, 1))
    key(p, 'scale', s6 - 0.05, (1, 1, 1)); key(p, 'scale', s6, (0, 0, 0)); key(p, 'scale', T_FUG + k * 0.02, (0, 0, 0)); key(p, 'scale', T_FUG + k * 0.02 + 0.1, (1, 1, 1))
    set_interp(p, 'CONSTANT')
# vento soprando neve (sempre um pouco; forte durante o acúmulo)
for k, o in enumerate(FLAKES):
    ph = random.random(); zo = random.uniform(0.4, 3.0)
    xo = random.uniform(-9, 9) if k % 2 == 0 else CX + random.uniform(-4.5, 4.5)
    for f in range(1, f_end + 1, 2):
        t = (f - 1) / FPS
        strong = T_DUR <= t < T_SOLT
        spd = 0.9 if strong else 0.25
        u = (ph + t * spd) % 1
        y = 30 - u * 26; x = xo + (u - 0.5) * 4
        o.location = (x, y, zs(y) + zo * (1 - u * 0.6))
        o.keyframe_insert('location', frame=f)
    set_interp(o, 'LINEAR')
# pino no mapa pulsa
for k in range(0, int(TOTAL), 1):
    key(PINO, 'scale', k, (1, 1, 1)); key(PINO, 'scale', k + 0.5, (1.25, 1.25, 1.25))

# ------------------------------------------------------------ câmera
bpy.ops.object.camera_add(); cam = bpy.context.object; S.camera = cam
cam.data.sensor_fit = 'VERTICAL'; cam.data.clip_start = 0.05; cam.data.clip_end = 8000
bpy.ops.object.empty_add(); tgt = bpy.context.object
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
F0 = FOL[0]
TT = (0, 0, TZ + 0.6)
SEGS = [
    [(0.0, (8.5, -10.5, TZ + 4.6), (0.3, 0, TZ + 1.1), 24), (F0, (7.6, -9.4, TZ + 4.2), (0.3, 0, TZ + 1.05), 25)],
    [(T_FEV, (MX - 900, -1300, 650), (MX, 0, 120), 26), (T_NOVE, (MX - 420, -700, 360), (MX - 40, -60, 150), 28)],
    [(T_NOVE, (-14, -24, zs(-24) + 7), (0, 0, TZ - 1.2), 26), (T_SEM, (-8, -17, zs(-17) + 5), (0, 0, TZ - 1.0), 28)],
    [(T_SEM, (4.5, -9, TZ + 2.4), (0.4, 0, TZ + 1.0), 26), (T_ELES, (3.5, -7, TZ + 2.0), (0.4, 0, TZ + 0.9), 28)],
    [(T_ELES, (10, 8, zs(8) + 6), (0, -30, zs(-30)), 26), (s3, (8, 2, zs(2) + 5), (0, -45, zs(-45)), 26)],
    [(s3, (-40, -40, zs(-40) + 26), (0, 0, TZ), 24), (s4, (40, -40, zs(-40) + 26), (0, 0, TZ), 24)],
    [(s4, (25, 15, zs(15) + 40), (0, -150, zs(-150)), 24), (s5, (20, -40, zs(-40) + 40), (0, -230, zs(-230)), 26)],
    [(s5, (8, -6, TZ + 1.6), (0, 0, TZ + 0.3), 26), (s6, (12, -1.5, TZ + 0.9), (0, 0.5, TZ + 0.4), 30)],
    [(s6, (CX - 17, -13, TZ + 4.5), (CX, 2.2, TZ + 0.7), 32), (T_PAN, (CX - 15, -12, TZ + 4.0), (CX, 2.2, TZ + 0.7), 34)],
    [(T_PAN, (-6, -5, zs(-5) + 5), (0, -22, zs(-22)), 26), (T_2020, (-5, -9, zs(-9) + 5.5), (0, -40, zs(-40)), 26)],
    [(T_2020, (-30, -45, zs(-45) + 30), (0, 0, TZ), 40), (s7, (-20, -35, zs(-35) + 22), (0, 0, TZ), 40)],
    [(s7, (CX - 17, -13, TZ + 4.5), (CX, 2.2, TZ + 0.7), 32), (s8, (CX - 15, -12, TZ + 4.0), (CX, 2.2, TZ + 0.7), 34)],
    [(s8, (14, -18, TZ + 9), (0, 0, TZ + 0.5), 26), (TOTAL + 0.5, (10, -14, TZ + 7), (0, 0, TZ + 0.5), 28)],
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

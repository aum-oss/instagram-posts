# ============================================================ animação
f_end = int(math.ceil(TOTAL * FPS)) + 1
EXP = S.view_settings
for t, e in ((0, 0.6), (s2, 1.3), (s4, 0.5), (s5, 1.35), (s6, 1.05), (s7, 0.42), (s8, 0.85), (s9, 0.95)):
    EXP.exposure = e; EXP.keyframe_insert('exposure', frame=F(t))
set_interp(S, 'CONSTANT')
HIDE = Vector((0, 0, -900))
SLIDE0 = s3 + 4.5; SLIDE1 = s3 + 9.5

def vis_key(o, ranges, home):
    """mostra o objeto (em home) só dentro dos intervalos; constante."""
    last = None
    for f in range(1, f_end + 1):
        t = (f - 1) / FPS
        on = any(a <= t < b for a, b in ranges)
        if on != last:
            o.location = home if on else HIDE; o.keyframe_insert('location', frame=f); last = on
    set_interp(o, 'CONSTANT')

# plano de voo
def plane_pos(t):
    x = -900 + 80 * (t - s2)
    z = 900.0
    if t > s3: z = 900 - 120 * ease_io((t - s3) / 4.5)
    return Vector((x, -300, z))
for f in range(1, f_end + 1, 2):
    t = (f - 1) / FPS
    if s2 - 0.1 <= t < SLIDE0:
        PL.location = plane_pos(t)
        pitch = 0.16 * ease_io((t - s3) / 1.5) if t > s3 else 0.0
        PL.rotation_euler = (pitch, 0.03 * math.sin(t * 0.8), math.pi / 2)
    else:
        PL.location = HIDE
    PL.keyframe_insert('location', frame=f); PL.keyframe_insert('rotation_euler', frame=f)
set_interp(PL, 'LINEAR')

# deslizamento dos destroços
def wreck_y(t):
    if t < SLIDE0: return 140.0
    u = min(1.0, (t - SLIDE0) / (SLIDE1 - SLIDE0)); u = 1 - (1 - u) ** 2.2
    return 140.0 * (1 - u)
for f in range(1, f_end + 1, 2):
    t = (f - 1) / FPS
    if t < SLIDE0 and not (t < s2):
        WE.location = HIDE
    else:
        y = wreck_y(t) if t >= SLIDE0 else 0.0
        WE.location = (0, y, gz(0, y) + 0.9)
    WE.keyframe_insert('location', frame=f)
    for k, o in enumerate(SPR):
        if SLIDE0 <= t < SLIDE1 + 0.6:
            y = wreck_y(t); ph = (t * 1.7 + k * 0.37) % 1.0
            o.location = (random.Random(k).uniform(-4, 4) * (0.5 + ph), y + 9 + ph * 10, gz(0, y + 9 + ph * 10) + 1 + ph * 4)
            sc = (1 - ph) * (1.0 if t < SLIDE1 else max(0, 1 - (t - SLIDE1) / 0.6)); o.scale = (sc, sc, sc)
        else:
            o.location = HIDE; o.scale = (1, 1, 1)
        o.keyframe_insert('location', frame=f); o.keyframe_insert('scale', frame=f)
set_interp(WE, 'LINEAR')
for o in SPR: set_interp(o, 'LINEAR')

# figuras e rádio ao lado da fuselagem: abertura e cenas 6 em diante (exceto avalanche)
for o in (RAD, suit, L1, L2, L3):
    vis_key(o, [(0, s2), (s6, s7)], o.location.copy())
vis_key(D1, [(s8, TOTAL + 1)], D1.location.copy()); vis_key(D2, [(s8, TOTAL + 1)], D2.location.copy())
for o in (WING, TAILP): vis_key(o, [(s3, TOTAL + 1)], o.location.copy())
vis_key(CLOUD, [], CLOUD.location.copy())

# avião de busca
for f in range(1, f_end + 1, 2):
    t = (f - 1) / FPS
    if s5 <= t < s6:
        u = (t - s5) / (s6 - s5); SARP.location = (-110 + 240 * u, -14.5, Z0 + 26); SARP.rotation_euler = (0, 0.05, math.pi / 2)
    else: SARP.location = HIDE
    SARP.keyframe_insert('location', frame=f); SARP.keyframe_insert('rotation_euler', frame=f)
set_interp(SARP, 'LINEAR')

# avalanche: o monte sobe e cobre os destroços
M0, M1 = s7 + 3.4, s7 + 5.2
for f in range(1, f_end + 1, 2):
    t = (f - 1) / FPS
    if t < M0: z = -6.0
    elif t < s8: z = -4.0 * (1 - ease_io((t - M0) / (M1 - M0)))
    else: z = -1.7
    MOUND.location = (0, 0, z); MOUND.keyframe_insert('location', frame=f)
set_interp(MOUND, 'LINEAR')
V3 = lambda v: tuple(v)
def dense(t0, t1, fpos, ftgt, lens, step=0.5):
    n = max(7, int((t1 - t0) / step)); return [(t0 + (t1 - t0) * k / n, V3(fpos(t0 + (t1 - t0) * k / n)), V3(ftgt(t0 + (t1 - t0) * k / n)), lens) for k in range(n + 1)]

bpy.context.view_layer.update()
WE.location = WR_REST; bpy.context.view_layer.update()
MW = WE.matrix_world.copy()
def Wl(x, y, z): return MW @ Vector((x, y, z))
RA = Vector((RX[0], RX[1], RZ + 0.62))

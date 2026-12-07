# ------------------------------------------------ montanhas distantes: cópias do terreno ao redor
for k, (dx, dy) in enumerate([(-1, 0), (1, 0), (0, 1), (0, -1), (-1, 1), (1, 1), (-1, -1), (1, -1)]):
    o = bpy.data.objects.new('far%d' % k, g.data); S.collection.objects.link(o)
    o.location = (dx * SZ, dy * SZ, -60); o.rotation_euler = (0, 0, (k % 4) * math.pi / 2); o.scale = (1, 1, 1.7)
# ============================================================ animação
f_end = int(math.ceil(TOTAL * FPS)) + 1
EXP = S.view_settings
for t, e in ((0, 0.95), (s2, 1.25), (s3, 1.3), (s4, 1.25), (s5, 1.15), (s8, 1.35), (s9, 0.62), (s10, 0.55)):
    EXP.exposure = e; EXP.keyframe_insert('exposure', frame=F(t))
set_interp(S, 'CONSTANT')
HIDE = Vector((0, 0, -900))
def place(o, p, yaw, bob=0.0):
    o.location = (p.x, p.y, p.z + bob); o.rotation_euler = (0, 0, yaw)
def yaw_to(a, b):  # figura olha para -y por padrão
    d = b - a; return math.atan2(-d.x, d.y) + math.pi
def lerpv(a, b, u): return a + (b - a) * u
def onpath(pts, u):
    L = [(pts[i + 1] - pts[i]).length for i in range(len(pts) - 1)]; d = u * sum(L)
    for i, l in enumerate(L):
        if d <= l: p = lerpv(pts[i], pts[i + 1], d / l); return p, yaw_to(pts[i], pts[i + 1])
        d -= l
    return pts[-1].copy(), yaw_to(pts[-2], pts[-1])

W0 = Vector((-4, -14, 0)); W1 = Vector((-34, -2, 0))
TURN = wt(2, 'volta') if True else s2 + 8
SDOWN0 = Vector((SUM.x - 12, SUM.y - 3, 0)); SDOWN1 = Vector((SUM.x - 50, SUM.y - 16, 0))
for p in (W0, W1, SDOWN0, SDOWN1): p.z = gz(p.x, p.y)
def at_ground(p): return Vector((p.x, p.y, gz(p.x, p.y)))
for f in range(1, f_end + 1, 2):
    t = (f - 1) / FPS
    bob = 0.04 * abs(math.sin(t * 6.5))
    # NANDO / ROB
    if t < s2:   # recap: subindo pela encosta
        u = 0.80 + 0.06 * (t / s2); p, y = onpath(ROUTE, u); p = at_ground(p)
        place(NANDO, p, y, bob); q = at_ground(p + Vector((-2.6, 1.8, 0))); place(ROB, q, y, bob * 0.8)
    elif t < s3:  # partida da fuselagem
        u = ease_io((t - s2 - 1.5) / 11.0); p = at_ground(lerpv(W0, W1, u)); y = yaw_to(W0, W1)
        place(NANDO, p, y, bob if 0 < u < 1 else 0); place(ROB, at_ground(p + Vector((1.6, -1.4, 0))), y, bob if 0 < u < 1 else 0)
    elif t < s4:  # no cume, olhando para oeste
        place(NANDO, at_ground(SUM + Vector((-1.5, 0, 0))), -math.pi / 2, 0)
        q = at_ground(SUM + Vector((2.6, -1.2, 0))); place(ROB, q, -math.pi / 2, 0)
    elif t < s5:  # descendo
        u = (t - s4) / (s5 - s4); p = at_ground(lerpv(SDOWN0, SDOWN1, u)); y = yaw_to(SDOWN0, SDOWN1)
        place(NANDO, p, y, bob); place(ROB, at_ground(p + Vector((2.0, 1.6, 0))), y, bob)
    else:
        NANDO.location = HIDE; ROB.location = HIDE
    for o in (NANDO, ROB): o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
    # TINTIN: sai junto e volta
    if s2 <= t < s3:
        if t < TURN:
            u = ease_io((t - s2 - 1.5) / 11.0); p = at_ground(lerpv(W0, W1, u) + Vector((-1.2, 1.6, 0))); place(TIN, p, yaw_to(W0, W1), bob if u > 0 else 0)
        else:
            u0 = ease_io((TURN - s2 - 1.5) / 11.0); p0 = at_ground(lerpv(W0, W1, u0) + Vector((-1.2, 1.6, 0)))
            v = min(1.0, (t - TURN) / 4.5); p = at_ground(lerpv(p0, W0 + Vector((2, 2, 0)), v)); place(TIN, p, yaw_to(p0, W0), bob)
    else: TIN.location = HIDE
    TIN.keyframe_insert('location', frame=f); TIN.keyframe_insert('rotation_euler', frame=f)
for o in (NANDO, ROB, TIN): set_interp(o, 'LINEAR')

# rio: espuma correndo
for k, fo in enumerate(FOAMS):
    x0 = fo.location.x
    for f in (1, f_end):
        t = (f - 1) / FPS; fo.location.x = x0 + 9 * t; fo.keyframe_insert('location', frame=f)
    set_interp(fo, 'LINEAR')
# tropeiro: parado na margem norte, depois galopa
RP0 = Vector((VX + 20, VY + 17, 0)); RP0.z = vz(RP0.x, RP0.y)
RP1 = Vector((VX + 85, VY + 80, 0)); RP1.z = vz(RP1.x, RP1.y)
for f in range(1, f_end + 1, 2):
    t = (f - 1) / FPS
    if t < s7: p = RP0.copy(); yw = 0.0; b = 0
    else:
        u = min(1.0, (t - s7) / 3.6); p = lerpv(RP0, RP1, u); p.z = vz(p.x, p.y); yw = yaw_to(RP0, RP1); b = 0.12 * abs(math.sin(t * 9))
    RIDE.location = (p.x, p.y, p.z + b); RIDE.rotation_euler = (0, 0, yw)
    RIDE.keyframe_insert('location', frame=f); RIDE.keyframe_insert('rotation_euler', frame=f)
set_interp(RIDE, 'LINEAR')
# pedra com bilhete atravessando o rio
TH0 = wt(6, 'joga') - 0.1; TH1 = TH0 + 1.4
PA = Vector((VX - 2.0, VY - 15.4, vz(VX - 2, VY - 16) + 1.9)); PB = Vector((VX + 17.0, VY + 14.5, vz(VX + 17, VY + 14.5) + 0.2))
for f in range(1, f_end + 1):
    t = (f - 1) / FPS
    if TH0 <= t < s7:
        u = min(1.0, (t - TH0) / (TH1 - TH0)); p = lerpv(PA, PB, u); p.z += 9 * 4 * u * (1 - u); ROCKN.location = p
    else: ROCKN.location = HIDE
    ROCKN.keyframe_insert('location', frame=f)
set_interp(ROCKN, 'LINEAR')

# helicópteros chegando
HL1 = Vector((15, -15, 0)); HL1.z = gz(HL1.x, HL1.y) + 1.55
HL2 = Vector((-3, -26, 0)); HL2.z = gz(HL2.x, HL2.y) + 1.55
for e, rot, land, start, delay in ((H1, R1, HL1, HL1 + Vector((-150, 150, 85)), 0.0), (H2, R2, HL2, HL2 + Vector((-170, 120, 100)), 1.0)):
    for f in range(1, f_end + 1, 2):
        t = (f - 1) / FPS
        if s8 <= t < s9:
            u = ease_io((t - s8 - delay) / 7.0); p = lerpv(start, land, u)
            hov = (1 - u) * 1.0
            e.location = (p.x, p.y, p.z + hov * math.sin(t * 2)); e.rotation_euler = (0.08 * (1 - u), 0, yaw_to(start, land) + math.pi)
        else: e.location = HIDE
        e.keyframe_insert('location', frame=f); e.keyframe_insert('rotation_euler', frame=f)
        rot.rotation_euler = (0, 0, t * 25.0); rot.keyframe_insert('rotation_euler', frame=f)
    set_interp(e, 'LINEAR'); set_interp(rot, 'LINEAR')

V3 = lambda v: tuple(v)
def dense(t0, t1, fpos, ftgt, lens, step=0.5):
    n = max(7, int((t1 - t0) / step)); return [(t0 + (t1 - t0) * k / n, V3(fpos(t0 + (t1 - t0) * k / n)), V3(ftgt(t0 + (t1 - t0) * k / n)), lens) for k in range(n + 1)]

# ------------------------------------------------ otimização: esconder o que não aparece em cada cena
def vis_ranges(objs, ranges):
    for o in objs:
        last = None
        for f in range(1, f_end + 1):
            t = (f - 1) / FPS
            on = any(a <= t < b for a, b in ranges)
            if on != last:
                o.hide_render = not on; o.keyframe_insert('hide_render', frame=f); last = on
FARS = [o for o in S.objects if o.name.startswith('far')]
VALLEY = [o for o in S.objects if o.name in ('valley', 'river') or o.name.startswith(('foam', 'vrock', 'bush', 'b1', 'b2', 'horse', 'rider', 'hat', 'rockn'))]
ANDES = [o for o in S.objects if o.name.startswith(('terrain', 'rockb', 'wreck', 'bags', 'drift', 'st', 'nando', 'rob', 'tin', 'h1', 'h2'))]
vis_ranges(FARS, [(0, s2), (s3, s5)])
vis_ranges(VALLEY, [(s5, s8)])
vis_ranges(ANDES, [(0, s5), (s8, TOTAL + 1)])

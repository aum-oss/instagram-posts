# ------------------------------------------------------------ câmera
bpy.ops.object.camera_add(); cam = bpy.context.object; S.camera = cam
cam.data.sensor_fit = 'VERTICAL'; cam.data.clip_start = 0.3; cam.data.clip_end = 8000
bpy.ops.object.empty_add(); tgt = bpy.context.object
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
def gp(x, y, dz): return (x, y, gz(x, y) + dz)
def nando_at(t):
    u = 0.80 + 0.06 * (t / s2); p, y = onpath(ROUTE, u); return Vector((p.x, p.y, gz(p.x, p.y)))
RV = Vector((VX, VY, vz(VX, VY)))
def vp(dx, dy, dz): return (VX + dx, VY + dy, vz(VX + dx, VY + dy) + dz)
SEGS = [
    dense(0.0, s2, lambda t: nando_at(t) + Vector((7, -6, 1.7)), lambda t: nando_at(t) + Vector((-6, 4, 0.4)), 26),
    [(s2, gp(50, -10, 9), gp(-20, -6, 1), 30), (s3, gp(44, -9, 8), gp(-24, -5, 1), 30)],
    [(s3, V3(SUM + Vector((14, -1.5, 4.5))), V3(SUM + Vector((-300, -10, -20))), 28), (s4, V3(SUM + Vector((11, -1.2, 3.8))), V3(SUM + Vector((-300, -10, -15))), 28)],
    dense(s4, s5, lambda t: at_ground(lerpv(SDOWN0, SDOWN1, (t - s4) / (s5 - s4))) + Vector((-14, -8, 4)), lambda t: at_ground(lerpv(SDOWN0, SDOWN1, (t - s4) / (s5 - s4))) + Vector((0, 0, 1.2)), 30),
    [(s5, vp(-10, -34, 2.4), vp(6, 5, 2.0), 34), (s6, vp(-9.5, -32, 2.3), vp(6, 5, 2.0), 36)],
    [(s6, vp(-9, -31, 6.5), vp(10, 6, 2.0), 32), (s7, vp(-8.5, -30, 6.2), vp(10, 6, 2.0), 32)],
    [(s7, vp(-10, -34, 2.4), vp(20, 30, 2.5), 34), (s8, vp(-9.5, -32, 2.3), vp(45, 60, 3), 34)],
    [(s8, gp(70, -80, 24), (0, -8, Z0 + 6), 30), (s9, gp(52, -60, 16), (0, -8, Z0 + 3), 30)],
    [(s9, gp(-60, -110, 30), (0, 0, Z0 + 2), 30), (s10, gp(-70, -130, 40), (0, 0, Z0 + 2), 30)],
    [(s10, gp(-70, -130, 40), (0, 0, Z0 + 2), 30), (TOTAL + 0.5, gp(-90, -170, 70), (0, 10, Z0 + 10), 30)],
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
        u = (t - a[0]) / (b[0] - a[0]) if len(ks) > 6 else ease_io((t - a[0]) / (b[0] - a[0]))
        p, g = lerp(a[1], b[1], u), lerp(a[2], b[2], u); l = a[3] + (b[3] - a[3]) * u
    cam.location = p; cam.keyframe_insert('location', frame=f)
    tgt.location = g; tgt.keyframe_insert('location', frame=f)
    cam.data.lens = l; cam.data.keyframe_insert('lens', frame=f)
for o in (cam, tgt): set_interp(o, 'LINEAR')
set_interp(cam.data, 'LINEAR')

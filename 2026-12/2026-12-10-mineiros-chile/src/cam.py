# ------------------------------------------------------------ câmera
bpy.ops.object.camera_add(); cam = bpy.context.object; S.camera = cam
cam.data.sensor_fit = 'VERTICAL'; cam.data.clip_start = 0.1; cam.data.clip_end = 6000
bpy.ops.object.empty_add(); tgt = bpy.context.object
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
B = BITPOS
REF = Vector((RX, FY - 2.5, ZR + 1.6))
def capz(t):
    u = ease_io((t - CAPT0) / (CAPT1 - CAPT0)); return ZR + 0.2 + (-ZR + 0.5) * u
SEGS = [
    [(0.0, V3(B + Vector((1.2, -2.6, 2.0))), V3(B + Vector((0, 0, 1.2))), 50), (s2, V3(B + Vector((0.9, -2.0, 1.8))), V3(B + Vector((0, 0, 1.5))), 50)],
    [(s2, (0, -1080, -330), (0, FY, -370), 24), (s2 + 4.5, (0, -1040, -350), (0, FY, -380), 24), (s3, (RX, FY - 70, ZR + 8), V3(REF), 30)],
    [(s3, (TX0 + 0.6, -22, 2.0), (TX0, 20, 2.4), 24), (s4, (TX0 + 0.4, -16, 1.9), (TX0, 20, 2.2), 24)],
    [(s4, V3(REF + Vector((-1.5, -9.5, 1.4))), V3(REF + Vector((0.5, 2.0, -0.8))), 26), (s5, V3(REF + Vector((-1.0, -8.0, 1.2))), V3(REF + Vector((0.5, 2.0, -0.8))), 26)],
    [(s5, V3(REF + Vector((1.5, -6.0, 0.6))), V3(Vector((RX + 0.8, FY - 3.4, ZR + 0.6))), 32), (LA - 0.05, V3(REF + Vector((1.2, -5.0, 0.5))), V3(Vector((RX + 0.8, FY - 3.4, ZR + 0.6))), 32),
     (LA, (RX + 10, -470, -560), (RX + 10, FY, -560), 30), (s6, (RX + 10, -430, -590), (RX + 10, FY, -590), 30)],
    [(s6, (RX + 2, FY - 34, ZR + 18), (RX + 1, FY, ZR + 4), 28), (s7, (RX + 2, FY - 28, ZR + 14), (RX + 1, FY, ZR + 3), 28)],
    [(s7, V3(B + Vector((0.5, -2.6, 2.3))), V3(B + Vector((0, -0.2, 2.3))), 45), (S7B - 0.05, V3(B + Vector((0.35, -1.9, 2.4))), V3(B + Vector((0, -0.2, 2.4))), 45)],
    dense(S7B, s8, lambda t: Vector((RX + 3, FY - 26, capz(t) + 5)), lambda t: Vector((RX - 3, FY, capz(t) + 2)), 30),
    [(s8, (RX - 30, FY - 70, 30), (RX, FY + 40, 2), 28), (TOTAL + 0.5, (RX - 40, FY - 110, 55), (RX, FY + 60, 0), 28)],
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
        if b[0] - a[0] < 0.1: p, g, l = b[1], b[2], b[3]
        else:
            u = (t - a[0]) / (b[0] - a[0]) if len(ks) > 6 else ease_io((t - a[0]) / (b[0] - a[0]))
            p, g = lerp(a[1], b[1], u), lerp(a[2], b[2], u); l = a[3] + (b[3] - a[3]) * u
    cam.location = p; cam.keyframe_insert('location', frame=f)
    tgt.location = g; tgt.keyframe_insert('location', frame=f)
    cam.data.lens = l; cam.data.keyframe_insert('lens', frame=f)
for o in (cam, tgt): set_interp(o, 'LINEAR')
set_interp(cam.data, 'LINEAR')

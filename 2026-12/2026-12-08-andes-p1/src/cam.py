# ------------------------------------------------------------ câmera
bpy.ops.object.camera_add(); cam = bpy.context.object; S.camera = cam
cam.data.sensor_fit = 'VERTICAL'; cam.data.clip_start = 0.3; cam.data.clip_end = 4000
bpy.ops.object.empty_add(); tgt = bpy.context.object
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
OFF = Vector((-70, -95, -9))
def wpos(t): y = wreck_y(t); return Vector((0, y, gz(0, y) + 0.9))
SEGS = [
    [(0.0, V3(RA + Vector((1.5, -2.0, 0.35))), V3(RA), 40), (s2, V3(RA + Vector((0.9, -1.3, 0.25))), V3(RA), 40)],
    dense(s2, s3 + 4.4, lambda t: plane_pos(t) + OFF + Vector((0, 0, 2 * math.sin(t * 0.5))), lambda t: plane_pos(t) + Vector((4, 0, 6)), 32),
    dense(SLIDE0, s4, lambda t: Vector((-32, 18 + wreck_y(t) * 0.8, gz(-32, 18 + wreck_y(t) * 0.8) + 7)), lambda t: wpos(t) + Vector((0, -3, 0)), 26),
    [(s4, V3(Wl(0.25, 14.2, 1.5)), V3(Wl(0, -4, -0.3)), 24), (s5, V3(Wl(0.2, 12.6, 1.3)), V3(Wl(0, -4, -0.3)), 24)],
    [(s5, (42, -58, Z0 + 105), (0, 0, Z0), 40), (s6, (36, -50, Z0 + 95), (0, 0, Z0), 40)],
    [(s6, V3(RA + Vector((2.6, -3.6, 0.7))), V3(RA + Vector((0, 0.3, 0))), 36), (s7, V3(RA + Vector((1.7, -2.4, 0.45))), V3(RA + Vector((0, 0.3, 0))), 36)],
    [(s7, (-8, -72, gz(-8, -72) + 15), (0, 70, gz(0, 70) + 14), 26), (s8, (-7, -64, gz(-7, -64) + 13), (0, 50, gz(0, 50) + 8), 26)],
    [(s8, (7, -20, gz(7, -20) + 2.3), (-300, -40, Z0 + 95), 28), (s9, (5, -19.5, gz(5, -19.5) + 2.1), (-300, -40, Z0 + 100), 28)],
    [(s9, (5, -19.5, gz(5, -19.5) + 2.1), (-300, -40, Z0 + 100), 28), (TOTAL + 0.5, (40, -30, gz(40, -30) + 60), (-380, 0, Z0 + 190), 26)],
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

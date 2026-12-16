# ============================================================ ARA SAN JUAN · painéis mangá (stills)
import random, sys
random.seed(2017)
def sphere(loc, r, m, name='sph', sub=2):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=loc)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def cone(loc, r1, r2, depth, m, rot=(0, 0, 0), verts=24, name='cone'):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); return o
def person(loc, rotz, shirt, name='p', h=1.0):
    x, y, z = loc
    parts = [cyl((x, y, z + 0.45 * h), 0.14 * h, 0.9 * h, mat('pants', hexc('2a2a2e')), verts=12, name='legs'),
             cyl((x, y, z + 1.2 * h), 0.24 * h, 0.65 * h, shirt, verts=16, name='torso'),
             sphere((x, y, z + 1.68 * h), 0.15 * h, mat('hair', hexc('1d1d22')), 'head', 1)]
    o = join(parts, name); o.rotation_euler = (0, 0, rotz); return o
def submarine(x, y, z, hull, rot=0.0, name='sub'):
    p = [cyl((x, y, z), 3.4, 52, hull, rot=(0, math.pi / 2, 0), verts=40, name='hull')]
    b = sphere((x + 26, y, z), 3.4, hull, 'bow', 3); b.scale = (2.2, 1, 1); p.append(b)
    s = sphere((x - 26, y, z), 3.4, hull, 'stern', 3); s.scale = (3.0, 1, 1); p.append(s)
    p.append(box((x + 8, y, z + 5.2), (9, 2.2, 5.0), hull, 'sail'))
    p.append(box((x + 8, y, z + 6.0), (2.0, 7.5, 0.35), hull, 'fin'))
    p.append(box((x - 34, y, z), (3.5, 0.3, 9), hull, 'rud')); p.append(box((x - 34, y, z), (3.5, 9, 0.3), hull, 'rud2'))
    o = join(p, name); o.rotation_euler = (0, 0, rot); return o

S.render.resolution_x, S.render.resolution_y = 1536, 2720
S.render.dither_intensity = 0.0
S.display.render_aa = '8'
sh.light = 'FLAT'; sh.show_shadows = False; sh.show_cavity = True; sh.cavity_type = 'BOTH'

INK = mat('ink', hexc('101014')); HULL = mat('hullm', hexc('c9cdd2')); HULLD = mat('hulld', hexc('4a4f57'))
SEAF = mat('seaf', hexc('3a3f46')); ROCK = mat('rock', hexc('2a2d33')); SEA = mat('sea', hexc('5f7f9a'))
WHITE = mat('white', hexc('f2f2f2')); LAMP = mat('lamp', hexc('ffffff')); REDM = mat('redm', hexc('ff0000'))
ORANGE = mat('orange', hexc('e07a2a')); GREY = mat('grey', hexc('8a9099')); STEEL = mat('steel', hexc('a7adb5'))

# ---------- A) fundo do mar + desfiladeiro (x=0)
box((0, 0, -1), (400, 400, 2), SEAF, 'seabed')
for k in range(60):
    x, y = random.uniform(-150, 150), random.uniform(-150, 150)
    if abs(y) < 14 and abs(x) < 60: continue
    cone((x, y, 0), random.uniform(2, 7), 0.5, random.uniform(1, 5), ROCK, verts=6, name='rock')
for side in (-1, 1):
    wall = box((0, side * 95, 10), (400, 60, 80), ROCK, 'canyon'); wall.rotation_euler = (-side * 0.55, 0, 0)
SUBD = submarine(0, 0, 3.0, HULL, rot=0.08, name='subdeep')
SUBD.rotation_euler = (0.18, 0.05, 0.08)
ROV = join([box((22, -8, 16), (5, 3.5, 3), mat('rovy', hexc('e8d23a')), 'rovb'), box((22, -8, 18), (5.4, 3.9, 0.4), INK, 'rovt'),
            cyl((19.2, -8, 16), 0.9, 1.2, INK, rot=(0, math.pi / 2, 0), verts=16, name='thr1'), cyl((24.8, -8, 16), 0.9, 1.2, INK, rot=(0, math.pi / 2, 0), verts=16, name='thr2')], 'rov')
L1 = sphere((20.5, -9.9, 15.2), 0.55, LAMP, 'l1'); L2 = sphere((23.5, -9.9, 15.2), 0.55, LAMP, 'l2')
TETHER = tube([(22, -8, 18.2), (21, -7, 40), (18, -5, 90)], 0.12, INK, 'tether')

# ---------- B) superfície (x=600)
BX = 600.0
box((BX, 0, -0.5), (3000, 3000, 1), SEA, 'seab')
for k in range(140):
    x = BX + random.uniform(-200, 200); y = random.uniform(-60, 400)
    o = box((x, y, 0.05), (random.uniform(3, 9), 0.25, 0.12), WHITE, 'wave'); o.rotation_euler = (0, 0, random.uniform(-0.15, 0.15))
SUBS = submarine(BX, 0, -1.2, HULLD, rot=0.0, name='subsurf')

# ---------- C) bateria (x=1000)
CX = 1000.0
box((CX, 0, -0.1), (16, 8, 0.2), GREY, 'cfloor'); box((CX, 3.6, 2.5), (16, 0.3, 5), STEEL, 'cwall')
box((CX, 0, 5.0), (16, 8, 0.2), GREY, 'ceil')
for r in range(2):
    for k in range(10):
        box((CX - 6 + k * 1.3, 2.4 - r * 1.6, 0.6), (1.1, 1.2, 1.2), mat('cell', hexc('3c4048')), 'cell')
        cyl((CX - 6 + k * 1.3 - 0.25, 2.4 - r * 1.6, 1.3), 0.12, 0.25, STEEL, verts=10, name='term')
for k in range(4): tube([(CX - 7, 3.3, 3.8 - k * 0.25), (CX + 7, 3.3, 3.8 - k * 0.25)], 0.06, INK, 'cable')
SPARKS = []
for k in range(7):
    a = k * 2 * math.pi / 7
    s = cone((CX - 0.4 + 0.5 * math.cos(a), 0.8, 1.6 + 0.5 * math.sin(a)), 0.12, 0, 1.1, REDM, rot=(0, math.pi / 2 - a, 0), verts=4, name='spark')
for k in range(6): sphere((CX - 0.5 + random.uniform(-1, 1), 1.2, 2.4 + k * 0.35), 0.4 + k * 0.08, mat('smk', hexc('9aa0a8')), 'smoke')

# ---------- D) busca (x=1400): navios + avião
DX = 1400.0
box((DX, 0, -0.5), (3000, 3000, 1), SEA, 'sead')
for k in range(160):
    x = DX + random.uniform(-300, 300); y = random.uniform(-100, 600)
    o = box((x, y, 0.05), (random.uniform(3, 9), 0.25, 0.12), WHITE, 'wave'); o.rotation_euler = (0, 0, random.uniform(-0.15, 0.15))
def ship(x, y, rz, L=40, name='ship'):
    p = [box((x, y, 2), (L, L * 0.16, 4), HULLD, 'sh'), box((x - L * 0.1, y, 6), (L * 0.3, L * 0.13, 4), WHITE, 'ss'),
         cyl((x - L * 0.1, y, 10), 0.3, 6, INK, verts=8, name='mast')]
    o = join(p, name); o.rotation_euler = (0, 0, rz); return o
ship(DX - 40, 160, 0.3); ship(DX + 70, 260, -0.4, 55); ship(DX + 10, 420, 0.1, 35)
PLANE = join([cyl((DX, 60, 45), 1.3, 22, WHITE, rot=(0, math.pi / 2, 0), verts=16, name='fus'), box((DX + 1, 60, 45), (3, 26, 0.4), WHITE, 'wing'),
              box((DX - 10, 60, 47), (2, 0.3, 4), WHITE, 'tail'), box((DX - 10, 60, 45.5), (2, 8, 0.3), WHITE, 'tailw')]+
             [cyl((DX + 1.5, 60 + s, 44.5), 0.6, 2.5, INK, rot=(0, math.pi / 2, 0), verts=12, name='eng') for s in (-5, -9, 5, 9)], 'plane')
PLANE.rotation_euler = (0.08, 0, 0.6)

# ---------- E) cais com famílias (x=1800)
EX = 1800.0
box((EX, 0, -0.5), (3000, 3000, 1), SEA, 'seae')
box((EX, -6, 1.0), (40, 12, 0.5), mat('pier', hexc('8a7a66')), 'pier')
for k in range(-19, 20, 3):
    cyl((EX + k, 0.0, 2.0), 0.06, 1.6, INK, verts=8, name='post')
box((EX, 0.0, 2.6), (40, 0.08, 0.08), INK, 'rail')
FLAGB = mat('flagb', hexc('74acdf')); FLAGW = mat('flagw', hexc('ffffff'))
for k in range(-15, 16, 5):
    for j, m in enumerate((FLAGB, FLAGW, FLAGB)):
        box((EX + k + 0.5, 0.05, 2.45 - j * 0.22), (0.9, 0.03, 0.22), m, 'flag')
SHIRTS = [mat('s%d' % i, hexc(c)) for i, c in enumerate(('2e3440', '5a5f6a', '3f4b5a', '6a6a6a', '2a2a2a', '4a5560', '585058'))]
for k in range(9):
    person((EX - 9 + k * 2.2 + random.uniform(-0.3, 0.3), -1.0 - random.uniform(0, 1.2), 1.25), 0.0, SHIRTS[k % 7], 'fam%d' % k, h=random.uniform(0.85, 1.05))

# ---------- F) navio Ocean Infinity (x=2200)
FX = 2200.0
box((FX, 0, -0.5), (3000, 3000, 1), SEA, 'seaf2')
for k in range(120):
    x = FX + random.uniform(-200, 200); y = random.uniform(-100, 400)
    o = box((x, y, 0.05), (random.uniform(3, 9), 0.25, 0.12), WHITE, 'wave'); o.rotation_euler = (0, 0, random.uniform(-0.15, 0.15))
VESSEL = join([box((FX, 0, 3), (90, 18, 7), ORANGE, 'vh'), box((FX, 0, 6.8), (90, 18, 0.6), WHITE, 'deck'),
               box((FX + 28, 0, 13), (22, 16, 12), WHITE, 'vsup'), box((FX + 30, 0, 21), (14, 12, 4), WHITE, 'bridge'),
               box((FX - 35, -7, 14), (1.2, 1.2, 14), INK, 'af1'), box((FX - 35, 7, 14), (1.2, 1.2, 14), INK, 'af2'),
               box((FX - 35, 0, 21), (1.2, 15.2, 1.2), INK, 'af3'),
               box((FX - 38, 0, 15), (4.5, 3, 2.8), mat('rovy2', hexc('e8d23a')), 'rovhang')], 'vessel')

# ---------- G) mar aberto (sonar), x=2600
GX = 2600.0
box((GX, 0, -0.5), (3000, 3000, 1), SEA, 'seag')
for k in range(200):
    x = GX + random.uniform(-200, 200); y = random.uniform(-200, 200)
    o = box((x, y, 0.05), (random.uniform(3, 9), 0.25, 0.12), WHITE, 'wave'); o.rotation_euler = (0, 0, random.uniform(-0.15, 0.15))

# ---------- render dos painéis
cam_d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_d); bpy.context.collection.objects.link(cam); S.camera = cam
cam_d.sensor_fit = 'VERTICAL'; cam_d.clip_end = 6000
tgt = bpy.data.objects.new('tgt', None); bpy.context.collection.objects.link(tgt)
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
PANELS = {
    'hook':    ((62, -58, 30), (4, 0, 5), 30, hexc('050608')),
    'canyon':  ((70, -40, 75), (10, 0, 5), 26, hexc('050608')),
    'found':   ((40, -36, 14), (6, 0, 4), 30, hexc('050608')),
    'surface': ((BX + 40, -70, 12), (BX + 5, 0, 2), 30, hexc('d9cbb8')),
    'dive':    ((BX - 60, -120, 40), (BX, 0, 0), 26, hexc('8f8f96')),
    'battery': ((CX + 3.5, -3.6, 2.4), (CX - 0.5, 1.6, 1.4), 22, hexc('202227')),
    'search':  ((DX - 55, -5, 55), (DX, 60, 40), 30, hexc('c7ccd2')),
    'pier':    ((EX + 3, -19, 1.9), (EX, 4, 2.5), 34, hexc('cbb9a5')),
    'vessel':  ((FX - 120, -110, 40), (FX - 5, 0, 8), 26, hexc('d8dde3')),
    'sonar':   ((GX, -1, 380), (GX, 0, 0), 30, hexc('d8dde3')),
}
only = sys.argv[sys.argv.index('--') + 1].split(',') if '--' in sys.argv else list(PANELS)
for name in only:
    p, t, lens, col = PANELS[name]
    cam.location = p; tgt.location = t; cam_d.lens = lens; w.color = col
    S.render.filepath = '/home/claude/sj3d/raw/%s.png' % name
    bpy.ops.render.render(write_still=True)

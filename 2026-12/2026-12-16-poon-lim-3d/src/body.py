# ============================================================ POON LIM 1942-43
import random, bmesh
random.seed(133)
s1, s2, s3, s4, s5, s6, s7, s8 = SC
FOL = T['follow']
def ease_io(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def sphere(loc, r, m, name='sph', sub=2):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=loc)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def cone(loc, r1, r2, depth, m, rot=(0, 0, 0), verts=24, name='cone'):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); return o
def person(loc, rotz, shirt, name='p', sit=False):
    x, y, z = loc
    if sit:
        parts = [box((x, y + 0.25, z + 0.12), (0.34, 0.5, 0.22), mat('pantsb', hexc('7a6648')), 'legs'),
                 cyl((x, y, z + 0.55), 0.22, 0.65, shirt, verts=16, name='torso'),
                 sphere((x, y, z + 1.02), 0.15, mat('hair', hexc('1d1d22')), 'head', 1)]
    else:
        parts = [cyl((x, y, z + 0.45), 0.13, 0.9, mat('pants', hexc('3a3f4a')), verts=12, name='legs'),
                 cyl((x, y, z + 1.2), 0.22, 0.65, shirt, verts=16, name='torso'),
                 sphere((x, y, z + 1.68), 0.15, mat('hair', hexc('1d1d22')), 'head', 1)]
    o = join(parts, name); o.rotation_euler = (0, 0, rotz); return o

DAY = hexc('8fc3e8'); NIGHT = hexc('0c1830'); DUSK = hexc('f2b27a'); STORM = hexc('5d6f82'); MAPBG = hexc('0e2236')
SEA = mat('sea', hexc('1f6aa5')); WOOD = mat('wood', hexc('9a6a3a')); WOOD2 = mat('wood2', hexc('7a5230'))
TIN = mat('tin', hexc('b9c2cc')); CRATE = mat('crate', hexc('6d5a3a')); SHIRT = mat('shirt', hexc('e8e2d0'))
HULL = mat('hull', hexc('5d6673')); HULL2 = mat('hull2', hexc('8a2b25')); DECK = mat('deck', hexc('d9dde2'))
SUB = mat('sub', hexc('4c5560')); FIRE = mat('fire', hexc('ffb347')); WAKE = mat('wake', hexc('e8f4fb'))
BOATH = mat('boath', hexc('2e7d9a')); BOATT = mat('boatt', hexc('d9483b')); SAND = mat('sand', hexc('e2cf9a'))
PALMT = mat('palmt', hexc('7a5a3a')); PALML = mat('palml', hexc('2f7a3a')); BIRD = mat('bird', hexc('f2f2f2'))
LINE = mat('line', hexc('f4f4f4')); RAIN = mat('rain', hexc('cfe6f7'))

# ------------------------------------------------ oceano
box((2000, 0, -0.5), (20000, 20000, 1.0), SEA, 'sea')

# ------------------------------------------------ jangada (origem)
RAFT_PARTS = []
for k in range(6):
    RAFT_PARTS.append(box((0, -1.0 + k * 0.4, 0.12), (2.4, 0.34, 0.16), WOOD if k % 2 else WOOD2, 'plank'))
for x in (-1.0, 1.0):
    RAFT_PARTS.append(box((x, 0, 0.0), (0.3, 2.4, 0.18), WOOD2, 'beam'))
RAFT = join(RAFT_PARTS, 'raft')
SUPPLY = [box((-0.75, 0.75, 0.38), (0.55, 0.45, 0.35), CRATE, 'crate'),
          cyl((-0.25, 0.85, 0.34), 0.16, 0.3, TIN, verts=16, name='tin1'),
          cyl((0.05, 0.85, 0.34), 0.16, 0.3, TIN, verts=16, name='tin2')]
POON = person((0.35, -0.2, 0.2), 0.0, SHIRT, 'poon', sit=True)
ROD = tube([(0.5, 0.0, 0.85), (1.1, 1.2, 1.35), (1.7, 2.5, 1.1)], 0.025, mat('rod', hexc('3a2a1a')), 'rod')
LINEO = tube([(1.7, 2.5, 1.1), (1.8, 2.7, 0.0)], 0.01, LINE, 'fline')
BUCKET = cyl((0.85, 0.75, 0.33), 0.2, 0.3, TIN, verts=16, name='bucket')
BWATER = cyl((0.85, 0.75, 0.2), 0.18, 0.02, mat('bw', hexc('8fd0ff')), verts=16, name='bwater')
RAINS = [box((random.uniform(-4, 4), random.uniform(-4, 4), random.uniform(0.5, 6)), (0.02, 0.02, 0.6), RAIN, 'rain') for k in range(80)]
# gaivota
def gull(name):
    b = sphere((0, 0, 0), 0.12, BIRD, name + 'b', 1); b.scale = (1.0, 2.0, 0.8)
    wl = box((-0.35, 0, 0.02), (0.6, 0.18, 0.02), BIRD, name + 'wl'); wr = box((0.35, 0, 0.02), (0.6, 0.18, 0.02), BIRD, name + 'wr')
    return b, wl, wr
GULL = gull('gull')

# ------------------------------------------------ naufrágio (x = NX), noite
NX = 3000.0
SHIP = join([box((NX, 0, 1.5), (60, 9, 7), HULL, 'h'), box((NX, 0, -1.0), (60, 9.2, 2.2), HULL2, 'h2'),
             box((NX + 16, 0, 6.5), (12, 7, 5), DECK, 'bridge'), cyl((NX + 6, 0, 10), 1.6, 8, mat('funnel', hexc('1f1f24')), verts=16, name='fun'),
             box((NX - 14, 0, 6.0), (0.5, 0.5, 9), DECK, 'mast')], 'ship')
SHIP_WIN = [box((NX + 16, -3.6, 7.5 + 1.2 * (k // 5)), (1.0, 0.1, 0.5), FIRE, 'swin') for k in range(5)]
TORP = [box((NX - 10 + 14 * k, -200, 0.05), (0.8, 6, 0.04), WAKE, 'torp%d' % k) for k in range(2)]
BOOM = [sphere((NX - 10 + 14 * k, -4.7, 2), 1.0, FIRE, 'boom%d' % k) for k in range(2)]
HEADW = join([cyl((NX - 6, -40, 0.0), 0.3, 0.5, SHIRT, verts=12, name='sh'), sphere((NX - 6, -40, 0.42), 0.15, mat('hair', hexc('1d1d22')), 'hd', 1)], 'swimmer')
RAFT2 = join([box((NX - 3, -42, 0.12), (2.4, 2.4, 0.2), WOOD, 'r2')], 'raft2')
SUBO = join([box((NX - 40, -70, 0.4), (40, 4, 3), SUB, 'subh'), box((NX - 44, -70, 2.8), (6, 2.6, 3.0), SUB, 'tower'),
             cone((NX - 20, -70, 0.4), 2.0, 0.2, 4, SUB, rot=(0, math.pi / 2, 0), verts=16, name='bow')], 'sub')

# ------------------------------------------------ mapa (x = MX, z = MZ)
MX, MZ = -3000.0, 800.0
def ll(lon, lat): return (MX + (lon + 43.0) * 10, lat * 10, MZ)
box((MX, 0, MZ - 0.5), (900, 900, 1.0), mat('mapsea', hexc('1d4f80')), 'mapsea')
COAST = [(-56, 5), (-51.5, 4.2), (-50.2, 1.8), (-49.6, 0.3), (-48.6, -0.6), (-47.3, -0.6), (-46.0, -1.0), (-44.3, -2.5),
         (-41.6, -2.9), (-38.5, -3.7), (-36.5, -5.0), (-35.2, -5.5), (-34.8, -7.5), (-35.3, -9.4), (-37.0, -11.0), (-38.5, -13.0),
         (-39.0, -16.0), (-56, -16.0)]
me = bpy.data.meshes.new('land'); LAND = bpy.data.objects.new('land', me); bpy.context.collection.objects.link(LAND)
bm = bmesh.new(); vs = [bm.verts.new((ll(a, b)[0], ll(a, b)[1], MZ + 0.8)) for a, b in COAST]
f_ = bm.faces.new(vs); bmesh.ops.triangulate(bm, faces=[f_]); bm.to_mesh(me); bm.free()
me.materials.append(mat('land', hexc('3f7a4a')))
TXTM = mat('maptxt', hexc('ffffff'))
text('BRASIL', (ll(-44.5, -8.8)[0], ll(-44.5, -8.8)[1], MZ + 1.2), 13, TXTM, rot=(0, 0, 0), name='lb')
text('PARÁ', (ll(-46.8, -3.6)[0], ll(-46.8, -3.6)[1], MZ + 1.2), 8, mat('maptxt2', hexc('ffd23f')), rot=(0, 0, 0), name='lp')
text('OCEANO ATLÂNTICO', (ll(-42.5, 4.9)[0], ll(-42.5, 4.9)[1], MZ + 1.2), 6.5, mat('maptxt3', hexc('9fc6e8')), rot=(0, 0, 0), name='lo')
WRECK = ll(-38.75, 0.5); SALI = ll(-47.3, -0.62)
WMARK = cone((WRECK[0], WRECK[1], MZ + 1.1), 3.0, 3.0, 0.3, mat('wm', hexc('e24c3a')), verts=24, name='wm')
SMARK = cone((SALI[0], SALI[1], MZ + 1.1), 3.0, 3.0, 0.3, mat('sm', hexc('ffd23f')), verts=24, name='sm')
DASH = []
for k in range(26):
    u = k / 25
    x = WRECK[0] + (SALI[0] - WRECK[0]) * u; y = WRECK[1] + (SALI[1] - WRECK[1]) * u + 18 * math.sin(math.pi * u)
    DASH.append(box((x, y, MZ + 1.0), (2.0, 2.0, 0.2), mat('dash', hexc('ffffff')), 'dash'))
text('~1.200 km', (ll(-43.0, 3.2)[0], ll(-43.0, 3.2)[1], MZ + 1.2), 7, TXTM, rot=(0, 0, 0), name='lk')

# ------------------------------------------------ resgate: barco de pesca + praia (x = BX)
BX = 6000.0
BOAT = join([box((BX, 0, 0.5), (2.6, 7.5, 1.3), BOATH, 'bh'), box((BX, 0, -0.1), (2.7, 7.6, 0.4), BOATT, 'bk'),
             box((BX, 1.6, 1.8), (1.8, 2.2, 1.4), mat('cab', hexc('f2efe6')), 'cab'),
             cyl((BX, -1.5, 3.0), 0.07, 4.5, WOOD2, verts=8, name='mastb')], 'boat')
FISHERS = [person((BX + dx, dy, 1.15), math.pi, mat('f%d' % i, hexc(c)), 'fisher%d' % i)
           for i, (dx, dy, c) in enumerate(((-0.6, -2.0, 'd9483b'), (0.6, -2.6, 'ffd23f'), (0.0, -0.6, '3a6fb0')))]
RAFT3 = join([box((BX + 3.5, -9, 0.12), (2.4, 2.4, 0.2), WOOD, 'r3')], 'raft3')
POON3 = person((BX + 3.6, -9.2, 0.22), 0.4, SHIRT, 'poon3', sit=True)
box((BX, 80, 0.15), (400, 60, 0.6), SAND, 'beach')
box((BX, 160, 2.0), (400, 100, 4.0), mat('veg', hexc('2f6a35')), 'veg')
for k in range(28):
    x = BX + random.uniform(-150, 150); y = random.uniform(95, 112)
    h = random.uniform(7, 11); lean = random.uniform(-0.15, 0.15)
    cyl((x, y, h / 2), 0.25, h, PALMT, verts=8, name='trunk').rotation_euler = (lean, 0, 0)
    for j in range(6):
        a = j * math.pi / 3
        lf = box((x + 1.4 * math.cos(a), y + 1.4 * math.sin(a), h - 0.2), (3.0, 0.7, 0.08), PALML, 'leaf')
        lf.rotation_euler = (0, -0.35, a)
WALKER = person((BX + 4, 52, 0.45), math.pi / 2, SHIRT, 'walker')

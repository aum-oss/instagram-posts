
# ============================================================ SUBMARINO KURSK · 2000
import random, bmesh
random.seed(118)
s1, s2, s3, s4, s5, s6, s7, s8, s9, s10 = SC
def ease_io(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
DEEP = hexc('0b1e26'); GREY = hexc('8c98a2'); INDOOR = hexc('15181c'); BLACKW = hexc('05070a')
SEA = mat('sea', hexc('39505e')); SEABED = mat('seabed', hexc('3e4a44')); ROCKM = mat('rockm', hexc('2f3530'))
HULL = mat('hull', hexc('2b2e33')); HULL2 = mat('hull2', hexc('3a3e44')); RUSTM = mat('rustm', hexc('5a3a2a')); FLASH = mat('flash', hexc('ffb040')); FLASH2 = mat('flash2', hexc('fff0c0'))
SMOKE = mat('smoke', hexc('4a4a4a')); BUBBLE = mat('bubble', hexc('9fc7d6')); WHITEM = mat('whitem', hexc('f2f0ea')); RED = mat('red', hexc('c8323a'))
PIPE = mat('pipe', hexc('5a5f66')); WALLI = mat('walli', hexc('3d444c')); LAMPY = mat('lampy', hexc('ffe08a')); WATERI = mat('wateri', hexc('2f6d86'))
SKIN = mat('skin', hexc('c49a7a')); HAIR = mat('hair', hexc('2a1e16')); SHOE = mat('shoe', hexc('1b1b1b')); PANTS = mat('pants', hexc('23272e'))
COATS = [mat('ct%d' % i, hexc(c)) for i, c in enumerate(['2a3340', '31394a', '263040'])]
MINI = mat('mini', hexc('e0a030')); SHIP1 = mat('ship1', hexc('e8e8e4')); SHIP2 = mat('ship2', hexc('d1562c')); SHIP3 = mat('ship3', hexc('5a6470'))
DIVER = mat('diver', hexc('1d1f22')); DIVERY = mat('divery', hexc('f0c020')); PAPER = mat('paper', hexc('ece6d2')); INK = mat('ink', hexc('2a3550')); WOOD = mat('wood', hexc('5a4030'))
BEAM = mat('beam', hexc('fff4c0'))
def cone(loc, r1, r2, depth, m, rot=(0, 0, 0), verts=32, name='cone'):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); return o
def sphere(loc, r, m, name='sph', sub=3):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=loc)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def hull_mesh(L, W, H, m, name):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0)); o = bpy.context.object; o.name = name
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if abs(e.verts[0].co.x - e.verts[1].co.x) > 0.5], cuts=3)
    for v in bm.verts:
        x, y, z = v.co.x * L, v.co.y * W, v.co.z * H
        u = v.co.x + 0.5
        if u > 0.6: y *= max(0.08, 1 - ((u - 0.6) / 0.4) ** 1.6)
        if z < 0: y *= 0.6
        v.co = (x, y, z)
    bm.to_mesh(o.data); bm.free(); o.data.materials.append(m); return o
def man(loc, name, s=1.0, coat=None, pants=PANTS, hair=HAIR, sit=False, arms_up=False):
    """figura humanoide sem rosto; origem nos pés (ou no assento)."""
    P = []; cm = coat or random.choice(COATS); lift = -0.42 if sit else 0.0
    P.append(cyl((0, 0, 1.0 * s + lift), 0.25 * s, 0.74 * s, cm, name='torso', bevel=0.05 * s))
    P.append(cyl((0, 0, 1.38 * s + lift), 0.09 * s, 0.1 * s, SKIN, name='neck'))
    P.append(sphere((0, 0, 1.55 * s + lift), 0.18 * s, SKIN, 'head', 3))
    hh = sphere((0, 0.02 * s, 1.6 * s + lift), 0.185 * s, hair, 'hair', 3); hh.scale = (1, 1, 0.75); P.append(hh)
    for sx in (-1, 1):
        if arms_up: a = cyl((sx * 0.34 * s, 0, 1.4 * s + lift), 0.07 * s, 0.6 * s, cm, rot=(0, sx * 2.6, 0), name='arm')
        else: a = cyl((sx * 0.31 * s, -0.04 * s, 0.98 * s + lift), 0.07 * s, 0.62 * s, cm, rot=(0.2, sx * 0.18, 0), name='arm')
        P.append(a)
        if sit:
            P.append(cyl((sx * 0.12 * s, -0.25 * s, 0.22 * s), 0.1 * s, 0.5 * s, pants, rot=(math.pi / 2, 0, 0), name='thigh'))
            P.append(cyl((sx * 0.12 * s, -0.5 * s, 0.0), 0.09 * s, 0.4 * s, pants, name='shin'))
        else:
            P.append(cyl((sx * 0.12 * s, 0, 0.34 * s), 0.095 * s, 0.62 * s, pants, name='leg'))
            P.append(box((sx * 0.12 * s, -0.05 * s, 0.04 * s), (0.14 * s, 0.26 * s, 0.08 * s), SHOE, 'shoe'))
    o = join(P, name)
    cx, cy, cz = o.location
    mnz = 0.0 if sit else min(v.co.z for v in o.data.vertices) + cz
    for v in o.data.vertices: v.co.x += cx; v.co.y += cy; v.co.z += cz - mnz
    o.location = loc; return o



def submarine(name, s=1.0):
    L, R = 30 * s, 2.0 * s
    P = [cyl((0, 0, 0), R, L, HULL, rot=(math.pi / 2, 0, 0), verts=40, name='h')]
    n = sphere((0, L / 2, 0), R, HULL, 'bow', 3); n.scale = (1, 1.6, 1); P.append(n)
    t = cone((0, -L / 2 - 2.6 * s, 0), R, 0.3 * s, 5.2 * s, HULL, rot=(-math.pi / 2, 0, 0), verts=40, name='stern'); P.append(t)
    P.append(box((0, 4 * s, R + 1.6 * s), (1.6 * s, 6.5 * s, 3.2 * s), HULL2, 'sail'))
    for sx in (-1, 1):
        P.append(box((sx * 2.4 * s, 4 * s, R + 2.2 * s), (3.4 * s, 1.4 * s, 0.2 * s), HULL2, 'sailplane'))
        P.append(box((sx * 3.0 * s, -L / 2 - 1.8 * s, 0), (3.2 * s, 1.6 * s, 0.25 * s), HULL2, 'hplane'))
    P.append(box((0, -L / 2 - 1.8 * s, 0), (0.25 * s, 1.6 * s, 5.2 * s), HULL2, 'rudder'))
    P.append(cyl((0, -L / 2 - 5.3 * s, 0), 0.9 * s, 0.4 * s, RUSTM, rot=(math.pi / 2, 0, 0), name='prop'))
    P.append(cyl((0, -9 * s, R + 0.05), 0.55 * s, 0.25 * s, HULL2, name='hatchring'))
    o = join(P, name); c0 = o.location.copy()
    for v in o.data.vertices: v.co += c0
    o.location = (0, 0, 0); return o
def ship(name, m1, m2, L=24):
    P = [hull_mesh(L, 5, 4, m1, 'sh'), box((-L * 0.15, 0, 3.2), (L * 0.3, 4, 3.6), m2, 'ss'), box((-L * 0.15, 0, 5.4), (L * 0.2, 3, 1.2), m1, 'ss2'),
         cyl((-L * 0.25, 0, 7.5), 0.15, 4, m1, name='mast')]
    o = join(P, name); c0 = o.location.copy()
    for v in o.data.vertices: v.co += c0
    o.location = (0, 0, 0); return o

# ------------------------------------------------ U: fundo do mar (origem)
box((0, 0, -0.1), (300, 300, 0.2), SEABED, 'seabed')
for k in range(60):
    r_ = sphere((random.uniform(-60, 60), random.uniform(-60, 60), 0), random.uniform(0.4, 2.0), ROCKM, 'rock', 1); r_.scale = (1.3, 1, 0.4)
subU = submarine('subU')
hatch = cyl((0, 0, 0), 0.5, 0.18, HULL2, name='hatch'); hatch.parent = subU; hatch.location = (0, -9, 2.18)
mini = join([cyl((0, 0, 0), 1.0, 6, MINI, rot=(math.pi / 2, 0, 0), name='mb'), sphere((0, 3, 0), 1.0, MINI, 'mn', 2), sphere((0, -3, 0), 1.0, MINI, 'mt', 2),
             cyl((0, 0, -1.1), 0.6, 0.4, MINI, name='skirt'), box((0, -3.6, 0), (0.15, 1.2, 1.6), MINI, 'mfin')], 'mini')
divers = [join([cyl((0, 0, 0.9), 0.28, 1.0, DIVER, name='dt'), sphere((0, 0, 1.6), 0.26, DIVERY, 'dh', 2), box((0, 0.3, 1.0), (0.4, 0.25, 0.7), DIVERY, 'tank'),
                cyl((0.12, 0, 0.2), 0.1, 0.7, DIVER, name='dl'), cyl((-0.12, 0, 0.2), 0.1, 0.7, DIVER, name='dl2')], 'diver%d' % k) for k in range(2)]
bubbles = [sphere((0, 0, 0), random.uniform(0.08, 0.2), BUBBLE, 'bub', 1) for k in range(30)]
flashes = [sphere((0, 0, 0), 1.0, FLASH, 'flash', 3) for k in range(2)]
# ------------------------------------------------ S: superfície (x = SX)
SX = 600.0
box((SX, 0, -0.3), (600, 600, 0.2), SEA, 'seasurf')
subS = submarine('subS')
escort = [ship('esc%d' % k, SHIP3, SHIP3, 30) for k in range(3)]
sflash = [sphere((0, 0, 0), 1.0, FLASH, 'sflash', 3) for k in range(2)]
splume = [sphere((0, 0, 0), 1.0, SMOKE, 'plume', 2) for k in range(8)]
# ------------------------------------------------ C: o nono compartimento (x = CX)
CX = 1200.0
box((CX, 0, -0.1), (10, 14, 0.2), PIPE, 'cfloor'); box((CX, 0, 3.6), (10, 14, 0.2), WALLI, 'cceil')
box((CX - 3.2, 0, 1.8), (0.2, 14, 3.6), WALLI, 'cwall'); box((CX, 5, 1.8), (10, 0.2, 3.6), WALLI, 'cwall2')
for k in range(6): tube([(CX - 3.0, -6 + k * 0.2, 0.4 + k * 0.5), (CX - 3.0, 5, 0.4 + k * 0.5)], 0.08, PIPE, 'cpipe')
for k in range(4): tube([(CX - 3, 4.7, 3.2 - k * 0.3), (CX + 4, 4.7, 3.2 - k * 0.3)], 0.07, PIPE, 'cpipe2')
sailors = []
for k in range(10):
    x, y = CX - 2 + (k % 5) * 0.9 + random.uniform(-0.2, 0.2), 2.6 - (k // 5) * 1.3 + random.uniform(-0.2, 0.2)
    sm = man((x, y, 0), 'sail%d' % k, 0.95, coat=random.choice(COATS), sit=(k % 3 == 0)); sm.rotation_euler = (0, 0, math.pi + random.uniform(-0.6, 0.6)); sailors.append(sm)
torches = []
for k in (1, 4, 7):
    sm = sailors[k]; tr = cone((sm.location.x + 0.2, sm.location.y - 0.9, 1.15), 0.02, 0.18, 0.8, BEAM, rot=(math.pi / 2 + 0.35, 0, 0), verts=20, name='torch'); torches.append(tr)
drips = [sphere((CX + random.uniform(-2.5, 3.5), random.uniform(-4, 4), 3.4), 0.05, WATERI, 'drip', 1) for k in range(20)]
puddle = box((CX + 1, -1, 0.0), (8, 9, 0.04), WATERI, 'puddle')
# ------------------------------------------------ F: navios estrangeiros (x = FX)
FX = 1800.0
box((FX, 0, -0.3), (600, 600, 0.2), SEA, 'seaF')
nor = ship('norship', SHIP1, SHIP2, 40); uk = ship('ukship', SHIP1, SHIP3, 32)
# ------------------------------------------------ P: o bilhete (x = PX)
PX = 2400.0
box((PX, 0, -0.5), (20, 20, 1.0), PIPE, 'pfloor')
note = box((PX, 0, 0.02), (1.6, 2.2, 0.01), PAPER, 'note')
for k in range(8):
    ln = box((PX + random.uniform(-0.1, 0.1), 0.8 - k * 0.22, 0.03), (random.uniform(0.9, 1.3), 0.03, 0.01), INK, 'nline')
pool = cyl((PX - 0.2, 0.1, 0.03), 1.4, 0.01, BEAM, verts=48, name='pool'); pool.scale = (1, 1.3, 1)
wet = box((PX + 0.5, -0.6, 0.025), (0.7, 0.6, 0.01), mat('wet', hexc('c9c2a8')), 'wet')

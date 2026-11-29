
# ============================================================ ALCATRAZ · A FUGA DE 1962
import random, bmesh
random.seed(62)
s1, s2, s3, s4, s5, s6, s7, s8, s9, s10 = SC
def ease_io(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
SKYDAY = hexc('a9bccb'); FOG = hexc('8c9aa6'); NIGHT = hexc('0b1220'); INDOOR = hexc('2a2622'); DUSKC = hexc('d9a27a'); WARM = hexc('e6d3b0')
SEA = mat('sea', hexc('3d6076')); ROCK = mat('rock', hexc('6a5f55')); ROCK2 = mat('rock2', hexc('857766'))
CONC = mat('conc', hexc('d8d0c0')); CONC2 = mat('conc2', hexc('b9ae9c')); ROOF = mat('roof', hexc('8f8678')); WIN = mat('win', hexc('2b2f36'))
WHITEM = mat('whitem', hexc('f2f0ea')); LAMP = mat('lamp', hexc('ffd65a')); RUST = mat('rust', hexc('c0432b')); STEEL = mat('steel', hexc('8a9098'))
CITY = [mat('city%d' % i, hexc(c)) for i, c in enumerate(['8796a8', '9fa9b6', '7b8796', 'b3b9c2'])]
GREEN = mat('green', hexc('4e7a3a')); TREE = mat('tree', hexc('3a5e2c'))
FLOOR = mat('floor', hexc('8b847a')); CELLW = mat('cellw', hexc('cfc6b4')); BARS = mat('bars', hexc('3b3e44'))
BED = mat('bed', hexc('5d6a52')); SHEET = mat('sheet', hexc('ece6d8')); HOLE = mat('hole', hexc('0d0d0f')); GRILL = mat('grill', hexc('6c7078'))
CARD = mat('card', hexc('c9bfab')); PIPE = mat('pipe', hexc('7a6a58')); COAT = mat('coat', hexc('5e6b3a')); COAT2 = mat('coat2', hexc('4f5c30'))
UNI = mat('uni', hexc('7d97b5')); UNI2 = mat('uni2', hexc('6f88a6')); PANTS = mat('pants', hexc('3e4c62')); SKIN = mat('skin', hexc('c49a7a'))
HAIR = mat('hair', hexc('3a2a1e')); SHOE = mat('shoe', hexc('1b1b1b')); GUARD = mat('guard', hexc('4a6288')); NOTE = mat('note', hexc('ffd34d'))
ACC = mat('acc', hexc('b0302a')); WOOD = mat('wood', hexc('8a6440')); PAPER = mat('paper', hexc('f4efe2')); INK = mat('ink', hexc('2a3550'))
BOATM = mat('boatm', hexc('e8e4dc')); DIRT = mat('dirt', hexc('a8794a')); FARM = mat('farm', hexc('6f9a3c')); PALM = mat('palm', hexc('2f6b2a'))
HAT = mat('hat', hexc('d9c08a')); FRAME = mat('frame', hexc('f7f4ec')); SHIRT = [mat('sh%d' % i, hexc(c)) for i, c in enumerate(['e8e2d2', 'b9c7d6'])]
BEAM = mat('beam', hexc('fff1b0'))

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
def cone(loc, r1, r2, depth, m, rot=(0, 0, 0), verts=48, name='cone'):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); return o
def sphere(loc, r, m, name='sph', sub=3):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=loc)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def place(o, loc):
    """move um objeto juntado (origem no centro) para que a base fique em loc."""
    bpy.context.view_layer.update(); o.location = loc; return o

def man(loc, name, s=1.0, shirt=UNI, pants=PANTS, cap=None, kneel=False, arms_fwd=False):
    """figura humanoide sem rosto: cabeça lisa, cabelo, tronco, braços, pernas."""
    x, y, z = 0, 0, 0; P = []
    hz = 0.55 if kneel else 0.0
    P.append(cyl((x, y, z + 1.0 * s - hz), 0.24 * s, 0.72 * s, shirt, name='torso', bevel=0.04 * s))
    P.append(cyl((x, y, z + 1.38 * s - hz), 0.09 * s, 0.1 * s, SKIN, name='neck'))
    P.append(sphere((x, y, z + 1.55 * s - hz), 0.18 * s, SKIN, 'head', 3))
    if cap: c_ = cyl((x, y, z + 1.68 * s - hz), 0.2 * s, 0.12 * s, cap, name='cap'); P.append(c_); P.append(box((x, y - 0.17 * s, z + 1.63 * s - hz), (0.3 * s, 0.14 * s, 0.03 * s), cap, 'visor'))
    else:
        hh = sphere((x, y + 0.02 * s, z + 1.6 * s - hz), 0.185 * s, HAIR, 'hair', 3); hh.scale = (1, 1, 0.75); P.append(hh)
    for sx in (-1, 1):
        if arms_fwd:
            a = cyl((x + sx * 0.2 * s, y - 0.28 * s, z + 1.1 * s - hz), 0.065 * s, 0.6 * s, shirt, rot=(math.radians(80), 0, 0), name='arm')
        else:
            a = cyl((x + sx * 0.31 * s, y, z + 0.98 * s - hz), 0.065 * s, 0.62 * s, shirt, rot=(0, sx * 0.18, 0), name='arm')
        P.append(a)
        if kneel:
            P.append(cyl((x + sx * 0.12 * s, y + 0.25 * s, z + 0.12 * s), 0.09 * s, 0.55 * s, pants, rot=(math.pi / 2, 0, 0), name='shin'))
            P.append(cyl((x + sx * 0.12 * s, y, z + 0.32 * s), 0.1 * s, 0.4 * s, pants, name='thigh'))
        else:
            P.append(cyl((x + sx * 0.12 * s, y, z + 0.34 * s), 0.095 * s, 0.62 * s, pants, name='leg'))
            P.append(box((x + sx * 0.12 * s, y - 0.05 * s, z + 0.04 * s), (0.14 * s, 0.26 * s, 0.08 * s), SHOE, 'shoe'))
    o = join(P, name)
    mnz = min(v.co.z for v in o.data.vertices)
    cx = o.location.x; cy = o.location.y
    for v in o.data.vertices: v.co.z -= mnz; v.co.x += cx; v.co.y += cy
    o.location = loc; return o

# ------------------------------------------------ A: a ilha (origem)
sea = box((0, 60, -0.4), (900, 900, 0.2), SEA, 'sea')
isl = cone((0, 0, -0.6), 30, 20, 6, ROCK, verts=11, name='island'); isl.scale = (1.55, 0.72, 1)
isl2 = cone((-6, 2, 2.3), 22, 15, 3.2, ROCK2, verts=9, name='island2'); isl2.scale = (1.6, 0.7, 1)
for k in range(26):
    a = random.uniform(0, 6.28)
    r_ = sphere((math.cos(a) * 44 + random.uniform(-3, 3), math.sin(a) * 20 + random.uniform(-2, 2), 0.2), random.uniform(1.2, 3.2), ROCK, 'shore', 1); r_.scale = (1.3, 1, 0.5)
for k in range(10):
    t_ = sphere((random.uniform(-30, 28), random.uniform(5, 12), 4.4), random.uniform(1.2, 2.4), TREE, 'bush', 1); t_.scale = (1.2, 1, 0.7)
ch = box((2, 0, 7.6), (30, 10, 6.4), CONC, 'cellhouse', bevel=0.05)
box((2, 0, 11.0), (30.4, 10.4, 0.5), ROOF, 'chroof')
box((-15, 0, 6.6), (5, 8, 4.4), CONC2, 'chwing')
for k in range(13):
    box((-9.6 + k * 1.95, -5.06, 7.9), (0.9, 0.1, 3.6), WIN, 'win')
for k in range(4):
    box((-16.8 + k * 1.2, -4.06, 6.8), (0.6, 0.1, 1.8), WIN, 'win2')
roofvent = cyl((6, 1.5, 11.6), 0.6, 0.8, STEEL, name='roofvent')
lh = cyl((-20, 2, 9.5), 0.9, 10, WHITEM, name='lighthouse')
cyl((-20, 2, 15.0), 0.75, 1.2, LAMP, name='lamp'); cone((-20, 2, 16.1), 1.0, 0.1, 1.0, BARS, name='lhcap', verts=16)
WT = []
for sx in (-1, 1):
    for sy in (-1, 1):
        WT.append(cyl((22 + sx * 1.4, 4 + sy * 1.4, 7.5), 0.12, 7, STEEL, name='wtleg'))
WT.append(cyl((22, 4, 12.2), 2.0, 2.8, STEEL, name='wttank')); WT.append(cone((22, 4, 14.1), 2.1, 0.2, 1.0, STEEL, verts=24, name='wtcap'))
dock = box((30, -14, 0.0), (12, 5, 0.6), CONC2, 'dock')
# trilha da fuga: telhado -> parede -> praia
PATH = [(6, 1.5, 11.6), (10, -3, 11.3), (14.5, -5.2, 11.3), (15, -5.4, 4.6), (17, -9, 3.2), (21, -13, 1.6), (24, -17, 0.4)]
# Golden Gate e a cidade ao fundo
GGX, GGY = -230.0, 330.0
for tx in (-60, 60):
    for sy in (-2.5, 2.5):
        box((GGX + tx, GGY + sy, 34), (3, 1.6, 70), RUST, 'ggleg')
    for hz in (24, 46, 66):
        box((GGX + tx, GGY, hz), (3, 6.6, 2.2), RUST, 'ggbeam')
box((GGX, GGY, 20), (260, 7, 1.6), RUST, 'ggdeck')
for sy in (-2.5, 2.5):
    pts = [(GGX - 130, GGY + sy, 20)] + [(GGX + x, GGY + sy, 20 + 46 * (x / 60) ** 2 if abs(x) <= 60 else 68 - (abs(x) - 60) * 0.65) for x in range(-60, 61, 6)] + [(GGX + 130, GGY + sy, 20)]
    pts = [(GGX - 130, GGY + sy, 21)] + [(GGX + x, GGY + sy, 21 + 47 * (x / 60) ** 2) for x in range(-60, 61, 6)] + [(GGX + 130, GGY + sy, 21)]
    tube(pts, 0.5, RUST, 'ggcable')
cone((GGX - 170, GGY + 20, 0), 60, 10, 40, GREEN, verts=12, name='hill').scale = (1, 0.6, 1)
cone((GGX + 160, GGY + 40, 0), 50, 8, 30, GREEN, verts=12, name='hill').scale = (1, 0.6, 1)
for k in range(46):
    x = random.uniform(120, 330); y = random.uniform(220, 300); h = random.uniform(6, 48) * (1.6 if 200 < x < 250 else 1)
    box((x, y, h / 2), (random.uniform(5, 10), random.uniform(5, 10), h), random.choice(CITY), 'bld')
cone((228, 262, 48), 5, 0.1, 50, CITY[3], verts=4, name='pyramid')
# lanchas de busca (cena 8)
def launch(name):
    P = [hull_mesh(6, 2, 1.2, BOATM, 'lh'), box((-0.6, 0, 1.0), (2.2, 1.6, 1.0), BOATM, 'lcab'), box((-0.6, 0, 1.55), (2.3, 1.7, 0.12), RUST, 'lroof')]
    return join(P, name)

# ------------------------------------------------ B: as celas (x = CX)
CX = 2000.0
box((CX, 0, -0.1), (40, 30, 0.2), FLOOR, 'cfloor')
box((CX, 1.9, 1.8), (24, 0.6, 3.8), CELLW, 'backwall')
box((CX, 5.2, -0.05), (24, 6, 0.1), FLOOR, 'corrfloor')
for k in range(5):
    box((CX - 4.5 + k * 3.0, 0.05, 1.5), (0.18, 3.1, 3.0), CELLW, 'sidewall')
box((CX + 1.5, 0.05, 3.05), (12.2, 3.1, 0.12), CELLW, 'cellceil')
box((CX, 4.6, 4.2), (24, 6, 0.3), CONC2, 'upperfloor')
CELLS = [CX - 3.0, CX, CX + 3.0]
vents, holes, cards, dheads, blankets = [], [], [], [], []
for i, x in enumerate(CELLS):
    box((x - 0.75, 0.15, 0.32), (0.85, 2.1, 0.45), BED, 'bed')
    bl = box((x - 0.75, -0.05, 0.62), (0.88, 1.7, 0.16), SHEET, 'blanket', bevel=0.05); blankets.append(bl)
    box((x - 0.75, 0.95, 0.62), (0.7, 0.35, 0.14), WHITEM, 'pillow', bevel=0.04)
    box((x + 0.85, 1.35, 0.85), (0.55, 0.4, 0.22), WHITEM, 'sink', bevel=0.03)
    holes.append(box((x + 0.85, 1.6, 0.38), (0.46, 0.05, 0.4), HOLE, 'hole'))
    g = box((x + 0.85, 1.58, 0.38), (0.4, 0.04, 0.3), GRILL, 'grill')
    for b in range(5):
        box((x + 0.69 + b * 0.08, 1.555, 0.38), (0.02, 0.02, 0.28), BARS, 'gbar').parent = g
    vents.append(g)
    cd = box((x + 0.85, 1.56, 0.38), (0.5, 0.03, 0.44), CARD, 'card'); cards.append(cd)
    dh = sphere((x - 0.75, 0.9, 0.84), 0.16, SKIN, 'dummyhead', 3); dh.scale = (1, 1, 0.85)
    hr = sphere((x - 0.75, 0.95, 0.89), 0.165, HAIR, 'dummyhair', 3); hr.scale = (1, 0.9, 0.6); hr.parent = dh; hr.matrix_parent_inverse = dh.matrix_world.inverted()
    dheads.append(dh)
    for b in range(9):
        cyl((x - 1.3 + b * 0.33, -1.5, 1.5), 0.03, 3.0, BARS, name='bar', verts=8)
    box((x, -1.5, 2.95), (2.9, 0.08, 0.1), BARS, 'barrail'); box((x, -1.5, 1.6), (2.9, 0.06, 0.08), BARS, 'barrail')
for k in range(4):
    tube([(CX - 11, 2.6 + k * 0.6, 0.6 + k * 0.7), (CX + 11, 2.6 + k * 0.6, 0.6 + k * 0.7)], 0.12, PIPE, 'cpipe')
WEST_X = CX + 6.0
box((WEST_X - 0.75, 0.15, 0.32), (0.85, 2.1, 0.45), BED, 'bed'); box((WEST_X + 0.85, 1.35, 0.85), (0.55, 0.4, 0.22), WHITEM, 'sink')
box((WEST_X + 0.85, 1.58, 0.38), (0.4, 0.04, 0.3), GRILL, 'grill')
for b in range(9):
    cyl((WEST_X - 1.3 + b * 0.33, -1.5, 1.5), 0.03, 3.0, BARS, name='bar', verts=8)
digger = man((CELLS[1] + 0.8, 0.95, 0), 'digger', 0.9, kneel=True, arms_fwd=True); digger.rotation_euler = (0, 0, math.pi)
spoon = box((CELLS[1] + 0.85, 1.45, 0.45), (0.05, 0.3, 0.03), STEEL, 'spoon')
drill = join([cyl((0, 0, 0), 0.09, 0.28, RUST, rot=(math.pi / 2, 0, 0)), cyl((0, 0.22, 0), 0.015, 0.2, STEEL, rot=(math.pi / 2, 0, 0)), box((0, -0.05, -0.12), (0.06, 0.08, 0.2), BARS)], 'drill')
drill.location = (CELLS[1] + 0.85, 1.25, 0.42)
muser = man((CELLS[2] - 0.1, -0.4, 0), 'morris', 0.9, arms_fwd=True)
accd = join([box((0, 0, 0), (0.3, 0.22, 0.32), ACC), box((0.24, 0, 0), (0.18, 0.2, 0.3), WHITEM), box((-0.24, 0, 0), (0.18, 0.2, 0.3), WHITEM)], 'accordion')
accd.location = (CELLS[2] - 0.1, -0.75, 1.05)
player2 = man((CELLS[0] + 0.2, -0.5, 0), 'player2', 0.9, shirt=UNI2)
notes = []
for k in range(12):
    nh = sphere((0, 0, 0), 0.09, NOTE, 'nhead', 2); nh.scale = (1.3, 0.6, 1)
    st = cyl((0.1, 0, 0.18), 0.015, 0.36, NOTE, name='nstem')
    n = join([nh, st], 'note'); n.location = (CX - 4 + random.uniform(0, 8), -1.2 + random.uniform(-0.3, 0.3), 1.0); notes.append(n)
guard = man((CX - 12, -2.6, 0), 'guard', 0.95, shirt=GUARD, pants=GUARD, cap=GUARD); guard.rotation_euler = (0, 0, math.pi / 2)
beam = cyl((CX - 12, -0.6, 0.03), 0.75, 0.02, BEAM, verts=32, name='beam'); beam.scale = (1, 0.7, 1)
flash = cyl((0, 0, 0), 0.05, 0.25, BARS, rot=(math.pi / 2, 0, 0), name='flash')

# ------------------------------------------------ C: em cima do bloco (x = UX)
UX = 2200.0
box((UX, 0, -0.1), (30, 24, 0.2), CONC2, 'tfloor')
for k in range(5):
    tube([(UX - 14, -6 + k * 3, 0.3), (UX + 14, -6 + k * 3, 0.3)], 0.14, PIPE, 'tpipe')
for k in range(4):
    cyl((UX - 9 + k * 6, 8, 3), 0.25, 6, PIPE, name='riser')
shaft = cyl((UX + 7, 4, 3.5), 0.9, 7, STEEL, name='shaft')
coats = []
for k in range(14):
    c_ = box((UX - 7 + random.uniform(-3, 9), -4 + random.uniform(-3, 7), 0.04), (random.uniform(1.0, 1.4), random.uniform(1.4, 1.8), 0.04), random.choice([COAT, COAT2]), 'raincoat')
    c_.rotation_euler = (0, 0, random.uniform(0, 3.1)); coats.append(c_)
bpy.ops.mesh.primitive_torus_add(major_radius=1.5, minor_radius=0.42, location=(UX, 0, 0.42), major_segments=40, minor_segments=14)
raft = bpy.context.object; raft.name = 'raft'; raft.scale = (1.0, 2.0, 1.0); raft.data.materials.append(COAT); bpy.ops.object.shade_smooth()
rbot = cyl((UX, 0, 0.12), 1.5, 0.08, COAT2, name='raftbot'); rbot.scale = (1, 2, 1); rbot.parent = raft; rbot.matrix_parent_inverse = raft.matrix_world.inverted()
vests = []
for k in range(3):
    v = box((UX + 3.2, -1.6 + k * 1.4, 0.12), (0.7, 0.9, 0.22), COAT, 'vest', bevel=0.08); vests.append(v)
workers = [man((UX - 2.2, -1.5, 0), 'w0', 1.0, arms_fwd=True), man((UX + 2.1, 1.8, 0), 'w1', 1.0, shirt=UNI2, arms_fwd=True), man((UX - 1.2, 3.6, 0), 'w2', 1.0, arms_fwd=True)]
workers[0].rotation_euler = (0, 0, math.radians(-60)); workers[1].rotation_euler = (0, 0, math.radians(130)); workers[2].rotation_euler = (0, 0, math.radians(200))

# ------------------------------------------------ A noturna: os 3 e o bote na praia
esc = [man(PATH[0], 'esc%d' % k, 0.9) for k in range(3)]
raftA = None
bpy.ops.mesh.primitive_torus_add(major_radius=1.5, minor_radius=0.42, location=(0, 0, 0), major_segments=40, minor_segments=14)
raftA = bpy.context.object; raftA.name = 'raftA'; raftA.scale = (0.9, 1.8, 0.9); raftA.data.materials.append(COAT); bpy.ops.object.shade_smooth()
raftA.location = (24, -18, 0.1)
boats = [launch('launch%d' % k) for k in range(3)]

# ------------------------------------------------ D: a carta (x = LX)
LX = 2400.0
box((LX, 0, -0.5), (30, 20, 1.0), WOOD, 'desk')
letter = box((0, 0, 0), (2.6, 3.6, 0.02), PAPER, 'letter')
lines = []
random.seed(13)
for k in range(9):
    ln = box((random.uniform(-0.15, 0.1), 1.25 - k * 0.32, 0.02), (random.uniform(1.4, 2.1), 0.045, 0.01), INK, 'ln'); ln.parent = letter; lines.append(ln)
lt = text('My name is John Anglin.', (0, 1.25, 0.03), 0.2, INK, name='lt'); lt.parent = letter
lt2 = text('Yes we all made it that night, but barely!', (0, 0.9, 0.03), 0.13, INK, name='lt2'); lt2.parent = letter
for ln in lines[:2]: ln.scale = (0, 0, 0)
letter.location = (LX, 0, 6.0); letter.rotation_euler = (0.4, 0.2, 0.8)
env = box((LX + 2.6, 1.2, 0.03), (2.4, 1.5, 0.04), mat('env', hexc('e2d3b0')), 'envelope'); env.rotation_euler = (0, 0, 0.25)
stamp = box((LX + 3.4, 1.5, 0.06), (0.35, 0.42, 0.02), RUST, 'stamp'); stamp.rotation_euler = (0, 0, 0.25)
lamp_d = cyl((LX - 6, 4, 1.5), 0.08, 3, BARS, name='dlamp'); cone((LX - 6, 3.4, 3.0), 0.2, 0.7, 0.8, BARS, rot=(0.6, 0, 0), name='dshade')
# ------------------------------------------------ E: a foto no Brasil (x = BX)
BX = 2600.0
box((BX, 0, -0.1), (60, 60, 0.2), FARM, 'farmfield')
box((BX + 2, -2, 0.0), (3.5, 40, 0.06), DIRT, 'road').rotation_euler = (0, 0, 0.35)
for k in range(9):
    px, py = BX + random.choice([-1, 1]) * random.uniform(4, 13), random.uniform(-6, 14)
    tube([(px, py, 0), (px + 0.4, py, 2.5), (px + 0.9, py + 0.2, 5.0)], 0.18, WOOD, 'trunk')
    for a in range(6):
        lf = box((px + 0.9, py + 0.2, 5.0), (3.2, 0.5, 0.06), PALM, 'leaf'); lf.rotation_euler = (math.radians(random.uniform(-10, 10)), math.radians(22), a * math.pi / 3)
house = box((BX - 6, 10, 1.4), (6, 4, 2.8), WHITEM, 'farmhouse'); cone((BX - 6, 10, 3.5), 4.4, 0.2, 1.6, RUST, verts=4, name='farmroof', rot=(0, 0, math.pi / 4)).scale = (1.3, 0.9, 1)
for k in range(6):
    tt = sphere((BX + random.uniform(-14, 14), random.uniform(10, 18), 1.2), random.uniform(1.2, 2.0), TREE, 'bushb', 1)
bros = [man((BX - 0.45, -3, 0), 'bro0', 1.0, shirt=SHIRT[0], cap=HAT), man((BX + 0.45, -3, 0), 'bro1', 1.0, shirt=SHIRT[1], cap=HAT)]
# moldura de foto (vertical, entre a câmera e a cena)
FY = -10.5; IX, IZ0, IZ1 = 1.25, 0.55, 4.25
for (cx_, cz, sx, sz) in ((0, IZ1 + 2.5, 10, 5.0), (0, IZ0 - 2.5, 10, 5.0), (-IX - 2.5, 2.4, 5.0, 12), (IX + 2.5, 2.4, 5.0, 12)):
    box((BX + cx_, FY, cz), (sx, 0.06, sz), FRAME, 'pframe')
ptxt = text('BRASIL, 1975?', (BX, FY - 0.05, IZ0 - 0.45), 0.3, INK, rot=(math.pi / 2, 0, 0), name='ptxt')
west = man((WEST_X + 0.8, 0.95, 0), 'west', 0.9, kneel=True, arms_fwd=True); west.rotation_euler = (0, 0, math.pi)

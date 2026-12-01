
# ============================================================ CÉSIO-137 · GOIÂNIA 1987
import random, bmesh
random.seed(137)
s1, s2, s3, s4, s5, s6, s7, s8, s9, s10 = SC
def ease_io(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
DAY = hexc('c7d3dc'); NIGHT = hexc('0a0f1c'); INDOOR = hexc('2a2622'); DUSK = hexc('d8b590')
GROUND = mat('ground', hexc('9a8a70')); ASPH = mat('asph', hexc('54565a')); WALLW = mat('wallw', hexc('d9cfbd')); RUBBLE = mat('rubble', hexc('8f877b'))
LEAD = mat('lead', hexc('6d6f73')); RUST = mat('rust', hexc('8a4a2a')); STEEL = mat('steel', hexc('9aa0a8')); DARKM = mat('darkm', hexc('1c1c20'))
GLOW = mat('glow', hexc('6ff0ff')); GLOW2 = mat('glow2', hexc('e8ffff')); TIRE = mat('tire', hexc('202022')); SCRAP = [mat('scr%d' % i, hexc(c)) for i, c in enumerate(['7a5a40', '5d6670', '8b7d5a', '6e4b3a'])]
HOUSEC = [mat('hc%d' % i, hexc(c)) for i, c in enumerate(['e8c37a', '9cc7b5', 'e39a7d', 'c9d6e8', 'f0e2b6', 'b5a1d0'])]
ROOFT = mat('rooft', hexc('a4553a')); WOOD = mat('wood', hexc('8a6440')); TREE = mat('tree', hexc('4f7a3a')); TRUNK = mat('trunk', hexc('6b4a2e'))
SKIN = mat('skin', hexc('b88a68')); HAIR = mat('hair', hexc('2a1e16')); SHOE = mat('shoe', hexc('1b1b1b')); PANTS = mat('pants', hexc('3a4256'))
COATS = [mat('ct%d' % i, hexc(c)) for i, c in enumerate(['d35d4a', '4f7fb0', 'e0b84a', '6aa36b', 'f2efe6', '8a5ea8', 'c27a3a'])]
WHITEM = mat('whitem', hexc('f2f0ea')); BUSY = mat('busy', hexc('e8b02a')); BUSW = mat('busw', hexc('2a2f38')); RED = mat('red', hexc('e2453c'))
TABLE = mat('table', hexc('9a6b45')); PLATE = mat('plate', hexc('f4f4f0')); YELM = mat('yelm', hexc('ffd23f')); CONT = mat('cont', hexc('e8c22a')); TREF = mat('tref', hexc('1a1a1a'))
GAUGE = mat('gauge', hexc('f2efe6')); BAG = mat('bag', hexc('d8d4c8')); PIT = mat('pit', hexc('6b5a44'))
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


def cbox(loc, size, m, name='box'):
    return box(loc, size, m, name)
def house(x, y, w, d, h, m, rot=0.0, name='house'):
    P = [box((0, 0, h / 2), (w, d, h), m, 'hwall'), box((0, -d / 2 - 0.02, h * 0.38), (w * 0.18, 0.05, h * 0.7), WOOD, 'door'),
         box((w * 0.28, -d / 2 - 0.02, h * 0.55), (w * 0.2, 0.05, h * 0.3), DARKM, 'window')]
    r = bpy.ops.mesh.primitive_cone_add(radius1=max(w, d) * 0.75, radius2=0.05, depth=h * 0.45, location=(0, 0, h + h * 0.22), vertices=4)
    ro = bpy.context.object; ro.rotation_euler = (0, 0, math.pi / 4); ro.scale = (w / max(w, d), d / max(w, d), 1); ro.data.materials.append(ROOFT); P.append(ro)
    o = join(P, name); c0 = o.location.copy()
    for v in o.data.vertices: v.co += c0
    o.location = (x, y, 0); o.rotation_euler = (0, 0, rot); return o
def tree(x, y, s=1.0):
    cyl((x, y, 1.2 * s), 0.18 * s, 2.4 * s, TRUNK, name='trunk')
    for k in range(3): sphere((x + random.uniform(-0.6, 0.6) * s, y + random.uniform(-0.6, 0.6) * s, 2.8 * s + k * 0.4 * s), random.uniform(1.0, 1.5) * s, TREE, 'leaf', 2)
def machine(name):
    """cabeça de teleterapia de chumbo, sem o braço."""
    P = [cyl((0, 0, 0), 0.9, 1.1, LEAD, rot=(math.pi / 2, 0, 0), name='head', bevel=0.08), cyl((0, -0.62, 0), 0.5, 0.25, DARKM, rot=(math.pi / 2, 0, 0), name='port'),
         box((0, 0.7, 0), (1.3, 0.5, 1.3), RUST, 'back'), cyl((0, 0.98, 0), 0.25, 0.3, RUST, rot=(math.pi / 2, 0, 0), name='bolt')]
    o = join(P, name); c0 = o.location.copy()
    for v in o.data.vertices: v.co += c0
    o.location = (0, 0, 0); return o

# ------------------------------------------------ A: clínica abandonada (origem)
box((0, 0, -0.1), (80, 80, 0.2), GROUND, 'groundA')
for (x, y, w, d, h) in ((-6, 4, 0.4, 10, 3.2), (4, 4, 0.4, 7, 2.2), (-1, 9, 10, 0.4, 3.4), (-3.5, -1, 5, 0.4, 1.4)):
    box((x, y, h / 2), (w, d, h), WALLW, 'ruinwall')
for k in range(60):
    r_ = box((random.uniform(-8, 8), random.uniform(-4, 10), 0.1), (random.uniform(0.3, 1.2), random.uniform(0.3, 1.0), random.uniform(0.2, 0.6)), RUBBLE, 'rubble'); r_.rotation_euler = (random.uniform(0, 0.5), random.uniform(0, 0.5), random.uniform(0, 3))
cyl((0, 4, 1.2), 0.25, 2.4, RUST, name='stand'); box((0, 4, 0.15), (1.6, 1.6, 0.3), RUST, 'standbase')
headA = machine('headA'); headA.location = (0, 3.6, 2.6)
for k in range(5): tree(random.uniform(-25, 25), random.uniform(14, 30), random.uniform(1.0, 1.6))
for k in range(8): house(-30 + k * 8, 34, 6, 5, 3, HOUSEC[k % 6], name='bgA')

# ------------------------------------------------ B: rua do bairro (x = BX)
BX = 300.0
box((BX, 0, -0.1), (200, 200, 0.2), GROUND, 'groundB'); box((BX, 0, -0.02), (200, 7, 0.06), ASPH, 'street')
HOUSES = []
for k in range(10):
    for side in (-1, 1):
        hs = house(BX - 45 + k * 10, side * 8.5, 7, 5.5, 3.2, HOUSEC[(k * 2 + (side > 0)) % 6], rot=0 if side < 0 else math.pi, name='hB'); HOUSES.append(hs)
for k in range(6): tree(BX - 40 + k * 16, 14, 1.3); tree(BX - 32 + k * 16, -14, 1.2)
alerts = []
for hs in HOUSES[6:16]:
    a_ = join([cone((0, 0, 0), 1.5, 1.5, 0.2, RED, verts=3, rot=(math.pi / 2, -math.pi / 2, 0), name='atri'), box((0, -0.2, 0.15), (0.22, 0.1, 0.7), WHITEM, 'abar'), box((0, -0.2, -0.45), (0.22, 0.1, 0.2), WHITEM, 'adot')], 'alert')
    a_.location = (hs.location.x, hs.location.y, 5.4); alerts.append(a_)
barrow = join([box((0, 0, 0.6), (0.9, 1.3, 0.35), STEEL, 'tray'), cyl((0, 0.75, 0.3), 0.3, 0.12, TIRE, rot=(0, math.pi / 2, 0), name='wheel'),
               cyl((0.35, -0.9, 0.7), 0.04, 1.2, WOOD, rot=(math.pi / 2 - 0.3, 0, 0), name='h1'), cyl((-0.35, -0.9, 0.7), 0.04, 1.2, WOOD, rot=(math.pi / 2 - 0.3, 0, 0), name='h2')], 'barrow')
headB = machine('headB'); headB.scale = (0.45, 0.45, 0.45)
bus = join([box((0, 0, 1.6), (2.5, 10, 2.6), BUSY, 'busbody'), box((0, 0, 2.2), (2.55, 9.2, 0.8), BUSW, 'buswin'), box((0, 5.02, 2.0), (2.2, 0.05, 1.2), BUSW, 'buswind'),
            cyl((1.15, 3.2, 0.5), 0.5, 0.3, TIRE, rot=(0, math.pi / 2, 0), name='bw'), cyl((-1.15, 3.2, 0.5), 0.5, 0.3, TIRE, rot=(0, math.pi / 2, 0), name='bw'),
            cyl((1.15, -3.2, 0.5), 0.5, 0.3, TIRE, rot=(0, math.pi / 2, 0), name='bw'), cyl((-1.15, -3.2, 0.5), 0.5, 0.3, TIRE, rot=(0, math.pi / 2, 0), name='bw')], 'bus')
cat1 = man((0, 0, 0), 'cat1', 1.0, coat=COATS[1]); cat2 = man((0, 0, 0), 'cat2', 1.0, coat=COATS[6])
# ------------------------------------------------ C: ferro-velho à noite (x = CX)
CX = 600.0
box((CX, 0, -0.1), (120, 120, 0.2), GROUND, 'groundC')
for k in range(40):
    x, y = CX + random.uniform(-14, 14), random.uniform(4, 16)
    if random.random() < 0.4:
        bpy.ops.mesh.primitive_torus_add(major_radius=0.5, minor_radius=0.2, location=(x, y, 0.2)); t_ = bpy.context.object; t_.data.materials.append(TIRE)
    else:
        b_ = box((x, y, 0.4), (random.uniform(0.6, 2.2), random.uniform(0.6, 1.8), random.uniform(0.4, 1.6)), random.choice(SCRAP), 'scrap'); b_.rotation_euler = (0, random.uniform(-0.3, 0.3), random.uniform(0, 3))
box((CX, 18, 1.2), (40, 0.3, 2.4), WALLW, 'yardwall'); box((CX, 0, 0.45), (2.4, 1.2, 0.9), WOOD, 'bench')
headC = machine('headC'); headC.scale = (0.45, 0.45, 0.45); headC.location = (CX - 0.7, 0.1, 1.3)
capsule = cyl((CX + 0.4, -0.1, 0.98), 0.1, 0.16, STEEL, name='capsule')
glow = sphere((CX + 0.4, -0.1, 1.08), 0.09, GLOW2, 'glowcore', 3)
halo = sphere((CX + 0.4, -0.1, 1.08), 0.2, GLOW, 'halo', 3)
devair = man((CX + 0.3, 1.0, 0), 'devair', 1.0, coat=COATS[4]); devair.rotation_euler = (0, 0, math.pi)
neighbors = [man((CX - 3 + k * 1.2, -3.5 - (k % 2) * 0.8, 0), 'nb%d' % k, random.uniform(0.85, 1.0)) for k in range(6)]
bits = [sphere((CX + 0.4, -0.1, 1.08), 0.05, GLOW2, 'bit', 2) for k in range(6)]
for k in range(10): house(CX - 40 + k * 9, 30, 6, 5, 3, HOUSEC[k % 6], name='bgC')
# ------------------------------------------------ D: cozinha (x = DX)
DX = 900.0
box((DX, 0, -0.1), (12, 12, 0.2), WOOD, 'kfloor'); box((DX, 3, 1.5), (8, 0.2, 3), HOUSEC[0], 'kwall'); box((DX - 4, 0, 1.5), (0.2, 6, 3), HOUSEC[0], 'kwall2')
box((DX + 1.5, 2.6, 1.4), (1.0, 0.1, 0.8), DARKM, 'kwin')
box((DX, 0, 0.75), (1.8, 1.0, 0.08), TABLE, 'table')
for sx in (-0.8, 0.8):
    for sy in (-0.4, 0.4): cyl((DX + sx, sy, 0.37), 0.04, 0.74, TABLE, name='tleg')
plate = cyl((DX + 0.1, -0.15, 0.81), 0.22, 0.03, PLATE, name='plate')
for k in range(8): sphere((DX + 0.1 + random.uniform(-0.1, 0.1), -0.15 + random.uniform(-0.1, 0.1), 0.84), 0.035, mat('food', hexc('7a4a2a')), 'food', 1)
leide = man((DX + 0.1, -0.85, 0.42), 'leide', 0.62, coat=mat('dress', hexc('e88aa8')), hair=HAIR, sit=True); leide.rotation_euler = (0, 0, math.pi)
box((DX + 0.1, -0.85, 0.2), (0.45, 0.45, 0.4), WOOD, 'stool')
kbits = [sphere((DX + 0.1 + random.uniform(-0.25, 0.25), -0.25 + random.uniform(-0.25, 0.1), 0.82), 0.03, GLOW2, 'kbit', 2) for k in range(14)]
khalo = sphere((DX + 0.1, -0.3, 0.84), 0.2, GLOW, 'khalo', 3); khalo.scale = (1, 1, 0.3)
# ------------------------------------------------ E: vigilância sanitária (x = EX)
EX = 1200.0
box((EX, 0, -0.1), (100, 100, 0.2), GROUND, 'groundE'); box((EX, 0, -0.02), (100, 6, 0.06), ASPH, 'streetE')
vs = join([box((0, 0, 3), (16, 9, 6), WHITEM, 'vsb'), box((0, -4.52, 1.2), (2.2, 0.05, 2.4), DARKM, 'vsdoor')] + [box((-6 + k * 3, -4.52, 4.2), (1.6, 0.05, 1.2), DARKM, 'vsw') for k in range(5)], 'vsbuild')
c0 = vs.location.copy()
for v in vs.data.vertices: v.co += c0
vs.location = (EX, 14, 0)
vstxt = text('VIGILÂNCIA SANITÁRIA', (EX, 9.45, 6.6), 0.75, RED, rot=(math.pi / 2, 0, 0), name='vstxt')
gab = man((0, 0, 0), 'gabriela', 0.95, coat=COATS[0])
bagm = box((0, 0, 0), (0.35, 0.25, 0.4), BAG, 'bag'); bagglow = sphere((0, 0, 0), 0.12, GLOW, 'bagglow', 2)
phys = man((EX - 18, 2, 0), 'phys', 1.0, coat=WHITEM)
meter = join([box((0, 0, 0), (0.5, 0.3, 0.3), YELM, 'mbody'), cyl((0, -0.35, -0.05), 0.07, 0.4, TREF, rot=(math.pi / 2, 0, 0), name='probe')], 'meter')
gface = cyl((EX - 2, -12, 3.0), 2.2, 0.15, GAUGE, rot=(math.pi / 2, 0, 0), verts=64, name='gface')
for k in range(9):
    a = math.pi - k * math.pi / 8; c_ = RED if k >= 6 else TREF
    tk = box((EX - 2 + 1.8 * math.cos(a), -12.1, 3.0 + 1.8 * math.sin(a)), (0.08, 0.05, 0.35), c_, 'tick'); tk.rotation_euler = (0, -(a - math.pi / 2), 0)
needle = box((0, 0, 0.8), (0.07, 0.05, 1.6), RED, 'needle')
needle_piv = bpy.data.objects.new('npiv', None); S.collection.objects.link(needle_piv); needle_piv.location = (EX - 2, -12.12, 3.0); needle.parent = needle_piv
# ------------------------------------------------ F: o depósito (x = FX)
FX = 1500.0
box((FX, 0, -0.1), (120, 120, 0.2), GROUND, 'groundF')
box((FX, 8, 0.02), (26, 14, 0.1), PIT, 'pitfloor')
for (x, y, w, d) in ((FX, 1, 26, 0.3), (FX, 15, 26, 0.3), (FX - 13, 8, 0.3, 14), (FX + 13, 8, 0.3, 14)): box((x, y, 0.85), (w, d, 1.7), PIT, 'pitwall')
conts = []
for k in range(12):
    c_ = join([box((0, 0, 0.55), (1.2, 1.2, 1.1), CONT, 'cb'), cyl((0, -0.61, 0.6), 0.3, 0.02, TREF, rot=(math.pi / 2, 0, 0), name='tref')], 'cont%d' % k)
    conts.append(c_)
for k in range(8): house(FX - 30 + k * 8, 30, 6, 5, 3, HOUSEC[k % 6], name='bgF')

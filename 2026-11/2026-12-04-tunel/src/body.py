
# ============================================================ TÚNEL DO BANCO CENTRAL · FORTALEZA 2005
import random, bmesh
random.seed(2005)
s1, s2, s3, s4, s5, s6, s7, s8 = SC
def ease_io(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
DAY = hexc('c9dbe6'); NIGHT = hexc('0c1222'); DUSK = hexc('e0a77a'); INDOOR = hexc('1e2126')
GROUND = mat('ground', hexc('b8a98a')); ASPH = mat('asph', hexc('55575b')); DIRT = mat('dirt', hexc('8a5a34')); DIRT2 = mat('dirt2', hexc('6e4426'))
TUN = mat('tun', hexc('2a1a10')); WOODM = mat('woodm', hexc('b08050')); BULB = mat('bulb', hexc('ffe08a')); CONCR = mat('concr', hexc('a7a39b'))
WALLW = mat('wallw', hexc('ece6d8')); WHITEM = mat('whitem', hexc('f2f0ea')); DARKM = mat('darkm', hexc('1c1c20')); GREENM = mat('greenm', hexc('3f8a3a'))
STEEL = mat('steel', hexc('8f969e')); STEEL2 = mat('steel2', hexc('5f666e')); NOTE = mat('note', hexc('c9874a')); NOTE2 = mat('note2', hexc('a96a34'))
TUB = mat('tub', hexc('3a6ea8')); TRUCK = mat('truck', hexc('e9e6df')); TIRE = mat('tire', hexc('202022')); SACK = mat('sack', hexc('d8c8a0'))
HOUSEC = [mat('hc%d' % i, hexc(c)) for i, c in enumerate(['e8c37a', '9cc7b5', 'e39a7d', 'c9d6e8', 'f0e2b6', 'b5a1d0'])]
ROOFT = mat('rooft', hexc('a4553a')); WOOD = mat('wood', hexc('8a6440')); TREE = mat('tree', hexc('4f7a3a')); TRUNK = mat('trunk', hexc('6b4a2e'))
SKIN = mat('skin', hexc('b88a68')); HAIR = mat('hair', hexc('2a1e16')); SHOE = mat('shoe', hexc('1b1b1b')); PANTS = mat('pants', hexc('3a4256'))
COATS = [mat('ct%d' % i, hexc(c)) for i, c in enumerate(['d35d4a', '4f7fb0', 'e0b84a', '6aa36b', 'f2efe6', '8a5ea8'])]
RED = mat('red', hexc('e2453c')); YELM = mat('yelm', hexc('ffd23f')); BLUEB = mat('blueb', hexc('2c4f86'))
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

def palm(x, y, s=1.0):
    tube([(x, y, 0), (x + 0.3 * s, y, 3 * s), (x + 0.8 * s, y, 6 * s)], 0.18 * s, TRUNK, 'ptrunk')
    for a in range(7):
        lf = box((x + 0.8 * s, y, 6 * s), (2.6 * s, 0.45 * s, 0.06 * s), TREE, 'pleaf'); lf.rotation_euler = (0, math.radians(25), a * math.tau / 7)

# ------------------------------------------------ A: rua em corte (origem). Frente do corte em y = 0.
HX, BKX, DEPTH = -22.0, 30.0, -5.0
box((5, 20, -0.15), (160, 40, 0.3), GROUND, 'groundA')
box((5, 6, 0.02), (160, 7, 0.06), ASPH, 'street')
dirtblk = box((5, 10, -7.5), (160, 20, 15), DIRT, 'dirtblock')
for k in range(30):
    box((random.uniform(-70, 80), -0.02, random.uniform(-14, -0.5)), (random.uniform(1, 4), 0.02, random.uniform(0.2, 0.6)), DIRT2, 'stratum')
shaft = box((HX, -0.04, (DEPTH - 0.6) / 2), (1.4, 0.04, -DEPTH + 0.6), TUN, 'shaft')
tunnel = box((HX, -0.05, DEPTH), (1.0, 0.05, 1.3), TUN, 'tunnel')   # cresce em x
props = []
for k in range(24):
    x = HX + 2 + k * 2.2
    props.append(box((x, -0.07, DEPTH), (0.12, 0.03, 1.3), WOODM, 'prop'))
bulbs = [sphere((HX + 3 + k * 6.6, -0.08, DEPTH + 0.5), 0.12, BULB, 'bulb', 2) for k in range(8)]
vaultA = box((BKX + 4, -0.03, DEPTH - 0.3), (12, 0.03, 3.4), CONCR, 'vaultA')
slab = box((BKX + 4, -0.06, DEPTH + 1.55), (12, 0.04, 0.35), DARKM, 'slab')
# casa da "grama sintética" e o banco
ghouse = house(HX, 12, 9, 7, 3.6, HOUSEC[1], rot=math.pi, name='ghouse')
sign = box((HX, 8.2, 4.6), (7.2, 0.15, 1.3), GREENM, 'sign')
signtxt = text('GRAMA SINTÉTICA', (HX, 8.1, 4.6), 0.75, WHITEM, rot=(math.pi / 2, 0, 0), name='signtxt')
for k in range(6):
    hb = house(-60 + k * 10 if k < 3 else 0 + (k - 3) * 9 - 6, 13, 7, 6, 3.2, HOUSEC[(k + 2) % 6], rot=math.pi, name='hA')
bank = join([box((0, 0, 7), (24, 14, 14), WALLW, 'bk'), box((0, -7.02, 2), (4, 0.05, 4), DARKM, 'bkdoor')] + [box((-9 + c * 3, -7.02, 5 + r * 3.5), (1.8, 0.05, 2.2), BLUEB, 'bkw') for c in range(7) for r in range(3)], 'bank')
c0 = bank.location.copy()
for v in bank.data.vertices: v.co += c0
bank.location = (BKX + 4, 17, 0)
banktxt = text('BANCO CENTRAL', (BKX + 4, 9.9, 13.2), 1.4, BLUEB, rot=(math.pi / 2, 0, 0), name='banktxt')
for k in range(5): palm(-50 + k * 24 + (12 if k == 1 else 0), 4.2, random.uniform(0.9, 1.2))
truck = join([box((0, 0, 1.0), (2.2, 5, 1.2), TRUCK, 'tb'), box((0, 1.0, 2.0), (2.1, 2.2, 1.0), TRUCK, 'tc'), box((0, 2.1, 2.0), (1.9, 0.05, 0.7), DARKM, 'tw'),
              cyl((1.1, 1.6, 0.45), 0.45, 0.3, TIRE, rot=(0, math.pi / 2, 0), name='w'), cyl((-1.1, 1.6, 0.45), 0.45, 0.3, TIRE, rot=(0, math.pi / 2, 0), name='w'),
              cyl((1.1, -1.6, 0.45), 0.45, 0.3, TIRE, rot=(0, math.pi / 2, 0), name='w'), cyl((-1.1, -1.6, 0.45), 0.45, 0.3, TIRE, rot=(0, math.pi / 2, 0), name='w'),
              box((0, -1.0, 1.75), (2.0, 2.6, 0.4), GREENM, 'turf')], 'truck')
c0 = truck.location.copy()
for v in truck.data.vertices: v.co += c0
truck.location = (HX - 9, 6.5, 0); truck.rotation_euler = (0, 0, math.pi / 2)
sacks = [box((HX + 5 + (k % 3) * 0.9, 7.6 - (k // 3) * 0.7, 0.3 + 0.0), (0.8, 0.55, 0.5), SACK, 'sack', bevel=0.12) for k in range(9)]
diggers = [man((HX + 2, -0.6, DEPTH - 0.65), 'dig%d' % k, 0.75, coat=COATS[k % 6]) for k in range(3)]
tubs = [join([cyl((0, 0, 0.2), 0.45, 0.4, TUB, name='tb'), cyl((0, 0, 0.45), 0.42, 0.1, NOTE, name='tn')], 'tub%d' % k) for k in range(10)]
# ------------------------------------------------ V: a caixa-forte (x = VX)
VX = 400.0
box((VX, 0, -0.1), (14, 14, 0.2), CONCR, 'vfloor')
box((VX, 6, 2.5), (14, 0.3, 5), STEEL2, 'vwall'); box((VX - 7, 0, 2.5), (0.3, 14, 5), STEEL2, 'vwall2'); box((VX + 7, 0, 2.5), (0.3, 14, 5), STEEL2, 'vwall3')
door = cyl((VX + 6.85, -2, 2.2), 1.9, 0.5, STEEL, rot=(0, math.pi / 2, 0), verts=48, name='vdoor')
conts = []
for k in range(10):
    x, y = VX - 5 + (k % 5) * 2.4, 3.8 - (k // 5) * 2.4
    cb = box((x, y, 0.8), (1.6, 1.6, 1.6), STEEL, 'cont'); conts.append(cb)
    stk = box((x, y, 1.7), (1.3, 1.3, 0.25), NOTE, 'stk'); conts.append(stk)
holeV = cyl((VX - 0.5, -2.5, 0.02), 0.8, 0.04, DARKM, verts=32, name='holeV')
drill = cone((VX - 0.5, -2.5, -0.6), 0.5, 0.05, 1.4, STEEL, name='drill')
emps = [man((VX + 9, -2 + k * 0.9, 0), 'emp%d' % k, 1.0, coat=WHITEM if k == 0 else COATS[1]) for k in range(3)]
# ------------------------------------------------ M: as notas (x = MX)
MX = 700.0
box((MX, 0, -0.1), (40, 40, 0.2), DARKM, 'mfloor')
stacks = []
for k in range(40):
    x, y = MX - 7 + (k % 8) * 2.0, -4 + (k // 8) * 2.0
    st = join([box((0, 0, 0.5), (1.5, 0.75, 1.0), NOTE, 'nb'), box((0, 0, 1.0), (1.52, 0.2, 0.04), NOTE2, 'band')], 'stack%d' % k)
    c0 = st.location.copy()
    for v in st.data.vertices: v.co += c0
    st.location = (x, y, 0); stacks.append(st)
fifty = text('R$ 50', (MX, -7.5, 0.05), 2.4, NOTE, name='fifty')

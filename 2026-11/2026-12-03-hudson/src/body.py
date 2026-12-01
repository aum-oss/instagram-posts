
# ============================================================ RIO HUDSON · VOO 1549
import random, bmesh
random.seed(1549)
s1, s2, s3, s4, s5, s6, s7, s8 = SC
def ease_io(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
SKY = hexc('b8c4cf'); SKY2 = hexc('9fb0c0'); INDOOR = hexc('1c2026'); MAPBG = hexc('20262e'); DUSK = hexc('c9b7a8')
RIVER = mat('river', hexc('4a6274')); BANK = mat('bank', hexc('6d6a62')); NJ = mat('nj', hexc('5e6a58'))
CITY = [mat('city%d' % i, hexc(c)) for i, c in enumerate(['8a95a3', '9da6b2', '76818f', 'b4bac2', '6c7684'])]
WINM = mat('winm', hexc('3a4250'))
FUS = mat('fus', hexc('e9ebee')); BELLY = mat('belly', hexc('3c4a63')); NAVY = mat('navy', hexc('1f2d4d')); RED = mat('red', hexc('c8323a'))
ENG = mat('eng', hexc('c9ccd2')); FAN = mat('fan', hexc('2a2d33')); GLASS = mat('glass', hexc('20262e')); TXTM = mat('txtm', hexc('1f2d4d'))
TARMAC = mat('tarmac', hexc('4b4d51')); LINE = mat('line', hexc('f4f4f0')); GRASS = mat('grass', hexc('7f8a63'))
GOOSE = mat('goose', hexc('4a3f36')); GOOSEW = mat('goosew', hexc('e8e2d6')); SMOKE = mat('smoke', hexc('3d3d40')); CLOUD = mat('cloud', hexc('f2f4f6'))
PANEL = mat('panel', hexc('2b2f36')); SCREEN = mat('screen', hexc('2f8f6a')); SCREEN2 = mat('screen2', hexc('c78a2a')); SEAT = mat('seat', hexc('3a3f48'))
WHITEM = mat('whitem', hexc('f2f0ea')); SKIN = mat('skin', hexc('c49a7a')); HAIR = mat('hair', hexc('8e8e8e')); SHOE = mat('shoe', hexc('1b1b1b'))
COATS = [mat('ct%d' % i, hexc(c)) for i, c in enumerate(['2f3b52', '6b3b2f', '4a5a3c', '7a6a55', '8a2f35', '3d5f7a', '55595f'])]
PANTS = mat('pants', hexc('2e3138')); PILOT = mat('pilot', hexc('1d2333')); SHIRTW = mat('shirtw', hexc('eceff3'))
FERRY = mat('ferry', hexc('f1f1ee')); FERRYB = mat('ferryb', hexc('2c4f86')); SLIDE = mat('slide', hexc('e8b23a')); SPLASH = mat('splash', hexc('e6eef3'))
LAND = mat('land', hexc('3d4652')); WATERM = mat('waterm', hexc('2c5d86')); GOOD = mat('good', hexc('3fbf6a')); BAD = mat('bad', hexc('e2453c')); YELM = mat('yelm', hexc('ffd23f'))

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

def airbus(name, s=1.0):
    """A320 com pintura da US Airways; nariz para +y; origem no centro da fuselagem."""
    P = []
    L, R = 12.0 * s, 0.62 * s
    f = cyl((0, 0, 0), R, L, FUS, rot=(math.pi / 2, 0, 0), name='fus'); P.append(f)
    b = cyl((0, 0, -0.18 * s), R * 0.97, L * 0.98, BELLY, rot=(math.pi / 2, 0, 0), name='belly'); b.scale = (1, 1, 1); P.append(b)
    n = sphere((0, L / 2, 0), R, FUS, 'nose', 3); n.scale = (1, 1.9, 0.95); P.append(n)
    P.append(box((0, L / 2 + 0.55 * s, 0.22 * s), (0.75 * s, 0.25 * s, 0.18 * s), GLASS, 'cockpitwin'))
    t = cone((0, -L / 2 - 1.4 * s, 0.15 * s), R, 0.18 * s, 2.8 * s, FUS, rot=(math.pi / 2, 0, 0), name='tailcone'); P.append(t)
    for k in range(18):
        for sx in (-1, 1):
            P.append(box((sx * R * 0.98, L / 2 - 1.2 * s - k * 0.55 * s, 0.18 * s), (0.04, 0.16 * s, 0.14 * s), GLASS, 'win'))
    for sx in (-1, 1):
        w = box((sx * 3.0 * s, -0.4 * s, -0.35 * s), (5.6 * s, 1.6 * s, 0.14 * s), FUS, 'wing'); w.rotation_euler = (0, sx * -0.09, sx * -0.35); P.append(w)
        P.append(box((sx * 5.75 * s, -1.25 * s, 0.05 * s), (0.08 * s, 0.6 * s, 0.6 * s), NAVY, 'winglet'))
        hs = box((sx * 1.5 * s, -L / 2 - 1.9 * s, 0.35 * s), (2.6 * s, 0.9 * s, 0.1 * s), FUS, 'hstab'); hs.rotation_euler = (0, 0, sx * -0.3); P.append(hs)
    fin = box((0, -L / 2 - 1.6 * s, 1.9 * s), (0.14 * s, 2.4 * s, 3.0 * s), NAVY, 'fin'); fin.rotation_euler = (0.38, 0, 0); P.append(fin)
    for k, c in enumerate((RED, WHITEM, RED)):
        st = box((0, -L / 2 - 1.15 * s + k * 0.18 * s, 1.0 * s + k * 0.45 * s), (0.16 * s, 1.8 * s, 0.12 * s), c, 'stripe'); st.rotation_euler = (0.38, 0, 0); P.append(st)
    o = join(P, name)
    c0 = o.location.copy()
    for v in o.data.vertices: v.co += c0
    o.location = (0, 0, 0); bpy.context.view_layer.update()
    engs = []
    for sx in (-1, 1):
        e = cyl((sx * 2.3 * s, 0.6 * s, -0.75 * s), 0.42 * s, 1.9 * s, ENG, rot=(math.pi / 2, 0, 0), name='engine')
        fn = cyl((sx * 2.3 * s, 1.56 * s, -0.75 * s), 0.36 * s, 0.05 * s, FAN, rot=(math.pi / 2, 0, 0), name='fan')
        for k in range(6):
            bl = box((0, 0.04 * s, 0), (0.06 * s, 0.03 * s, 0.6 * s), ENG, 'blade'); bl.rotation_euler = (0, k * math.pi / 6, 0); bl.parent = fn; bl.location = (0, 0.04 * s, 0); bl.rotation_euler = (0, 0, k * math.pi / 6)
        pyl = box((sx * 2.3 * s, 0.5 * s, -0.48 * s), (0.12 * s, 1.0 * s, 0.35 * s), FUS, 'pylon')
        for x in (e, pyl): x.parent = o
        fn.parent = o; engs.append((e, fn))
    lbl = text('US AIRWAYS', (0, 0, 0), 0.42 * s, TXTM, rot=(math.pi / 2, 0, math.pi / 2), name=name + '_lbl'); lbl.parent = o; lbl.location = (R * 0.97 + 0.01, 1.6 * s, 0.12 * s)
    lbl2 = text('US AIRWAYS', (0, 0, 0), 0.42 * s, TXTM, rot=(math.pi / 2, 0, -math.pi / 2), name=name + '_lbl2'); lbl2.parent = o; lbl2.location = (-R * 0.97 - 0.01, 1.6 * s, 0.12 * s)
    return o, engs

# ------------------------------------------------ A: o rio Hudson e Manhattan (origem)
river = box((0, 0, -0.3), (90, 900, 0.2), RIVER, 'river')
box((-170, 0, -0.1), (250, 900, 0.6), NJ, 'njbank'); box((170, 0, -0.1), (250, 900, 0.6), BANK, 'mbank')
for k in range(150):
    y = random.uniform(-380, 420); x = random.uniform(52, 150); h = random.uniform(10, 70) * (1.6 if -120 < y < 60 and x < 100 else 1)
    box((x, y, h / 2), (random.uniform(7, 14), random.uniform(7, 14), h), random.choice(CITY), 'bld')
for k in range(90):
    y = random.uniform(-380, 420); x = -random.uniform(52, 160); h = random.uniform(5, 26)
    box((x, y, h / 2), (random.uniform(7, 14), random.uniform(7, 14), h), random.choice(CITY[2:]), 'njbld')
esb = box((95, -40, 60), (12, 12, 120), CITY[3], 'tallest'); cone((95, -40, 128), 3, 0.2, 16, CITY[3], name='spire')
for k in range(6):
    box((47, -300 + k * 120, 0.6), (6, 22, 1.2), BANK, 'pier'); box((-47, -260 + k * 120, 0.6), (6, 22, 1.2), BANK, 'pier')
plane, ENGS = airbus('a320')
splash = [sphere((random.uniform(-6, 6), random.uniform(-6, 8), 0.0), random.uniform(0.3, 0.8), SPLASH, 'splash', 2) for k in range(30)]
SLIDES = [box((sx * 1.6, 3.5 + k * -7.2, -0.25), (2.2, 1.4, 0.35), SLIDE, 'slide', bevel=0.2) for sx in (-1, 1) for k in range(2)]
pax = []
for sx in (-1, 1):
    for k in range(7):
        pax.append(man((0, 0, 0), 'pax', 0.85))
ferries = []
for k in range(3):
    P = [hull_mesh(9, 3.4, 1.6, FERRY, 'fh'), box((-0.6, 0, 1.4), (5.2, 2.8, 1.4), FERRY, 'fc'), box((-0.6, 0, 0.75), (8.4, 3.3, 0.25), FERRYB, 'fb'),
         box((-0.6, 0, 2.2), (5.4, 3.0, 0.15), FERRYB, 'froof'), box((0.8, 0, 2.8), (1.4, 1.2, 1.0), FERRY, 'fbridge')]
    ferries.append(join(P, 'ferry%d' % k))

# ------------------------------------------------ B: decolagem em LaGuardia (x = LX)
LX = 1500.0
box((LX, 0, -0.2), (300, 600, 0.2), GRASS, 'lgagrass')
box((LX, 0, -0.05), (10, 400, 0.12), TARMAC, 'runway')
for k in range(30): box((LX, -190 + k * 13, 0.02), (0.4, 5, 0.02), LINE, 'rwline')
for k in range(6): box((LX + 30 + k * 18, 60 + (k % 2) * 10, 4), (14, 24, 8), CITY[k % 4], 'terminal')
box((LX + 22, -40, 9), (3, 3, 18), CITY[3], 'tower'); box((LX + 22, -40, 19), (5, 5, 3), GLASS, 'towercab')
box((LX - 90, 120, -0.25), (120, 400, 0.2), RIVER, 'eastriver')
plane2, ENGS2 = airbus('a320b')
# ------------------------------------------------ C: no céu com os gansos (x = GX)
GX = 2500.0
clouds = []
for k in range(40):
    c_ = sphere((GX + random.uniform(-120, 120), random.uniform(-200, 300), random.uniform(-40, -10)), random.uniform(6, 16), CLOUD, 'cloud', 2); c_.scale = (1.6, 1.2, 0.35)
plane3, ENGS3 = airbus('a320c')
plane3.location = (GX, 0, 0)
geese = []
for k in range(26):
    P = [sphere((0, 0, 0), 0.22, GOOSE, 'gb', 2), sphere((0, 0.32, 0.1), 0.1, GOOSE, 'gh', 2), box((0, 0, 0.02), (1.3, 0.25, 0.03), GOOSE, 'gw'), box((0, 0.2, 0.06), (0.06, 0.1, 0.06), GOOSEW, 'gchin')]
    g = join(P, 'goose%d' % k); g.scale = (1.4, 1.4, 1.4); geese.append(g)
smokes = [[sphere((0, 0, 0), 0.4, SMOKE, 'smk', 2) for k in range(10)] for e in range(2)]
# ------------------------------------------------ D: cabine (x = KX)
KX = 3500.0
box((KX, 0, -0.1), (6, 6, 0.2), PANEL, 'ckfloor'); box((KX, 3.2, 2.6), (6, 0.2, 1.4), PANEL, 'ckroof')
box((KX, 2.6, 0.9), (4.4, 0.9, 0.9), PANEL, 'ckpanel'); box((KX, 3.1, 0.55), (4.6, 0.2, 1.1), PANEL, 'cknose')
for k, sx in enumerate((-1.3, -0.6, 0.6, 1.3)): box((KX + sx, 2.2, 1.28), (0.5, 0.05, 0.38), SCREEN if k % 3 else SCREEN2, 'screen')
for sx in (-2.3, -0.75, 0.75, 2.3): box((KX + sx, 3.0, 1.9), (0.12, 0.12, 1.2), PANEL, 'pillar')
for sx in (-1, 1):
    box((KX + sx * 0.9, 0.2, 0.45), (0.8, 0.8, 0.2), SEAT, 'seat'); box((KX + sx * 0.9, -0.2, 1.0), (0.8, 0.15, 1.1), SEAT, 'seatback')
sully = man((KX - 0.9, 0.35, 0.55), 'sully', 1.0, coat=PILOT, hair=HAIR, sit=True); sully.rotation_euler = (0, 0, math.pi)
skiles = man((KX + 0.9, 0.35, 0.55), 'skiles', 1.0, coat=PILOT, hair=mat('hair2', hexc('3a2a1e')), sit=True); skiles.rotation_euler = (0, 0, math.pi)
for k in range(30):
    x = KX + random.uniform(-60, 60); y = random.uniform(90, 160); h = random.uniform(8, 40)
    box((x, y, h / 2 - 20), (6, 6, h), random.choice(CITY), 'ckcity')
box((KX, 120, -21), (300, 200, 0.2), RIVER, 'ckwater')
# ------------------------------------------------ E: mapa (x = MX)
MX = 4500.0
box((MX, 0, -0.2), (200, 260, 0.2), LAND, 'mapland')
HPTS = [(MX - 14, 120), (MX - 12, 60), (MX - 9, 10), (MX - 8, -30), (MX - 10, -80), (MX - 12, -120)]
_h = tube([(x, y, 0.0) for x, y in HPTS], 4.5, WATERM, 'maphudson'); _h.scale = (1, 1, 0.05)
_e2 = tube([(MX + 4, -100, 0.0), (MX + 12, -40, 0.0), (MX + 28, 0, 0.0), (MX + 60, 12, 0.0)], 3.0, WATERM, 'mapeast'); _e2.scale = (1, 1, 0.05)
LGA = (MX + 52, 22); TEB = (MX - 34, 62)
for (x, y), nm in ((LGA, 'LAGUARDIA'), (TEB, 'TETERBORO')):
    box((x, y, 0.15), (2, 16, 0.2), TARMAC, 'maprw'); text(nm, (x, y - 11, 0.3), 4.2, WHITEM, name='maplbl')
text('RIO HUDSON', (MX - 20, -40, 0.3), 2.6, WHITEM, rot=(0, 0, math.pi / 2), name='hlbl')
mapplane, _e = airbus('mapplane', 0.6)
def path_obj(pts, m, name, r=0.6):
    o = tube([(x, y, 0.4) for x, y in pts], r, m, name); o.data.bevel_factor_end = 0.0; o.scale = (1, 1, 0.3); return o
P_REAL = [(MX + 44, 34), (MX + 32, 50), (MX + 10, 56), (MX - 4, 44), (MX - 10, 20), (MX - 9, -10)]
P_LGA = [(MX + 10, 56), (MX + 30, 44), (MX + 44, 30), (MX + 50, 24)]
P_TEB = [(MX + 10, 56), (MX - 10, 62), (MX - 30, 63)]
P_SIM1 = [(MX + 44, 34), (MX + 40, 46), (MX + 46, 44), (MX + 52, 30), (MX + 52, 22)]
P_SIM2 = [(MX + 44, 34), (MX + 36, 50), (MX + 22, 58), (MX + 30, 48), (MX + 40, 36)]
pr = path_obj(P_REAL, YELM, 'preal'); plga = path_obj(P_LGA, BAD, 'plga', 0.45); pteb = path_obj(P_TEB, BAD, 'pteb', 0.45)
ps1 = path_obj(P_SIM1, GOOD, 'psim1'); ps2 = path_obj(P_SIM2, BAD, 'psim2')
xmarks = []
for (x, y) in ((MX + 50, 24), (MX - 30, 63)):
    a_ = box((x, y, 0.6), (5, 0.9, 0.3), BAD, 'xa'); a_.rotation_euler = (0, 0, 0.785); b_ = box((x, y, 0.6), (5, 0.9, 0.3), BAD, 'xb'); b_.rotation_euler = (0, 0, -0.785)
    xmarks.append((a_, b_))
crash = sphere((MX + 40, 36, 0.6), 2.2, BAD, 'crash', 2); crash.scale = (1, 1, 0.3)
t35 = text('+35 s', (MX + 24, 64, 0.5), 4.0, BAD, name='t35'); tok = text('0 s', (MX + 58, 40, 0.5), 4.0, GOOD, name='tok')

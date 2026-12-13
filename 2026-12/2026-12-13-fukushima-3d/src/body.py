# ============================================================ FUKUSHIMA 2011
import random
random.seed(2011)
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
def base_origin(o, z0=None):
    """origem no fundo do objeto (para escalar em z a partir da base)"""
    cx, cy, cz = o.location
    mn = min(v.co.z for v in o.data.vertices)
    for v in o.data.vertices: v.co.z -= mn
    o.location = (cx, cy, cz + mn); return o

SKY = hexc('a9cbe6'); GREY = hexc('7f8d99'); NIGHTC = hexc('101826'); LAB = hexc('22262e'); DUSK = hexc('c8a9a3')
SEA = mat('sea', hexc('2a6a9c')); FOAM = mat('foam', hexc('e8f4fb')); WAVE = mat('wave', hexc('c4ecff'))
LAND = mat('land', hexc('8c8a7c')); CLIFF = mat('cliff', hexc('6f6a5d')); GRASS = mat('grass', hexc('6d8a52'))
RB = mat('rb', hexc('e9ecef')); RB2 = mat('rb2', hexc('c6ccd3')); SKYBLUE = mat('skyb', hexc('8fb7dc'))
TURB = mat('turb', hexc('b8bfc6')); WALLC = mat('wallc', hexc('9da3a8')); WIN = mat('win', hexc('ffd76a'))
DARK = mat('dark', hexc('2a2e35')); STEEL = mat('steel', hexc('9aa3ad')); STEEL2 = mat('steel2', hexc('5f6873'))
RED = mat('red', hexc('d23b2e')); YEL = mat('yel', hexc('ffd23f')); TXT = mat('txt', hexc('ffffff'))
GEN = mat('gen', hexc('2f8f5b')); LAMP = mat('lamp', hexc('fff3c4')); FLOODW = mat('floodw', hexc('3b6f8f'))
CORE = mat('core', hexc('ff9a3c')); WATER = mat('water', hexc('3aa0e0')); SMOKE = mat('smoke', hexc('9a9ea4'))
HOUSE = [mat('h1', hexc('e9e2d3')), mat('h2', hexc('d7d0c0')), mat('h3', hexc('cfc6b4'))]
ROOF = [mat('r1', hexc('6b3a33')), mat('r2', hexc('3d4f63')), mat('r3', hexc('5a5a5f'))]
TREE = mat('tree', hexc('3f6b3a')); ROAD = mat('road', hexc('45484d'))

# ------------------------------------------------ usina na costa (x = 0)
box((0, -760, -0.5), (900, 1500, 1.0), SEA, 'seafloor')          # mar (topo z=0)
box((0, 70, 5.0), (900, 180, 10.0), LAND, 'platform')           # plataforma: topo z=10, borda y=-20
box((0, 175, 10.2), (900, 30, 0.4), GRASS, 'grass')
box((0, -24, 2.0), (360, 8, 4.0), CLIFF, 'quay')                # cais baixo (topo z=4)
SEAWALL = box((0, -60, 2.85), (360, 3, 5.7), WALLC, 'seawall')   # quebra-mar 5,7 m
for x in range(-150, 151, 25):
    box((x, -26, 5.0), (6, 3, 2.0), STEEL2, 'pump')            # bombas de água do mar
REACT, ROOFS, WINS = [], [], []
for k, x in enumerate((-66, -22, 22, 66)):
    r = box((x, 40, 10 + 14), (26, 26, 28), RB, 'reactor%d' % k)
    rf = box((x, 40, 10 + 28 + 2.5), (26, 26, 5), RB2, 'roof%d' % k)
    for z in (16, 30):
        for xx in (-8, 0, 8):
            WINS.append(box((x + xx, 26.95, z), (3, 0.2, 1.4), SKYBLUE, 'pat'))
    t = text(str(k + 1), (x, 26.9, 34), 5, mat('num%d' % k, hexc('1d3c8a')), rot=(math.pi / 2, 0, 0), name='n%d' % k)
    REACT.append(r); ROOFS.append(rf); ROOFS.append(t)
TURBS = []
for k, x in enumerate((-66, -22, 22, 66)):
    tb = box((x, 5, 10 + 8), (36, 22, 16), TURB, 'turb%d' % k)
    for xx in range(-14, 15, 7):
        WINS.append(box((x + xx, -6.1, 21), (4, 0.2, 1.6), WIN, 'tw'))
    TURBS.append(tb)
cyl((0, 75, 10 + 60), 3.5, 120, mat('stack', hexc('d9d9d9')), verts=24, name='stack')
for k in range(9):
    cyl((0, 75, 16 + k * 13), 3.7, 2.0, RED, verts=24, name='band')
TOWERS = []
for k, y in enumerate((110, 150, 190, 230)):
    tw = cone((120, y, 10 + 15), 3, 0.6, 30, STEEL2, verts=4, name='tower%d' % k)
    box((120, y, 10 + 28), (14, 1, 1), STEEL2, 'arm').parent = tw
    TOWERS.append(tw)
# marcadores de altura no cais
POLE = box((-150, -30, 8), (0.8, 0.8, 16), mat('pole', hexc('f4f4f4')), 'pole')
for z, lab, m in ((5.7, '5,7 m', YEL), (10, '10 m', TXT), (15, '15 m', RED)):
    box((-147, -29.4, z), (5.5, 0.3, 0.35), m, 'mark')
    text(lab, (-143, -29.2, z + 0.2), 2.2, m, rot=(math.pi / 2, 0, math.pi), name='lab')
# tsunami: parede de água que avança
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -54, 7.5)); RAMP = bpy.context.object; RAMP.scale = (380, 60, 15)
bpy.ops.object.transform_apply(scale=True)
for v in RAMP.data.vertices:
    if v.co.z > 0 and v.co.y < 0: v.co.z = -7.3
RAMP.data.materials.append(WAVE)
WV = join([box((0, 0, 0.5), (1, 1, 1), WAVE, 'w0'), box((0, -10, 7.5), (380, 28, 15), WAVE, 'wb'),
           cyl((0, 4, 7.5), 7.5, 380, WAVE, rot=(0, math.pi / 2, 0), verts=40, name='wc'), RAMP], 'wave')
WV.location = (0, -420, -200)
CREST = cyl((0, -400, 15.2), 2.2, 380, FOAM, rot=(0, math.pi / 2, 0), verts=24, name='crest')
FLOOD = box((0, 95, 0), (880, 310, 1.0), mat('floodl', hexc('5fa7d3')), 'flood')
base_origin(FLOOD)
FLOOD.scale = (1, 1, 0.01)
# fumaça das explosões
SMK = []
for k in (0, 2, 3):
    for j in range(7):
        s_ = sphere((REACT[k].location.x + random.uniform(-8, 8), 40 + random.uniform(-8, 8), 42), 1, SMOKE, 'smk', 2)
        SMK.append((k, s_))
DEB = []
for k in (0, 2, 3):
    for j in range(14):
        d = box((REACT[k].location.x + random.uniform(-10, 10), 40 + random.uniform(-10, 10), 40), (random.uniform(1, 3),) * 3, RB2, 'deb')
        DEB.append((k, d))

# ------------------------------------------------ cidade evacuada (x = CX)
CX = 900.0
box((CX, 0, -0.06), (500, 500, 0.1), GRASS, 'cground')
box((CX, 0, 0.0), (14, 400, 0.05), ROAD, 'croad'); box((CX, 0, 0.01), (400, 12, 0.05), ROAD, 'croad2')
for k in range(60):
    x = CX + random.uniform(-150, 150); y = random.uniform(-150, 150)
    if abs(x - CX) < 14 or abs(y) < 12: continue
    w_, d_ = random.uniform(6, 10), random.uniform(6, 9)
    box((x, y, 1.6), (w_, d_, 3.2), random.choice(HOUSE), 'house')
    rf = cone((x, y, 4.1), max(w_, d_) * 0.72, 0.1, 1.8, random.choice(ROOF), verts=4, name='roof'); rf.rotation_euler = (0, 0, math.pi / 4)
for k in range(50):
    x = CX + random.uniform(-200, 200); y = random.uniform(-200, 200)
    if abs(x - CX) < 16 or abs(y) < 14: continue
    cone((x, y, 3), random.uniform(1.5, 2.5), 0, random.uniform(5, 7), TREE, verts=10, name='tree')
BAR = box((CX, -60, 1.0), (14, 0.6, 1.0), mat('barrier', hexc('f2c230')), 'barrier')

# ------------------------------------------------ subsolo dos geradores (x = GX)
GX = 600.0
box((GX, 0, -0.1), (16, 12, 0.2), DARK, 'gfloor')
box((GX, 6.1, 2.5), (16, 0.2, 5), WALLC, 'gwall')
box((GX - 8.1, 0, 2.5), (0.2, 12, 5), WALLC, 'gwall2')
box((GX + 8.1, 0, 2.5), (0.2, 12, 5), WALLC, 'gwall3')
GLAMPS = [box((GX - 5 + k * 5, 2, 4.9), (2.2, 0.4, 0.1), LAMP, 'glamp') for k in range(3)]
GENS = []
for k, x in enumerate((-3.5, 3.5)):
    g = [box((GX + x, 2, 1.1), (5, 2.4, 2.2), GEN, 'genbody'),
         cyl((GX + x - 1.2, 2, 2.6), 0.35, 1.0, STEEL2, verts=16, name='exh'),
         box((GX + x + 2.6, 2, 0.9), (0.4, 1.8, 1.6), STEEL, 'genpanel')]
    for j in range(4):
        g.append(cyl((GX + x - 1.8 + j * 1.2, 0.75, 1.3), 0.28, 0.1, STEEL, rot=(math.pi / 2, 0, 0), verts=16, name='fan'))
    GENS.append(join(g, 'gen%d' % k))
gtxt = text('GERADORES A DIESEL', (GX, 6.0, 3.9), 0.6, TXT, rot=(math.pi / 2, 0, 0), name='gtxt')
GW = box((GX, 0, 0), (16, 12, 1.0), FLOODW, 'gwater'); base_origin(GW); GW.scale = (1, 1, 0.01)

# ------------------------------------------------ reator em corte (x = RX)
RX = 750.0
box((RX, 0, -0.2), (14, 10, 0.4), DARK, 'rfloor')
box((RX, 4.2, 5), (14, 0.4, 10), WALLC, 'rwall')
VESS = []
for k in range(24):     # vaso em corte (só metade de trás)
    a = math.pi * k / 23
    o = box((RX + 2.2 * math.cos(a), 0.2 + 2.2 * math.sin(a), 4.5), (0.62, 0.35, 7.0), STEEL, 'vess')
    o.rotation_euler = (0, 0, a + math.pi / 2); VESS.append(o)
box((RX, 1.2, 0.9), (4.8, 2.4, 0.4), STEEL, 'vbot')
RW = box((RX, 1.9, 1.1), (4.2, 0.9, 1.0), WATER, 'rwater'); base_origin(RW); RW.scale = (1, 1, 6.0)
RODS = [box((RX - 1.5 + k * 0.5, 1.0, 3.6), (0.28, 0.28, 3.4), CORE, 'fuel') for k in range(7)]
for k, y in enumerate((5.5, 2.6)):
    tube([(RX + 2.3, 0.6, y), (RX + 5.5, 0.6, y), (RX + 5.5, 0.6, 1.0 if k else 6.5)], 0.25, STEEL2, 'loop%d' % k)
PUMP = cyl((RX + 5.5, 0.6, 4.0), 0.7, 1.4, GEN, verts=20, name='pump')
FLOWB = [sphere((RX + 2.4, 0.3, 5.5), 0.16, mat('fb', hexc('8fd4ff')), 'fb', 1) for k in range(10)]

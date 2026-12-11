# ============================================================ TOKAIMURA 1999
import random
random.seed(1999)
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
def part(objs, name):
    o = join(objs, name); c0 = o.location.copy()
    for v in o.data.vertices: v.co += c0
    o.location = (0, 0, 0); return o

LAB = hexc('262b35'); SKY = hexc('9cc3e6'); NIGHTC = hexc('0d1422'); DAWN = hexc('b9a4b4')
WALL = mat('wall', hexc('c9ccc8')); FLOOR = mat('floor', hexc('8e958f')); STEEL = mat('steel', hexc('a7b0ba'))
STEEL2 = mat('steel2', hexc('6f7882')); SOL = mat('sol', hexc('c9d65a')); WAT = mat('wat', hexc('3a9ee0'))
SUIT = mat('suit', hexc('eef0f2')); SKIN = mat('skin', hexc('d8b08c')); HAIR = mat('hair', hexc('15120f'))
SHOE = mat('shoe', hexc('2a2a2a')); MASK = mat('mask', hexc('2b3340')); DESK = mat('desk', hexc('7c8a96'))
RED = mat('red', hexc('d23b2e')); YEL = mat('yel', hexc('ffd23f')); TXT = mat('txt', hexc('ffffff'))
NEU = mat('neu', hexc('8fe4ff')); BLK = mat('blk', hexc('1b1d21'))
CONC = mat('conc', hexc('b9bcb8')); CONC2 = mat('conc2', hexc('9a9e9a')); GROUND = mat('ground', hexc('5f7a4e'))
ROAD = mat('road', hexc('45484d')); WIN = mat('win', hexc('ffd76a')); BWIN = mat('bwin', hexc('5d6a78'))
ROOF = [mat('r1', hexc('6b3a33')), mat('r2', hexc('3d4f63')), mat('r3', hexc('5a5a5f'))]
HOUSE = [mat('h1', hexc('e9e2d3')), mat('h2', hexc('d7d0c0')), mat('h3', hexc('cfc6b4'))]
TREE = mat('tree', hexc('3f6b3a')); POL = mat('pol', hexc('f4f4f4')); SIREN = mat('siren', hexc('ff3b30'))

def man(loc, name, s=1.0, suit=SUIT, helmet=False, arms_up=0.0):
    P = []
    P.append(cyl((0, 0, 1.0 * s), 0.24 * s, 0.74 * s, suit, name='torso', bevel=0.05 * s))
    P.append(cyl((0, 0, 1.38 * s), 0.09 * s, 0.1 * s, SKIN, name='neck'))
    P.append(sphere((0, 0, 1.55 * s), 0.17 * s, SKIN, 'head', 3))
    if helmet:
        hm = sphere((0, 0, 1.6 * s), 0.21 * s, suit, 'hood', 3); hm.scale = (1, 1, 1.05); P.append(hm)
        P.append(box((0, -0.17 * s, 1.55 * s), (0.22 * s, 0.06 * s, 0.14 * s), MASK, 'visor'))
    else:
        hh = sphere((0, 0.02 * s, 1.61 * s), 0.175 * s, HAIR, 'hair', 3); hh.scale = (1, 1, 0.75); P.append(hh)
    for sx in (-1, 1):
        P.append(cyl((sx * 0.3 * s, -0.08 * s - arms_up * 0.15, 1.0 * s + arms_up * 0.2), 0.07 * s, 0.62 * s, suit,
                     rot=(0.2 + arms_up, sx * 0.15, 0), name='arm'))
        P.append(cyl((sx * 0.12 * s, 0, 0.34 * s), 0.095 * s, 0.62 * s, suit, name='leg'))
        P.append(box((sx * 0.12 * s, -0.05 * s, 0.04 * s), (0.14 * s, 0.26 * s, 0.08 * s), SHOE, 'shoe'))
    o = join(P, name)
    cx, cy, cz = o.location
    mnz = min(v.co.z for v in o.data.vertices) + cz
    for v in o.data.vertices: v.co.x += cx; v.co.y += cy; v.co.z += cz - mnz
    o.location = loc; return o

def bucket(loc, name):
    b = cyl((0, 0, 0.16), 0.16, 0.32, STEEL, verts=24, name='bk')
    l = cyl((0, 0, 0.31), 0.14, 0.02, SOL, verts=24, name='bkl')
    h = tube([(-0.15, 0, 0.3), (-0.1, 0, 0.44), (0.1, 0, 0.44), (0.15, 0, 0.3)], 0.012, STEEL2, 'hnd')
    o = part([b, l, h], name); o.location = loc
    # origem na base
    return o

# ------------------------------------------------ sala de processamento (x = 0)
box((0, 2, -0.1), (11, 9, 0.2), FLOOR, 'floor')
box((0, 6.6, 2.0), (11, 0.3, 4.2), WALL, 'backwall')
box((-5.6, 2, 2.0), (0.3, 9, 4.2), WALL, 'leftwall')
box((5.6, 4.5, 2.0), (0.3, 4, 4.2), WALL, 'rightwall')
for k in range(5):
    box((-4 + k * 2, 6.42, 3.6), (1.4, 0.05, 0.12), mat('lamp%d' % k, hexc('f2f6ff')), 'lamp')
sign = text('LIMITE: 2,4 kg', (-2.6, 6.43, 2.6), 0.32, RED, rot=(math.pi / 2, 0, 0), name='sign')
box((-2.6, 6.46, 2.6), (2.9, 0.04, 0.6), mat('signbg', hexc('f4efe2')), 'signbg')
# tanque de precipitação com camisa d'água (em anéis divididos para o corte)
TX, TY = 0.6, 3.0
for a in range(4):
    ang = a * math.pi / 2 + math.pi / 4
    cyl((TX + 0.45 * math.cos(ang), TY + 0.45 * math.sin(ang), 0.25), 0.05, 0.5, STEEL2, verts=8, name='leg')
def ring(r, thick, z0, h, m, name, n=28):
    front, back = [], []
    for k in range(n):
        a = 2 * math.pi * k / n
        o = box((TX + r * math.cos(a), TY + r * math.sin(a), z0 + h / 2), (2 * math.pi * r / n * 1.08, thick, h), m, name)
        o.rotation_euler = (0, 0, a + math.pi / 2)
        (front if math.sin(a) < -0.05 else back).append(o)
    return part(front, name + '_f'), part(back, name + '_b')
JACK_F, JACK_B = ring(0.62, 0.06, 0.5, 1.3, STEEL, 'jacket')
WATR_F, WATR_B = ring(0.53, 0.12, 0.5, 1.22, WAT, 'water')
INN_F, INN_B = ring(0.44, 0.04, 0.5, 1.3, STEEL2, 'inner')
SOLC = cyl((TX, TY, 0.5 + 0.55), 0.41, 1.1, SOL, verts=32, name='solution')
for o in (SOLC,):
    for v in o.data.vertices: pass
box((TX, TY, 1.83), (1.35, 1.35, 0.06), STEEL2, 'lid') if False else None
FUN = cone((TX + 0.2, TY - 0.15, 2.0), 0.26, 0.05, 0.4, STEEL, name='funnel')
cyl((TX + 0.2, TY - 0.15, 1.75), 0.04, 0.3, STEEL, verts=12, name='fpipe')
# camisa: dreno e válvula
PIPE = tube([(TX + 0.62, TY, 0.6), (TX + 1.3, TY, 0.6), (TX + 1.3, TY, 0.15), (TX + 2.3, TY, 0.15)], 0.05, STEEL2, 'drain')
bpy.ops.mesh.primitive_torus_add(major_radius=0.16, minor_radius=0.03, location=(TX + 1.3, TY - 0.12, 0.42), rotation=(math.pi / 2, 0, 0))
VALVE = bpy.context.object; VALVE.name = 'valve'; VALVE.data.materials.append(RED)
cyl((TX + 1.3, TY - 0.06, 0.42), 0.05, 0.12, RED, rot=(math.pi / 2, 0, 0), name='vstem')
FLOW = cyl((TX + 2.3, TY, 0.08), 0.05, 0.16, WAT, verts=12, name='flow')
# bancada e baldes
box((-3.6, 5.2, 0.45), (2.6, 1.0, 0.9), DESK, 'desk')
BK = [bucket((-3.8 + k * 0.42, 0.8, 0.0), 'b%d' % k) for k in range(7)]
POUR = bucket((0, 0, 0), 'pour')
# operários
W1 = man((TX - 0.95, TY - 0.35, 0), 'w1', arms_up=0.9)
W2 = man((TX + 0.75, TY + 0.75, 0), 'w2', arms_up=0.5)
W3 = man((-3.6, 4.4, 0), 'w3')
W1.rotation_euler = (0, 0, math.pi / 2 + 0.3); W2.rotation_euler = (0, 0, 2.6); W3.rotation_euler = (0, 0, math.pi)
# nêutrons (corte)
NEU_S = [sphere((TX, TY, 1.0), 0.05, NEU, 'n', 1) for k in range(40)]
NEU_D = [(random.uniform(0, 2 * math.pi), random.uniform(-0.6, 0.6), random.uniform(0, 1)) for k in range(40)]

# ------------------------------------------------ fábrica e vila (x = EX)
EX = 300.0
box((EX, 20, -0.06), (420, 300, 0.1), GROUND, 'ground')
box((EX, -12, 0.0), (300, 6, 0.04), ROAD, 'road')
plant = box((EX, 0, 3), (18, 9, 6), CONC, 'plant', bevel=0.1)
box((EX, 0, 6.2), (18.4, 9.4, 0.4), CONC2, 'proof')
box((EX + 6, 1, 7.5), (4, 4, 3), CONC2, 'box2')
cyl((EX - 7, 3, 9), 0.7, 12, CONC2, verts=16, name='chimney')
WINS = []
for x in range(-7, 8, 2):
    WINS.append(box((EX + x, -4.52, 4.2), (1.2, 0.06, 0.9), BWIN, 'win'))
GLOWM = mat('glowm', hexc('5d6a78')); GLOW = box((EX + 1, -4.53, 2.0), (2.2, 0.06, 1.4), GLOWM, 'glow')
DOOR = box((EX - 4, -4.53, 1.2), (1.6, 0.06, 2.4), BLK, 'door')
JCO = text('JCO', (EX - 4.5, -4.56, 5.4), 1.0, mat('jco', hexc('1d3c8a')), rot=(math.pi / 2, 0, 0), name='jco')
for x in range(-11, 12, 2):
    cyl((EX + x, -8, 0.6), 0.05, 1.2, STEEL2, verts=8, name='fence')
box((EX, -8, 1.1), (22, 0.04, 0.05), STEEL2, 'rail')
HOUSES = []
for k in range(26):
    x = EX + random.uniform(-80, 80); y = random.uniform(-40, 70)
    if abs(x - EX) < 16 and -14 < y < 10: continue
    if -16 < y < -8: continue
    w_, d_ = random.uniform(5, 8), random.uniform(4, 7)
    hb = box((x, y, 1.4), (w_, d_, 2.8), random.choice(HOUSE), 'house')
    rf = cone((x, y, 3.6), max(w_, d_) * 0.72, 0.1, 1.6, random.choice(ROOF), verts=4, name='roof'); rf.rotation_euler = (0, 0, math.pi / 4)
    hw = box((x, y - d_ / 2 - 0.03, 1.5), (1.0, 0.04, 0.8), WIN, 'hwin'); HOUSES.append(hw)
for k in range(40):
    x = EX + random.uniform(-110, 110); y = random.uniform(-60, 110)
    if abs(x - EX) < 18 and -16 < y < 12: continue
    if -16 < y < -8: continue
    cone((x, y, 2.5), random.uniform(1.2, 2.0), 0.0, random.uniform(4, 6), TREE, verts=10, name='tree')
CARS = []
for k, x in enumerate((9, 14, 19)):
    c_ = part([box((EX + x, -12, 0.6), (4.2, 1.9, 1.0), POL, 'cb'), box((EX + x, -12, 1.3), (2.4, 1.7, 0.6), BLK, 'ct'),
               box((EX + x, -12, 1.7), (0.8, 0.5, 0.2), SIREN, 'cs')], 'car%d' % k)
    CARS.append(c_)
VOL = [man((EX - 16 - 1.2 * k, -11 + 0.6 * (k % 2), 0), 'v%d' % k, helmet=True) for k in range(4)]
FW = [man((EX - 7 + 1.6 * k, -6.2, 0), 'fw%d' % k) for k in range(3)]

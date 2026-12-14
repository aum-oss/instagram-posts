# ============================================================ THREE MILE ISLAND 1979
import random
random.seed(1979)
s1, s2, s3, s4, s5, s6, s7, s8 = SC
FOL = T['follow']
def ease_io(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def sphere(loc, r, m, name='sph', sub=2):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=loc)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def cone(loc, r1, r2, depth, m, rot=(0, 0, 0), verts=32, name='cone'):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def base_origin(o):
    mn = min(v.co.z for v in o.data.vertices)
    for v in o.data.vertices: v.co.z -= mn
    o.location = (o.location.x, o.location.y, o.location.z + mn); return o
def person(loc, rotz, shirt, name='op'):
    x, y, z = loc
    parts = [cyl((x, y, z + 0.45), 0.13, 0.9, mat('pants', hexc('2b2f3a')), verts=16, name='legs'),
             cyl((x, y, z + 1.2), 0.22, 0.65, shirt, verts=20, name='torso'),
             sphere((x, y, z + 1.68), 0.14, mat('skin', hexc('c99a7a')), 'head')]
    o = join(parts, name); o.rotation_euler = (0, 0, rotz); return o

NIGHT = hexc('0e1626'); DAWN = hexc('b9a7b8'); LAB = hexc('1c2028'); ROOM = hexc('2a2f36'); DAY = hexc('9fc1dc')
RIVER = mat('river', hexc('1a3550')); ISLAND = mat('island', hexc('3f4a3a')); TOWER = mat('tower', hexc('c9c4bb'))
DOME = mat('dome', hexc('d8d6d0')); BLD = mat('bld', hexc('9da3aa')); WINL = mat('winl', hexc('ffd76a'))
STEAM = mat('steam', hexc('eef2f5')); PANEL = mat('panel', hexc('6c7f72')); DESK = mat('desk', hexc('4a4f57'))
STEEL = mat('steel', hexc('9aa3ad')); STEEL2 = mat('steel2', hexc('5f6873')); WALLC = mat('wallc', hexc('9da3a8'))
DARK = mat('dark', hexc('2a2e35')); TXT = mat('txt', hexc('ffffff')); YEL = mat('yel', hexc('ffd23f'))
LAMPV = mat('lampv', hexc('ff3b30')); CORE = mat('core', hexc('ff9a3c')); WATER = mat('water', hexc('3aa0e0'))
INJ = mat('inj', hexc('8fd4ff')); VALVE = mat('valve', hexc('d23b2e')); LEVEL = mat('level', hexc('3ddc84'))
ROD = mat('rod', hexc('2f3338'))
LAMPC = [mat('l%d' % i, hexc(c)) for i, c in enumerate(('3ddc84', 'ffd23f', 'ff9a3c', '8fd4ff', 'e9ecef'))]

# ------------------------------------------------ usina na ilha (origem)
box((0, 0, -0.5), (3000, 3000, 1.0), RIVER, 'river')
isl = cyl((0, 40, 0.5), 160, 1.6, ISLAND, verts=64, name='island'); isl.scale = (1.0, 0.55, 1.0)
TOWERS = []
for k, (x, y) in enumerate(((-90, 95), (-45, 105), (45, 105), (90, 95))):
    t = cone((x, y, 1 + 22), 17, 10.5, 44, TOWER, verts=48, name='tower%d' % k)
    cone((x, y, 1 + 44 + 4), 10.5, 11.5, 8, TOWER, verts=48, name='towertop')
    TOWERS.append(t)
PLUME = []
for k, (x, y) in enumerate(((-90, 95), (-45, 105))):     # só a unidade 1 solta vapor
    for j in range(6):
        PLUME.append(sphere((x + j * 2.5, y - j * 1.0, 55 + j * 6), 7 + j * 1.4, STEAM, 'plume'))
for k, x in enumerate((-35, 35)):
    cyl((x, 30, 1 + 14), 13, 28, DOME, verts=48, name='cont%d' % k)
    s = sphere((x, 30, 29), 13, DOME, 'domecap', 3); s.scale = (1, 1, 0.55)
    text(str(k + 1), (x, 16.9, 20), 6, mat('n%d' % k, hexc('1d3c8a')), rot=(math.pi / 2, 0, 0), name='nn')
for k, x in enumerate((-35, 35)):
    box((x, -5, 1 + 9), (40, 22, 18), BLD, 'turb%d' % k)
    for xx in range(-15, 16, 6):
        box((x + xx, -16.1, 14), (3.5, 0.2, 1.5), WINL, 'win')
box((0, 10, 6), (24, 18, 10), BLD, 'aux')
for xx in range(-9, 10, 6): box((xx, 0.9, 8), (3, 0.2, 1.3), WINL, 'win')
cyl((0, 45, 40), 2.2, 80, mat('stack', hexc('d9d9d9')), verts=20, name='stack')
for k in range(20):   # luzes na margem
    a = 2 * math.pi * k / 20
    box((165 * math.cos(a) * 0.97, 40 + 160 * 0.55 * math.sin(a) * 0.97, 2.2), (1.2, 1.2, 1.2), WINL, 'shore')

# ------------------------------------------------ sala de controle (x = PX)
PX = 400.0
box((PX, 0, -0.05), (16, 14, 0.1), mat('floor', hexc('3b3f46')), 'cfloor')
box((PX, 5.2, 2.0), (12, 0.6, 4.0), PANEL, 'panelwall')
box((PX, 4.4, 0.8), (12, 1.4, 1.6), PANEL, 'console')
LAMPS = []
for r in range(6):
    for c in range(22):
        x = PX - 5.25 + c * 0.5; z = 2.0 + r * 0.32
        if 9 <= c <= 12 and 2 <= r <= 4: continue
        LAMPS.append(box((x, 4.88, z), (0.2, 0.06, 0.14), random.choice(LAMPC), 'lamp'))
box((PX, 4.86, 2.95), (1.7, 0.08, 1.05), DARK, 'lampframe')
BIG = cyl((PX, 4.8, 2.95), 0.36, 0.12, LAMPV, rot=(math.pi / 2, 0, 0), verts=32, name='biglamp')
text('VÁLVULA', (PX, 4.79, 2.5), 0.16, TXT, rot=(math.pi / 2, 0, 0), name='lbl')
# indicador de nível (barra alta)
box((PX + 3.2, 4.86, 2.95), (0.5, 0.08, 1.2), DARK, 'lvlframe')
LVL = box((PX + 3.2, 4.8, 2.4), (0.34, 0.06, 1.0), LEVEL, 'lvl'); base_origin(LVL); LVL.scale = (1, 1, 0.3)
text('NÍVEL', (PX + 3.2, 4.79, 2.25), 0.12, TXT, rot=(math.pi / 2, 0, 0), name='lbl2')
box((PX, 2.6, 0.75), (6, 1.6, 0.08), DESK, 'desk')
for x in (-2.6, 2.6): box((PX + x, 2.6, 0.37), (0.12, 1.4, 0.74), DESK, 'deskleg')
LEVER = box((PX + 1.2, 3.9, 1.95), (0.08, 0.08, 0.7), VALVE, 'lever')
cyl((PX + 1.2, 3.9, 1.6), 0.12, 0.12, STEEL2, verts=16, name='leverbase')
OPS = [person((PX - 0.9, 3.0, 0), 0.15, mat('shirt1', hexc('e9ecef')), 'op1'),
       person((PX + 1.2, 3.0, 0), -0.1, mat('shirt2', hexc('7aa6d8')), 'op2')]

# ------------------------------------------------ reator em corte (x = RX)
RX = 600.0
box((RX, 0, -0.2), (22, 12, 0.4), DARK, 'rfloor')
box((RX, 4.2, 6), (22, 0.4, 12), WALLC, 'rwall')
for k in range(24):
    a = math.pi * k / 23
    o = box((RX + 2.2 * math.cos(a), 0.2 + 2.2 * math.sin(a), 4.5), (0.62, 0.35, 7.0), STEEL, 'vess')
    o.rotation_euler = (0, 0, a + math.pi / 2)
box((RX, 1.2, 0.9), (4.8, 2.4, 0.4), STEEL, 'vbot')
RW = box((RX, 1.9, 1.1), (4.2, 0.9, 1.0), WATER, 'rwater'); base_origin(RW); RW.scale = (1, 1, 6.5)
RODS = [box((RX - 1.5 + k * 0.5, 1.0, 3.6), (0.28, 0.28, 3.4), CORE, 'fuel') for k in range(7)]
CRODS = [box((RX - 1.25 + k * 0.5, 0.8, 7.6), (0.14, 0.14, 3.4), ROD, 'crod') for k in range(6)]
# pressurizador + válvula + tanque
PZX = RX + 6.0
cyl((PZX, 1.0, 5.5), 1.1, 8, STEEL, verts=32, name='pzr')
s_ = sphere((PZX, 1.0, 9.5), 1.1, STEEL, 'pzrtop'); s_.scale = (1, 1, 0.5)
tube([(RX + 2.3, 0.6, 3.0), (PZX - 1.1, 0.6, 3.0)], 0.22, STEEL2, 'surge')
tube([(PZX, 1.0, 10.0), (PZX, 1.0, 11.0), (PZX + 3.5, 1.0, 11.0), (PZX + 3.5, 1.0, 2.2)], 0.16, STEEL2, 'relief')
VALV = box((PZX + 1.6, 1.0, 11.0), (0.7, 0.6, 0.6), VALVE, 'valve')
text('VÁLVULA', (PZX + 1.6, 0.3, 11.7), 0.32, TXT, rot=(math.pi / 2, 0, 0), name='vlbl')
cyl((PZX + 3.5, 1.0, 1.1), 1.0, 2.2, STEEL2, rot=(0, 0, 0), verts=24, name='tank')
text('TANQUE', (PZX + 3.5, -0.05, 1.2), 0.26, TXT, rot=(math.pi / 2, 0, 0), name='tlbl')
PZW = box((PZX, 0.6, 1.6), (1.6, 0.3, 1.0), WATER, 'pzw'); base_origin(PZW); PZW.scale = (1, 1, 6.5)
PUFFS = [sphere((PZX + 1.6, 1.0, 11.0), 0.3, STEAM, 'puff', 1) for k in range(14)]
# injeção de emergência (entra pela esquerda)
tube([(RX - 7.0, 0.6, 5.0), (RX - 2.3, 0.6, 5.0)], 0.22, STEEL2, 'hpi')
box((RX - 7.0, 0.6, 4.2), (1.4, 1.2, 1.6), mat('pumpg', hexc('2f8f5b')), 'hpipump')
text('ÁGUA DE EMERGÊNCIA', (RX - 5.0, 0.0, 6.0), 0.3, TXT, rot=(math.pi / 2, 0, 0), name='hlbl')
INJB = [sphere((RX - 6.5, 0.3, 5.0), 0.15, INJ, 'inj', 1) for k in range(10)]
# bombas do secundário (giram)
FANS = []
for k, x in enumerate((-9.0, -7.0)):
    cyl((RX + x, 1.5, 9.5), 0.7, 0.8, mat('pumps', hexc('2f8f5b')), rot=(math.pi / 2, 0, 0), verts=20, name='pmp')
    f = box((RX + x, 0.95, 9.5), (1.1, 0.06, 0.18), STEEL, 'blade'); FANS.append(f)
text('BOMBAS', (RX - 8.0, 0.8, 10.7), 0.32, TXT, rot=(math.pi / 2, 0, 0), name='blbl')

# ------------------------------------------------ cidade + estrada + cinema (x = CX)
CX = 1000.0
box((CX, 0, -0.06), (600, 600, 0.1), mat('grass', hexc('55704a')), 'cground')
box((CX, 0, 0.0), (12, 600, 0.06), mat('road', hexc('3d4045')), 'road')
for y in range(-280, 281, 12): box((CX, y, 0.05), (0.4, 5, 0.04), YEL, 'dash')
HOUSE = [mat('h1', hexc('e9e2d3')), mat('h2', hexc('d7d0c0')), mat('h3', hexc('cfc6b4'))]
ROOF = [mat('r1', hexc('6b3a33')), mat('r2', hexc('3d4f63')), mat('r3', hexc('5a5a5f'))]
for k in range(70):
    x = CX + random.choice((-1, 1)) * random.uniform(14, 160); y = random.uniform(-250, 250)
    if abs(x - (CX + 40)) < 25 and abs(y - 40) < 20: continue
    w_, d_ = random.uniform(7, 10), random.uniform(6, 9)
    box((x, y, 1.6), (w_, d_, 3.2), random.choice(HOUSE), 'house')
    rf = cone((x, y, 4.1), max(w_, d_) * 0.72, 0.1, 1.8, random.choice(ROOF), verts=4, name='roof'); rf.rotation_euler = (0, 0, math.pi / 4)
CARC = [mat('c%d' % i, hexc(c)) for i, c in enumerate(('d23b2e', '1d3c8a', 'e9ecef', 'ffd23f', '2f8f5b', '7a5a3a'))]
CARS = []
for k in range(16):
    lane = 3.0 if k % 2 == 0 else -3.0
    c = join([box((CX + lane, 0, 0.75), (2.0, 4.4, 1.0), CARC[k % 6], 'cb'), box((CX + lane, -0.3, 1.5), (1.7, 2.2, 0.7), CARC[k % 6], 'ct')], 'car%d' % k)
    CARS.append((c, lane, -240 + k * 26))
CIN = (CX + 40, 40)
box((CIN[0], CIN[1], 5), (22, 14, 10), mat('cin', hexc('7a2f3a')), 'cinema')
box((CIN[0], CIN[1] - 7.6, 8.4), (16, 1.2, 2.4), mat('marq', hexc('f4e9c8')), 'marquee')
text('CINEMA', (CIN[0], CIN[1] - 8.25, 8.4), 1.7, mat('cintxt', hexc('b3202a')), rot=(math.pi / 2, 0, 0), name='cint')
box((CIN[0] - 6, CIN[1] - 7.1, 3.4), (3.2, 0.2, 4.4), mat('post', hexc('e0a030')), 'poster')
cone((CIN[0] - 6, CIN[1] - 7.25, 4.0), 1.0, 0.0, 1.6, mat('postt', hexc('2a2e35')), verts=3, name='postsym').rotation_euler = (math.pi / 2, 0, 0)
for k in range(12): box((CIN[0] - 7.5 + k * 1.36, CIN[1] - 8.3, 9.85), (0.4, 0.4, 0.4), WINL, 'bulb')

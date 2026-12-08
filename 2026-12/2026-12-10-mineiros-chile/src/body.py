# ============================================================ OS 33 MINEIROS DO CHILE
import random
from mathutils import Vector
random.seed(33)
s1, s2, s3, s4, s5, s6, s7, s8 = SC
FOL = T['follow']
TX = '/home/claude/min1/tex/'
def ease_io(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
_tm = {}
def tmat(name, img):
    if name in _tm: return _tm[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(TX + img); nt.nodes.active = t
    _tm[name] = m; return m
def sphere(loc, r, m, name='sph', sub=3):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=loc)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def cone(loc, r1, r2, depth, m, rot=(0, 0, 0), verts=24, name='cone'):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); return o
def part(objs, name):
    o = join(objs, name); c0 = o.location.copy()
    for v in o.data.vertices: v.co += c0
    o.location = (0, 0, 0); return o
def plane_uv(x0, x1, z0, z1, y, m, name, uscale=1.0, vscale=1.0):
    """plano vertical (normal -y) com UV 0..1."""
    me = bpy.data.meshes.new(name)
    me.from_pydata([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], [], [(0, 1, 2, 3)])
    me.uv_layers.new(); uv = me.uv_layers[0].data
    for i, (u, v) in enumerate([(0, 0), (uscale, 0), (uscale, vscale), (0, vscale)]): uv[i].uv = (u, v)
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o); me.materials.append(m); return o
def ground_uv(x0, x1, y0, y1, z, m, name, rep=8.0):
    me = bpy.data.meshes.new(name)
    me.from_pydata([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [], [(0, 1, 2, 3)])
    me.uv_layers.new(); uv = me.uv_layers[0].data
    for i, (u, v) in enumerate([(0, 0), (rep, 0), (rep, rep), (0, rep)]): uv[i].uv = (u, v)
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o); me.materials.append(m); return o

STRATA = tmat('strata', 'strata.jpg'); SAND = tmat('sand', 'sand.jpg'); ROCKT = tmat('rockt', 'rock_face.jpg')
NOTEM = tmat('note', 'note.png'); FLAGM = tmat('flag', 'flag.png')
ROCK = mat('rock', hexc('6b5546')); ROCKD = mat('rockd', hexc('3e332d')); TUN = mat('tun', hexc('1a1512'))
ROOM = mat('room', hexc('8a705c')); STEEL = mat('steel', hexc('8d949b')); DARK = mat('dark', hexc('22262c'))
YEL = mat('yel', hexc('e0b23a')); RED = mat('red', hexc('c23b2e')); WHITE = mat('white', hexc('eef1f4'))
TENT = [mat('t1', hexc('2f5d8a')), mat('t2', hexc('d9d2c3')), mat('t3', hexc('a5482f'))]
SKIN = mat('skin', hexc('b58a6a')); HAIR = mat('hair', hexc('1d1612')); SHOE = mat('shoe', hexc('1b1b1b'))
PANTS = mat('pants', hexc('2e3442')); HELM = mat('helm', hexc('e9c43a'))
COATS = [mat('c1', hexc('d86a2a')), mat('c2', hexc('3c4a5e')), mat('c3', hexc('5a4636')), mat('c4', hexc('4b4f56')), mat('c5', hexc('2f5d8a'))]

def man(loc, name, s=1.0, coat=None, sit=False, helmet=True):
    P = []; cm = coat or random.choice(COATS); lift = -0.42 if sit else 0.0
    P.append(cyl((0, 0, 1.0 * s + lift), 0.25 * s, 0.74 * s, cm, name='torso', bevel=0.05 * s))
    P.append(cyl((0, 0, 1.38 * s + lift), 0.09 * s, 0.1 * s, SKIN, name='neck'))
    P.append(sphere((0, 0, 1.55 * s + lift), 0.18 * s, SKIN, 'head', 3))
    if helmet:
        hm = sphere((0, 0, 1.64 * s + lift), 0.205 * s, HELM, 'helm', 3); hm.scale = (1, 1, 0.7); P.append(hm)
    else:
        hh = sphere((0, 0.02 * s, 1.6 * s + lift), 0.185 * s, HAIR, 'hair', 3); hh.scale = (1, 1, 0.75); P.append(hh)
    for sx in (-1, 1):
        P.append(cyl((sx * 0.31 * s, -0.04 * s, 0.98 * s + lift), 0.07 * s, 0.62 * s, cm, rot=(0.2, sx * 0.18, 0), name='arm'))
        if sit:
            P.append(cyl((sx * 0.12 * s, -0.25 * s, 0.22 * s), 0.1 * s, 0.5 * s, PANTS, rot=(math.pi / 2, 0, 0), name='thigh'))
        else:
            P.append(cyl((sx * 0.12 * s, 0, 0.34 * s), 0.095 * s, 0.62 * s, PANTS, name='leg'))
            P.append(box((sx * 0.12 * s, -0.05 * s, 0.04 * s), (0.14 * s, 0.26 * s, 0.08 * s), SHOE, 'shoe'))
    o = join(P, name)
    cx, cy, cz = o.location
    mnz = min(v.co.z for v in o.data.vertices) + cz
    for v in o.data.vertices: v.co.x += cx; v.co.y += cy; v.co.z += cz - mnz
    o.location = loc; return o

# ------------------------------------------------ bloco em corte (raio-X da montanha)
FY = -30.0                       # face do corte
ZB = -800.0
blk = box((0, 201, (ZB - 0.6) / 2), (900, 460, -ZB - 0.6), ROCK, 'block')
plane_uv(-450, 450, ZB, 0, FY - 0.02, STRATA, 'face', uscale=1.8, vscale=1.0)
# superfície (só atrás do corte)
ground_uv(-1500, 1500, FY, 2500, 0.0, SAND, 'ground', rep=3)
# morros ao fundo
for k in range(14):
    x = -1400 + k * 210 + random.uniform(-50, 50); y = random.uniform(900, 1800)
    c_ = sphere((x, y, 0), 1.0, mat('hill%d' % (k % 3), hexc(['b08a63', 'a07a58', 'c09a70'][k % 3])), 'hill', 3)
    c_.scale = (random.uniform(220, 380), random.uniform(160, 260), random.uniform(90, 200))

# rampa em zigue-zague (túneis) desenhada no corte
ZZ = []
x0, z0 = -90.0, 0.0
for k in range(10):
    x1 = 90.0 if k % 2 == 0 else -90.0; z1 = z0 - 69.0
    L = math.hypot(x1 - x0, z1 - z0); ang = math.atan2(z1 - z0, x1 - x0)
    t_ = box(((x0 + x1) / 2, FY - 0.15, (z0 + z1) / 2), (L + 5, 0.3, 5.0), TUN, 'tun')
    t_.rotation_euler = (0, -ang, 0); ZZ.append(t_)
    x0, z0 = x1, z1
ZR = -705.0                     # piso do refúgio
RX = 25.0
# refúgio aberto no corte (sala saliente)
room = [box((RX, FY - 3.5, ZR - 0.3), (16, 7, 0.6), ROOM, 'rf'), box((RX, FY - 3.5, ZR + 5.3), (16, 7, 0.6), ROCK, 'rc'),
        box((RX - 8.2, FY - 3.5, ZR + 2.5), (0.6, 7, 6.2), ROOM, 'rl'), box((RX + 8.2, FY - 3.5, ZR + 2.5), (0.6, 7, 6.2), ROOM, 'rr'),
        box((RX, FY - 0.2, ZR + 2.5), (16, 0.4, 6.2), ROOM, 'rb')]
ROOMO = part(room, 'room')
# mineiros no refúgio
MEN = []
spots = [(-5, -2.5, True), (-3.4, -4.4, True), (-1.5, -2.2, True), (0.4, -4.8, True), (2.2, -2.6, True), (4, -4.2, True), (5.6, -2.4, True),
         (-6, -5.2, False), (6.4, -5.4, False), (-0.6, -1.4, False), (3.2, -1.3, False), (-1.2, -5.6, True)]
for k, (dx, dy, sit) in enumerate(spots):
    m_ = man((RX + dx, FY + dy, ZR), 'm%d' % k, 0.95, coat=COATS[k % 5], sit=sit)
    m_.rotation_euler = (0, 0, math.atan2(dx, -(dy + 3.2)) + math.pi + random.uniform(-0.3, 0.3)); MEN.append(m_)
crate = box((RX + 0.8, FY - 3.4, ZR + 0.35), (1.0, 0.7, 0.7), mat('crate', hexc('7a5a3a')), 'crate', bevel=0.03)
CANS = [cyl((RX + 0.55 + 0.22 * k, FY - 3.5, ZR + 0.82), 0.09, 0.18, STEEL, verts=16, name='can') for k in range(3)]
# lanternas (pontos amarelos nos capacetes) já sugeridas pelo capacete amarelo

# sondas: rodas de perfuração na superfície e hastes descendo no corte
DR = []
for k, (x, zend) in enumerate([(-15, -735), (55, -725), (5, -740), (44, -712)]):
    rig = part([box((x, FY + 6, 7), (2.2, 2.2, 14), YEL, 'rig'), box((x, FY + 6, 0.6), (6, 6, 1.2), DARK, 'rigb')], 'rig%d' % k)
    rod = cyl((x, FY - 0.8, 0), 1.6, 1.0, STEEL, verts=12, name='rod%d' % k)
    for v in rod.data.vertices: v.co.z -= 0.5      # origem no topo
    DR.append((rod, zend))
WINX = RX + 1.5
wrig = part([box((WINX, FY + 6, 7), (2.4, 2.4, 14), RED, 'rigw'), box((WINX, FY + 6, 0.6), (6, 6, 1.2), DARK, 'rigwb')], 'rigwin')
WROD = cyl((WINX, FY - 0.8, 0), 1.2, 1.0, STEEL, verts=12, name='rodwin')
for v in WROD.data.vertices: v.co.z -= 0.5
# poço de resgate + cápsula Fênix
SHAFT = box((RX - 3, FY - 0.25, ZR / 2 + 3), (2.2, 0.3, -ZR - 6), TUN, 'shaft')
CAP = part([cyl((0, 0, 2.0), 0.6, 4.0, WHITE, verts=24, name='capb'), cyl((0, 0, 1.0), 0.62, 0.5, RED, verts=24, name='caps'),
            cyl((0, 0, 3.0), 0.62, 0.5, mat('capbl', hexc('1f3f8a')), verts=24, name='caps2'), cone((0, 0, 4.3), 0.6, 0.2, 0.6, STEEL, name='capt')], 'capsule')

# superfície: acampamento Esperança
for k in range(22):
    x = random.uniform(-120, 120); y = random.uniform(10, 140)
    if abs(x - RX) < 14 and y < 30: continue
    tm = TENT[k % 3]
    part([box((x, y, 1.2), (4, 5, 2.4), tm, 'tb'), cone((x, y, 3.2), 3.3, 0.2, 1.6, tm, verts=4, name='tr')], 'tent')
FLAGS = []
for k, (x, y) in enumerate([(RX - 8, -18), (RX + 10, -16), (RX - 22, 4), (RX + 26, 8), (-40, 30), (60, 40)]):
    y = max(y, FY + 4)
    cyl((x, y, 4), 0.08, 8, STEEL, verts=8, name='pole')
    plane_uv(x + 0.08, x + 2.6, 6.3, 7.9, y, FLAGM, 'flag%d' % k)
CROWD = []
for k in range(26):
    x = RX + random.uniform(-22, 22); y = FY + random.uniform(10, 34)
    m_ = man((x, y, 0), 'c%d' % k, 1.0, coat=random.choice(COATS), helmet=k % 3 == 0)
    m_.rotation_euler = (0, 0, math.atan2(x - RX, -(y - (FY + 3))) + math.pi); CROWD.append(m_)
# broca com bilhete (abertura e revelação)
BIT = part([cyl((0, 0, 0.9), 0.16, 1.8, STEEL, verts=16, name='bs'), cone((0, 0, -0.15), 0.22, 0.02, 0.3, DARK, verts=16, name='bc')], 'bit')
NOTEP = plane_uv(-0.32, 0.32, -0.22, 0.2, 0, NOTEM, 'notep')
NOTEP.parent = BIT; NOTEP.location = (0.0, -0.19, 1.0); NOTEP.rotation_euler = (0.05, 0, 0.08)
TIE = cyl((0, 0, 1.18), 0.175, 0.05, RED, verts=16, name='tie'); TIE.parent = BIT; TIE.location = (0, 0, 0)
HOLE = cyl((WINX, FY + 2.5, 0.05), 0.5, 0.12, TUN, verts=20, name='hole')
BITPOS = Vector((WINX, FY + 2.5, 0))

# túnel do desabamento (cenário separado)
TX0 = 3000.0
TUNNEL = [box((TX0, 0, -1.0), (6, 120, 2), ROCKD, 'tf'), box((TX0 - 3.6, 0, 2.5), (1.2, 120, 7), ROCKD, 'twl'),
          box((TX0 + 3.6, 0, 2.5), (1.2, 120, 7), ROCKD, 'twr'), box((TX0, 0, 6.2), (8.4, 120, 1.0), ROCKD, 'tc')]
for o in TUNNEL[1:]:
    pass
BOULD = []
for k in range(36):
    b = sphere((TX0 + random.uniform(-2.6, 2.6), 8 + random.uniform(-3, 5), 12 + k * 0.6), random.uniform(0.5, 1.4), ROCKD if k % 2 else ROCK, 'bd', 1)
    b.scale = (1.2, 1, 0.8); BOULD.append((b, b.location.copy(), random.uniform(0.0, 1.8)))
TEND = box((TX0, 55, 2.5), (8, 1, 8), ROCKD, 'tend')
LAMP = [sphere((TX0 + 2.9, -40 + 12 * k, 5.0), 0.22, YEL, 'lamp', 2) for k in range(7)]

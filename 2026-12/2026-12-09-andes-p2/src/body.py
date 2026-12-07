# ============================================================ TRAGÉDIA DOS ANDES · PARTE 2
import random, bmesh, sys
sys.path.insert(0, '/home/claude/and1')
from hfun import H, SZ
from mathutils import Vector
random.seed(1222)
s1, s2, s3, s4, s5, s6, s7, s8, s9, s10 = SC
FOL = T['follow']
TX = '/home/claude/and2/tex/'
def ease_io(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
_tm = {}
def tmat(name, img):
    if name in _tm: return _tm[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(TX + img); nt.nodes.active = t
    _tm[name] = m; return m
def cone(loc, r1, r2, depth, m, rot=(0, 0, 0), verts=24, name='cone'):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); return o
def sphere(loc, r, m, name='sph', sub=3):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=loc)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def empty(loc, name):
    e = bpy.data.objects.new(name, None); S.collection.objects.link(e); e.location = loc; return e
def link(src, loc, rot=0.0, s=1.0, name=None):
    o = bpy.data.objects.new(name or src.name + 'i', src.data); S.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (0, 0, rot); o.scale = (s, s, s) if not isinstance(s, tuple) else s; return o
def part(objs, name):
    o = join(objs, name); c0 = o.location.copy()
    for v in o.data.vertices: v.co += c0
    o.location = (0, 0, 0); return o

TERR = tmat('terr', 'terrain.jpg'); VAL = tmat('val', 'valley.jpg')
WHITE = mat('white', hexc('eef1f4')); GREY = mat('grey', hexc('9aa3ad')); DARK = mat('dark', hexc('22262c'))
BLUE = mat('blue', hexc('1f3f73')); GLASS = mat('glass', hexc('27313d')); PROP = mat('prop', hexc('15171a'))
SNOWM = mat('snowm', hexc('f4f7fb')); WATER = mat('water', hexc('6f8796')); FOAM = mat('foam', hexc('dfe8ee'))
SKIN = mat('skin', hexc('b58a6a')); HAIR = mat('hair', hexc('1d1612')); SHOE = mat('shoe', hexc('1b1b1b'))
PANTS = mat('pants', hexc('2e3442'))
COATS = [mat('c1', hexc('2d3a4f')), mat('c2', hexc('5a4636')), mat('c3', hexc('4b4f56')), mat('c4', hexc('6b2f2c')), mat('c5', hexc('3b4a3a'))]
BAG = [mat('b1', hexc('6b4a2e')), mat('b2', hexc('3c3f46')), mat('b3', hexc('7a2e2a')), mat('b4', hexc('2f4a6b'))]
HORSE = mat('horse', hexc('5a3b26')); MANE = mat('mane', hexc('221710')); PONCHO = mat('poncho', hexc('8c3b2a')); HAT = mat('hat', hexc('2a2520'))
HELI = mat('heli', hexc('d9692f')); HELI2 = mat('heli2', hexc('e9e4da')); SLEEP = mat('sleep', hexc('7d6a52'))
NOTE = mat('note', hexc('f3efe3'))

def man(loc, name, s=1.0, coat=None, pants=PANTS, hair=HAIR, sit=False, pack=False):
    """figura humanoide sem rosto; origem nos pés; frente para -y."""
    P = []; cm = coat or random.choice(COATS); lift = -0.42 if sit else 0.0
    P.append(cyl((0, 0, 1.0 * s + lift), 0.25 * s, 0.74 * s, cm, name='torso', bevel=0.05 * s))
    P.append(cyl((0, 0, 1.38 * s + lift), 0.09 * s, 0.1 * s, SKIN, name='neck'))
    P.append(sphere((0, 0, 1.55 * s + lift), 0.18 * s, SKIN, 'head', 3))
    hh = sphere((0, 0.02 * s, 1.6 * s + lift), 0.185 * s, hair, 'hair', 3); hh.scale = (1, 1, 0.75); P.append(hh)
    if pack:
        P.append(cyl((0, 0.3 * s, 1.05 * s), 0.17 * s, 0.75 * s, SLEEP, rot=(0, math.pi / 2, 0), name='roll'))
    for sx in (-1, 1):
        P.append(cyl((sx * 0.31 * s, -0.04 * s, 0.98 * s + lift), 0.07 * s, 0.62 * s, cm, rot=(0.2, sx * 0.18, 0), name='arm'))
        if sit:
            P.append(cyl((sx * 0.12 * s, -0.25 * s, 0.22 * s), 0.1 * s, 0.5 * s, pants, rot=(math.pi / 2, 0, 0), name='thigh'))
        else:
            P.append(cyl((sx * 0.12 * s, 0, 0.34 * s), 0.095 * s, 0.62 * s, pants, name='leg'))
            P.append(box((sx * 0.12 * s, -0.05 * s, 0.04 * s), (0.14 * s, 0.26 * s, 0.08 * s), SHOE, 'shoe'))
    o = join(P, name)
    cx, cy, cz = o.location
    mnz = min(v.co.z for v in o.data.vertices) + cz
    for v in o.data.vertices: v.co.x += cx; v.co.y += cy; v.co.z += cz - mnz
    o.location = loc; return o

# ------------------------------------------------ terreno (Andes) — o mesmo da parte 1
NG = 260
bpy.ops.mesh.primitive_grid_add(x_subdivisions=NG, y_subdivisions=NG, size=SZ, location=(0, 0, 0)); g = bpy.context.object; g.name = 'terrain'
for v in g.data.vertices: v.co.z = H(v.co.x, v.co.y)
uvl = g.data.uv_layers[0].data
for poly in g.data.polygons:
    for li in poly.loop_indices:
        co = g.data.vertices[g.data.loops[li].vertex_index].co
        uvl[li].uv = ((co.x + SZ / 2) / SZ, (co.y + SZ / 2) / SZ)
g.data.materials.append(TERR); bpy.ops.object.shade_smooth()
Z0 = H(0, 0)
def gz(x, y): return H(x, y)
rk = sphere((0, 0, -500), 1.0, DARK, 'rockb', 1); rk.scale = (1.4, 1.0, 0.6)
for k in range(90):
    x, y = random.uniform(-160, 160), random.uniform(-120, 260)
    if math.hypot(x, y) < 25: continue
    s_ = random.uniform(0.6, 3.5); link(rk, (x, y, gz(x, y) - 0.3 * s_), random.uniform(0, 6), s_)

# ------------------------------------------------ destroços na geleira
bpy.ops.mesh.primitive_cylinder_add(radius=1.3, depth=20, location=(0, 0, 0), rotation=(math.pi / 2, 0, 0), vertices=32, end_fill_type='NOTHING')
fu = bpy.context.object; fu.data.materials.append(WHITE); bpy.ops.object.shade_smooth()
P_ = [fu, cone((0, -11.6, 0), 1.3, 0.25, 3.2, WHITE, rot=(math.pi / 2, 0, 0), verts=32, name='nose'), box((0, -10.9, 0.55), (1.4, 0.9, 0.5), GLASS, 'cockpit')]
for sx in (-1, 1):
    P_.append(box((sx * 1.27, 0, 0.05), (0.06, 18.5, 0.16), BLUE, 'stripe'))
    for k in range(11): P_.append(box((sx * 1.29, -7.5 + k * 1.45, 0.45), (0.05, 0.45, 0.38), GLASS, 'win'))
WRECK = part(P_, 'wreck')
bags = []
for k in range(9):
    x = -0.9 + (k % 3) * 0.6; z = 0.25 + (k // 3) * 0.35
    bags.append(box((x, 10.2, z - 0.9), (0.55, 0.4, 0.32), BAG[k % 4], 'bag', bevel=0.03))
BAGS = part(bags, 'bags')
WR_REST = Vector((0, 0, Z0 + 0.9))
WE = empty(WR_REST, 'wreckE'); WRECK.parent = WE; BAGS.parent = WE
WE.rotation_euler = (math.atan((gz(0, 9) - gz(0, -9)) / 18.0), 0.06, 0.04)
# neve acumulada ao redor (resto da avalanche)
bpy.ops.mesh.primitive_grid_add(x_subdivisions=60, y_subdivisions=90, size=1, location=(0, 0, 0)); MOUND = bpy.context.object; MOUND.name = 'drift'
for v in MOUND.data.vertices:
    x = v.co.x * 34; y = v.co.y * 60
    bump = 2.6 * math.exp(-(x / 4.2) ** 2 - (y / 13.0) ** 4) + 0.9 * math.exp(-(x / 12) ** 2 - ((y - 8) / 20) ** 2)
    v.co = (x, y, gz(x, y) + bump - 0.45 - 1.9)
uvm = MOUND.data.uv_layers[0].data
for poly in MOUND.data.polygons:
    for li in poly.loop_indices:
        co = MOUND.data.vertices[MOUND.data.loops[li].vertex_index].co
        uvm[li].uv = ((co.x + SZ / 2) / SZ, (co.y + SZ / 2) / SZ)
MOUND.data.materials.append(TERR); bpy.ops.object.shade_smooth()

# grupo que fica (perto da fuselagem)
STAY = []
for k, (x, y) in enumerate([(3.0, -6.0), (3.6, -4.2), (-2.8, -5.0), (2.4, 2.0), (-3.1, 1.0), (3.2, -1.5)]):
    m_ = man((x, y, gz(x, y)), 'st%d' % k, 0.95, coat=COATS[k % 5]); m_.rotation_euler = (0, 0, random.uniform(0, 6.28)); STAY.append(m_)

# três expedicionários
NANDO = man((0, 0, 0), 'nando', 1.0, coat=COATS[1], pack=True)
ROB = man((0, 0, 0), 'rob', 1.0, coat=COATS[0], pack=True)
TIN = man((0, 0, 0), 'tin', 1.0, coat=COATS[2])

# rota de subida (oeste) até o cume
SUM = Vector((-441.4, 281.25, 0)); SUM.z = gz(SUM.x, SUM.y)
ROUTE = [Vector((-4, -14, 0)), Vector((-60, 10, 0)), Vector((-150, 60, 0)), Vector((-260, 140, 0)), Vector((-360, 220, 0)), Vector((SUM.x + 6, SUM.y - 4, 0))]
for p in ROUTE: p.z = gz(p.x, p.y)

# ------------------------------------------------ vale do rio (Chile) — cenário separado
VX, VY = 0.0, -4000.0
def vz(x, y):
    lx, ly = x - VX, y - VY
    fl = min(1.0, max(0.0, (abs(ly) - 8) / 40))
    z = 0.035 * abs(ly) ** 1.35 + (14 * math.sin(lx * 0.013) + 6 * math.sin(lx * 0.05 + ly * 0.03)) * fl
    z += 260 * math.exp(-((ly - 260) / 90) ** 2) * (0.7 + 0.3 * math.sin(lx * 0.01)) + 220 * math.exp(-((ly + 280) / 90) ** 2) * (0.7 + 0.3 * math.cos(lx * 0.012))
    return z
bpy.ops.mesh.primitive_grid_add(x_subdivisions=160, y_subdivisions=160, size=900, location=(VX, VY, 0)); vg = bpy.context.object; vg.name = 'valley'
for v in vg.data.vertices: v.co.z = vz(v.co.x + VX, v.co.y + VY)
uvv = vg.data.uv_layers[0].data
for poly in vg.data.polygons:
    for li in poly.loop_indices:
        co = vg.data.vertices[vg.data.loops[li].vertex_index].co
        uvv[li].uv = ((co.x + 450) / 900 * 6, (co.y + 450) / 900 * 6)
vg.data.materials.append(VAL); bpy.ops.object.shade_smooth()
# rio ao longo de x, um pouco acima do fundo
rpts = [(VX - 450 + k * 15, VY + 3 * math.sin(k * 0.4), 0.0) for k in range(61)]
riv = tube(rpts, 6.0, WATER, 'river'); riv.scale = (1, 1, 0.04); riv.location = (0, 0, vz(VX, VY) + 0.25)
FOAMS = []
for k in range(40):
    x = VX + random.uniform(-120, 120); y = VY + random.uniform(-4, 4)
    fo = sphere((x, y, vz(VX, VY) + 0.35), random.uniform(0.3, 0.9), FOAM, 'foam', 1); fo.scale = (2.5, 1, 0.2); FOAMS.append(fo)
vr = sphere((0, 0, -500), 1.0, DARK, 'vrock', 1); vr.scale = (1.3, 1, 0.7)
for k in range(160):
    x = VX + random.uniform(-200, 200); y = VY + random.uniform(-90, 90)
    if abs(y - VY) < 9: continue
    s_ = random.uniform(0.3, 2.2); link(vr, (x, y, vz(x, y) - 0.2 * s_), random.uniform(0, 6), s_)
bush = sphere((0, 0, -500), 1.0, mat('bushm', hexc('4a5a34')), 'bush', 2); bush.scale = (1, 1, 0.6)
for k in range(140):
    x = VX + random.uniform(-200, 200); y = VY + random.uniform(-70, 70)
    if abs(y - VY) < 10: continue
    link(bush, (x, y, vz(x, y) + 0.2), 0, random.uniform(0.5, 1.6))
# cavalo + tropeiro
def horse():
    P = [cyl((0, 0, 1.35), 0.42, 1.7, HORSE, rot=(math.pi / 2, 0, 0), name='hb'),
         cyl((0, -1.0, 1.85), 0.2, 0.9, HORSE, rot=(-0.7, 0, 0), name='hn'),
         cyl((0, -1.45, 2.05), 0.16, 0.6, HORSE, rot=(-1.9, 0, 0), name='hh'),
         box((0, -0.85, 2.0), (0.08, 0.6, 0.35), MANE, 'mane'),
         cyl((0, 0.95, 1.2), 0.06, 0.7, MANE, rot=(0.5, 0, 0), name='tail')]
    for x in (-0.22, 0.22):
        for y in (-0.62, 0.62): P.append(cyl((x, y, 0.55), 0.08, 1.1, HORSE, name='hl'))
    return part(P, 'horse')
HRS = horse()
RIDER = man((0, 0, 0), 'rider', 1.0, coat=PONCHO, sit=True)
hat = part([cyl((0, 0, 0), 0.36, 0.04, HAT, verts=24, name='brim'), cyl((0, 0, 0.12), 0.2, 0.22, HAT, verts=24, name='crown')], 'hat')
RIDE = empty((0, 0, 0), 'rideE')
HRS.parent = RIDE; RIDER.parent = RIDE; RIDER.location = (0, 0.05, 1.3); hat.parent = RIDE; hat.location = (0, 0.03, 2.62)
ROCKN = sphere((0, 0, -500), 0.14, DARK, 'rockn', 2)
# dois do lado leste do rio (lado norte da imagem: y < VY)
B1 = man((VX - 2.0, VY - 16.0, vz(VX - 2, VY - 16)), 'b1', 1.0, coat=COATS[1], pack=True)
B2 = man((VX - 4.5, VY - 17.0, vz(VX - 4.5, VY - 17.0)), 'b2', 1.0, coat=COATS[0], pack=True)

# helicópteros (UH-1 simplificado)
def heli(name, col):
    P = [sphere((0, 0, 0), 1.0, col, 'hbody', 3), cyl((0, 4.2, 0.35), 0.28, 6.0, col, rot=(math.pi / 2, 0, 0), name='boom'),
         box((0, 7.2, 1.0), (0.12, 0.9, 1.6), col, 'tfin'), box((0, -0.9, 0.25), (1.3, 0.8, 0.9), GLASS, 'glass'),
         cyl((0, 0, 1.35), 0.15, 0.5, DARK, name='mast')]
    P[0].scale = (1.3, 2.1, 1.2)
    for sx in (-1, 1): P.append(cyl((sx * 1.1, 0, -1.25), 0.06, 3.6, DARK, rot=(math.pi / 2, 0, 0), name='skid'))
    body = part(P, name)
    rot = part([box((0, 0, 1.62), (14.6, 0.35, 0.05), DARK, 'blade'), box((0, 0, 1.62), (0.35, 14.6, 0.05), DARK, 'blade2')], name + 'rot')
    e = empty((0, 0, -900), name + 'E'); body.parent = e; rot.parent = e
    return e, rot
H1, R1 = heli('h1', HELI); H2, R2 = heli('h2', HELI2)

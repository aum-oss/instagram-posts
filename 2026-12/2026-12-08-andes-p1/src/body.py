# ============================================================ TRAGÉDIA DOS ANDES · PARTE 1
import random, bmesh, sys
sys.path.insert(0, '/home/claude/and1')
from hfun import H, SZ
from mathutils import Vector
random.seed(1972)
s1, s2, s3, s4, s5, s6, s7, s8, s9 = SC
FOL = T['follow']
TX = '/home/claude/and1/tex/'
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

TERR = tmat('terr', 'terrain.jpg')
WHITE = mat('white', hexc('eef1f4')); GREY = mat('grey', hexc('9aa3ad')); DARK = mat('dark', hexc('22262c'))
BLUE = mat('blue', hexc('1f3f73')); GLASS = mat('glass', hexc('27313d')); PROP = mat('prop', hexc('15171a'))
SNOWM = mat('snowm', hexc('f4f7fb')); SNOWS = mat('snows', hexc('dfe7f0'))
SKIN = mat('skin', hexc('b58a6a')); HAIR = mat('hair', hexc('1d1612')); SHOE = mat('shoe', hexc('1b1b1b'))
PANTS = mat('pants', hexc('2e3442'))
COATS = [mat('c1', hexc('2d3a4f')), mat('c2', hexc('5a4636')), mat('c3', hexc('4b4f56')), mat('c4', hexc('6b2f2c')), mat('c5', hexc('3b4a3a'))]
BAG = [mat('b1', hexc('6b4a2e')), mat('b2', hexc('3c3f46')), mat('b3', hexc('7a2e2a')), mat('b4', hexc('2f4a6b'))]
RADIO = mat('radio', hexc('3a2a20')); DIAL = mat('dial', hexc('e8e1cf')); SAR = mat('sar', hexc('c9622f'))

def man(loc, name, s=1.0, coat=None, pants=PANTS, hair=HAIR, sit=False):
    """figura humanoide sem rosto; origem nos pés; frente para -y."""
    P = []; cm = coat or random.choice(COATS); lift = -0.42 if sit else 0.0
    P.append(cyl((0, 0, 1.0 * s + lift), 0.25 * s, 0.74 * s, cm, name='torso', bevel=0.05 * s))
    P.append(cyl((0, 0, 1.38 * s + lift), 0.09 * s, 0.1 * s, SKIN, name='neck'))
    P.append(sphere((0, 0, 1.55 * s + lift), 0.18 * s, SKIN, 'head', 3))
    hh = sphere((0, 0.02 * s, 1.6 * s + lift), 0.185 * s, hair, 'hair', 3); hh.scale = (1, 1, 0.75); P.append(hh)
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

# ------------------------------------------------ terreno (Andes)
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

# pedras escuras espalhadas perto da geleira
rk = sphere((0, 0, -500), 1.0, DARK, 'rockb', 1); rk.scale = (1.4, 1.0, 0.6)
for k in range(90):
    x, y = random.uniform(-160, 160), random.uniform(-120, 260)
    if math.hypot(x, y) < 25: continue
    s_ = random.uniform(0.6, 3.5); link(rk, (x, y, gz(x, y) - 0.3 * s_), random.uniform(0, 6), s_)

# ------------------------------------------------ avião (Fairchild FH-227, simplificado)
def plane(name, body=WHITE, scale=1.0, wings=True, open_rear=False):
    P = []
    bpy.ops.mesh.primitive_cylinder_add(radius=1.3, depth=20, location=(0, 0, 0), rotation=(math.pi / 2, 0, 0), vertices=32,
                                        end_fill_type='NOTHING' if open_rear else 'NGON')
    fu = bpy.context.object; fu.data.materials.append(body); bpy.ops.object.shade_smooth(); P.append(fu)
    P.append(cone((0, -11.6, 0), 1.3, 0.25, 3.2, body, rot=(math.pi / 2, 0, 0), verts=32, name='nose'))
    P.append(box((0, -10.9, 0.55), (1.4, 0.9, 0.5), GLASS, 'cockpit'))
    for sx in (-1, 1):
        P.append(box((sx * 1.27, 0, 0.05), (0.06, 18.5, 0.16), BLUE, 'stripe'))
        for k in range(11): P.append(box((sx * 1.29, -7.5 + k * 1.45, 0.45), (0.05, 0.45, 0.38), GLASS, 'win'))
    if wings:
        P.append(cone((0, 12.8, 0.25), 1.3, 0.35, 5.6, body, rot=(-math.pi / 2, 0, 0), verts=32, name='tailcone'))
        P.append(box((0, 14.2, 2.6), (0.25, 3.0, 4.2), body, 'fin'))
        P.append(box((0, 14.8, 1.2), (9.0, 1.9, 0.18), body, 'hstab'))
        P.append(box((0, -1.5, 1.45), (29.0, 2.7, 0.3), body, 'wing'))
        for sx in (-1, 1):
            P.append(cyl((sx * 4.6, -3.2, 1.0), 0.6, 4.2, GREY, rot=(math.pi / 2, 0, 0), verts=20, name='nac'))
            P.append(cyl((sx * 4.6, -5.4, 1.0), 1.9, 0.08, PROP, rot=(math.pi / 2, 0, 0), verts=24, name='prop'))
    o = part(P, name); o.scale = (scale, scale, scale); return o

PL = plane('plane')                       # voo
WRECK = plane('wreck', wings=False, open_rear=True)  # fuselagem sem asas e sem cauda
SARP = plane('sar', body=SAR, scale=0.55)          # avião de busca
WING = part([box((0, 0, 0), (13.0, 2.7, 0.3), WHITE, 'w1'), cyl((3.0, -1.7, -0.4), 0.6, 4.2, GREY, rot=(math.pi / 2, 0, 0), verts=20, name='n1')], 'wingpiece')
WING.location = (18, 140, gz(18, 140) + 0.2); WING.rotation_euler = (0.12, -0.25, 0.7)
TAILP = part([box((0, 0, 1.5), (0.25, 3.0, 4.2), WHITE, 't1'), box((0, 0.4, 0.2), (8.0, 1.9, 0.18), WHITE, 't2')], 'tailpiece')
TAILP.location = (-22, 175, gz(-22, 175)); TAILP.rotation_euler = (0.3, 0.2, 2.2)

# posição final dos destroços: eixo ao longo de y, nariz para baixo (-y), abertura para cima (+y)
WR_REST = Vector((0, 0, Z0 + 0.9))
WRECK.rotation_euler = (math.atan(0.10) * 0.8, 0.12, 0.04)

# malas fechando a abertura traseira (parede baixa)
bags = []
for k in range(9):
    x = -0.9 + (k % 3) * 0.6; z = 0.25 + (k // 3) * 0.35
    bags.append(box((x, 10.2, z - 0.9), (0.55, 0.4, 0.32), BAG[k % 4], 'bag', bevel=0.03))
BAGS = part(bags, 'bags')

# sobreviventes sentados dentro (pais da fuselagem)
INSIDE = []
for k in range(8):
    sx = -1 if k % 2 == 0 else 1
    y = -5.0 + (k // 2) * 2.4
    m_ = man((0, 0, 0), 'in%d' % k, 0.95, coat=COATS[k % 5], sit=True)
    m_.location = (sx * 0.62, y, -1.12); m_.rotation_euler = (0, 0, -sx * math.pi / 2 * 0.85)
    INSIDE.append(m_)
WE = empty(WR_REST, 'wreckE')
WRECK.parent = WE; WRECK.location = (0, 0, 0)
BAGS.parent = WE
for m_ in INSIDE: m_.parent = WE
WE.rotation_euler = (math.atan((gz(0, 9) - gz(0, -9)) / 18.0), 0.06, 0.04)

# rádio + figuras ao lado da fuselagem (cena 6)
RX = (2.6, -3.2); RZ = gz(*RX)
suit = box((RX[0], RX[1], RZ + 0.25), (0.8, 0.5, 0.5), BAG[0], 'suit', bevel=0.03)
RAD = part([box((RX[0], RX[1], RZ + 0.62), (0.34, 0.12, 0.22), RADIO, 'rb', bevel=0.02),
            cyl((RX[0] + 0.07, RX[1] - 0.065, RZ + 0.62), 0.065, 0.02, DIAL, rot=(math.pi / 2, 0, 0), verts=20, name='dial'),
            box((RX[0] - 0.08, RX[1] - 0.065, RZ + 0.62), (0.12, 0.02, 0.12), DARK, 'grill'),
            cyl((RX[0] - 0.12, RX[1], RZ + 0.95), 0.008, 0.6, GREY, rot=(0, 0.35, 0), verts=6, name='ant')], 'radio')
L1 = man((RX[0] + 0.9, RX[1] + 0.4, RZ), 'l1', 0.95, coat=COATS[0], sit=True); L1.rotation_euler = (0, 0, 2.2)
L2 = man((RX[0] - 0.9, RX[1] + 0.5, RZ), 'l2', 0.95, coat=COATS[3], sit=True); L2.rotation_euler = (0, 0, -2.3)
L3 = man((RX[0] + 0.2, RX[1] + 1.3, RZ), 'l3', 0.95, coat=COATS[2], sit=False); L3.rotation_euler = (0, 0, 3.0)

# dois que decidem partir (cena 8): olhando para oeste (-x)
D1 = man((-6.0, -20.0, gz(-6, -20)), 'd1', 1.0, coat=COATS[1]); D1.rotation_euler = (0, 0, -math.pi / 2)
D2 = man((-6.3, -21.6, gz(-6.3, -21.6)), 'd2', 1.0, coat=COATS[0]); D2.rotation_euler = (0, 0, -math.pi / 2 - 0.1)

# avalanche: monte de neve que cobre os destroços (a onda de pó é feita no Remotion)
bpy.ops.mesh.primitive_grid_add(x_subdivisions=60, y_subdivisions=90, size=1, location=(0, 0, 0)); MOUND = bpy.context.object; MOUND.name = 'drift'
for v in MOUND.data.vertices:
    x = v.co.x * 34; y = v.co.y * 60
    bump = 2.6 * math.exp(-(x / 4.2) ** 2 - (y / 13.0) ** 4) + 0.9 * math.exp(-(x / 12) ** 2 - ((y - 8) / 20) ** 2)
    v.co = (x, y, gz(x, y) + bump - 0.45)
uvm = MOUND.data.uv_layers[0].data
for poly in MOUND.data.polygons:
    for li in poly.loop_indices:
        co = MOUND.data.vertices[MOUND.data.loops[li].vertex_index].co
        uvm[li].uv = ((co.x + SZ / 2) / SZ, (co.y + SZ / 2) / SZ)
MOUND.data.materials.append(TERR); bpy.ops.object.shade_smooth()
# nuvens
cl = []
for k in range(140):
    a = random.uniform(-1100, 800); b = random.uniform(-700, 100); r = random.uniform(18, 45)
    cl.append(sphere((a, b, random.uniform(-14, 14)), r, SNOWM, 'cl', 2))
CLOUD = part(cl, 'clouds'); CLOUD.scale = (1, 1, 0.45); CLOUD.location = (0, 0, 640)

# spray de neve na derrapagem
SPR = []
for k in range(14):
    o = sphere((0, 0, -500), random.uniform(1.2, 3.0), SNOWM, 'spr', 2); SPR.append(o)

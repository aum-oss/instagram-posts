
# ============================================================ APOLLO 13
import random, bmesh
random.seed(13)
s1, s2, s3, s4, s5, s6, s7, s8, s9 = SC
def ease_io(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
SPACE = hexc('05070f'); CABIN = hexc('1c1e24'); SKY = hexc('8fc3e8')
SILVER = mat('silver', hexc('c9ced6')); SILVER2 = mat('silver2', hexc('9aa1ab')); DARK = mat('dark', hexc('2a2d33'))
GOLD = mat('gold', hexc('d9a441')); GOLD2 = mat('gold2', hexc('b8862f')); GREYM = mat('greym', hexc('8a8f96'))
WHITE = mat('white', hexc('f2f2ee')); VISOR = mat('visor', hexc('c98a1e')); RED = mat('red', hexc('d23b2e'))
EARTH = mat('earth', hexc('2f6fc0')); LAND = mat('land', hexc('4f9a4a')); CLOUD = mat('cloud', hexc('f4f6f8'))
MOONM = mat('moonm', hexc('a9a9a4')); CRATER = mat('crater', hexc('85857f')); STAR = mat('star', hexc('ffffff'))
FLASH = mat('flash', hexc('ffe8a0')); GASM = mat('gasm', hexc('e8eef5'))
WALL = mat('wall', hexc('6f747c')); WALL2 = mat('wall2', hexc('8a7a5a')); FLOORM = mat('floorm', hexc('3a3d44'))
LEDS = [mat('led%d' % i, hexc(c)) for i, c in enumerate(['41c46f', 'ffd23f', 'f2f0ea', '5fb0ff', 'e0281e'])]
CO2 = mat('co2', hexc('41c46f')); THERM = mat('therm', hexc('ffd23f')); FRAME = mat('frame', hexc('121214')); TXT = mat('txt', hexc('ffffff'))
CARD = mat('card', hexc('b08a5a')); BAG = mat('bag', hexc('a8d4f0')); TAPE = mat('tape', hexc('9a9ea6')); HOSE = mat('hose', hexc('4a4d55'))
CAN = mat('can', hexc('d8d8d0')); SEA = mat('sea', hexc('1f6fa8')); FOAM = mat('foam', hexc('e8f4fb')); CHUTE_A = mat('chA', hexc('f05a28')); CHUTE_B = mat('chB', hexc('f6f2ea'))

def cone(loc, r1, r2, depth, m, rot=(0, 0, 0), verts=48, name='cone'):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def sphere(loc, r, m, name='sph', sub=3):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=loc)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o

def astronaut(loc, name, s=1.0):
    """astronauta estilizado: traje branco, capacete com viseira dourada (sem rosto)."""
    x, y, z = loc; P = []
    P.append(cyl((x, y, z), 0.27 * s, 0.75 * s, WHITE, name='torso'))
    P.append(sphere((x, y, z + 0.6 * s), 0.24 * s, WHITE, 'helmet'))
    v = sphere((x, y - 0.1 * s, z + 0.62 * s), 0.19 * s, VISOR, 'visor'); v.scale = (1.0, 0.6, 0.85); P.append(v)
    P.append(box((x, y + 0.3 * s, z + 0.05 * s), (0.42 * s, 0.22 * s, 0.55 * s), WHITE, 'pack'))
    for sx in (-1, 1):
        a = cyl((x + sx * 0.36 * s, y, z + 0.05 * s), 0.09 * s, 0.62 * s, WHITE, name='arm'); a.rotation_euler = (0, sx * 0.35, 0); P.append(a)
        l = cyl((x + sx * 0.13 * s, y, z - 0.68 * s), 0.11 * s, 0.7 * s, WHITE, name='leg'); P.append(l)
        P.append(box((x + sx * 0.13 * s, y - 0.05 * s, z - 1.05 * s), (0.16 * s, 0.26 * s, 0.1 * s), GREYM, 'boot'))
    P.append(box((x, y - 0.28 * s, z + 0.12 * s), (0.22 * s, 0.04 * s, 0.16 * s), RED, 'patch'))
    return join(P, name)

# ------------------------------------------------ espaço + nave (origem)
earth = sphere((-55, 160, -18), 24, EARTH, 'earth', 4)
for k in range(8):
    th = random.uniform(0, 2 * math.pi); ph = random.uniform(-1.2, 1.2)
    d = Vector((math.cos(ph) * math.cos(th), math.cos(ph) * math.sin(th), math.sin(ph)))
    p = sphere((-55 + d.x * 23.6, 160 + d.y * 23.6, -18 + d.z * 23.6), random.uniform(6, 10) if k < 8 else random.uniform(4, 7), LAND if k < 8 else CLOUD, 'patch', 3)
    p.scale = (1, 1, 0.06 if k < 8 else 0.08); p.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
moon = sphere((70, 240, 22), 9, MOONM, 'moon', 4)
for k in range(10):
    th = random.uniform(2.5, 4.5); ph = random.uniform(-0.8, 0.8)
    d = Vector((math.cos(ph) * math.cos(th), math.cos(ph) * math.sin(th), math.sin(ph)))
    c_ = sphere((70 + d.x * 8.9, 240 + d.y * 8.9, 22 + d.z * 8.9), random.uniform(0.8, 1.8), CRATER, 'crat', 2); c_.scale = (1, 1, 0.2)
    c_.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
for k in range(160):
    th = random.uniform(0, 2 * math.pi); ph = random.uniform(-1.2, 1.4)
    d = Vector((math.cos(ph) * math.cos(th), math.cos(ph) * math.sin(th), math.sin(ph)))
    if d.y < -0.2: d.y = -d.y
    sphere(tuple(d * 420), random.uniform(0.4, 1.1), STAR, 'star', 1)
SHIP = []
SHIP.append(cyl((-2.6, 0, 0), 1.9, 4.6, SILVER, rot=(0, math.pi / 2, 0), verts=48, name='sm'))
for k in range(6):
    a = k * math.pi / 3
    SHIP.append(box((-2.6, 1.92 * math.cos(a), 1.92 * math.sin(a)), (4.5, 0.06, 0.06), SILVER2, 'seam'))
SHIP.append(cone((-5.55, 0, 0), 0.5, 1.25, 1.6, DARK, rot=(0, math.pi / 2, 0), name='bell'))
SHIP.append(cone((0.65, 0, 0), 1.9, 0.35, 2.0, SILVER, rot=(0, math.pi / 2, 0), name='cm'))
SHIP.append(cyl((1.85, 0, 0), 0.35, 0.5, SILVER2, rot=(0, math.pi / 2, 0), name='probe'))
for sy in (-1, 1):
    SHIP.append(box((-4.2, sy * 2.3, 0), (0.3, 0.9, 0.3), SILVER2, 'rcs'))
dish = cyl((-4.4, 0, -2.9), 0.7, 0.12, SILVER2, rot=(0.5, 0, 0), name='dish'); SHIP.append(dish)
SHIP.append(cyl((-4.4, 0, -2.2), 0.05, 1.2, SILVER2, name='mast'))
ship = join(SHIP, 'ship')
# painel que explode (setor -y do módulo de serviço)
bpy.ops.mesh.primitive_cylinder_add(radius=1.96, depth=4.4, location=(-2.6, 0, 0), rotation=(0, math.pi / 2, 0), vertices=48)
panel = bpy.context.object; panel.name = 'panel'
bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
bm = bmesh.new(); bm.from_mesh(panel.data)
bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y > -1.2 or abs(v.co.x) > 2.15], context='VERTS')
bm.to_mesh(panel.data); bm.free()
sd = panel.modifiers.new('sd', 'SOLIDIFY'); sd.thickness = 0.08; panel.data.materials.append(SILVER2)
hole = box((-2.6, -1.75, 0), (4.0, 0.2, 1.6), DARK, 'hole')
# módulo lunar acoplado (à frente do CM)
LM = []
LM.append(box((3.3, 0, 0), (1.6, 2.4, 2.4), GREYM, 'asc', bevel=0.05))
LM.append(box((2.45, -0.9, 0.6), (0.1, 0.5, 0.5), DARK, 'win'))
LM.append(box((5.0, 0, 0), (1.8, 3.2, 3.2), GOLD, 'desc', bevel=0.08))
for sy, sz in ((-1, -1), (-1, 1), (1, -1), (1, 1)):
    LM.append(tube([(5.4, sy * 1.5, sz * 1.5), (7.2, sy * 2.6, sz * 2.6)], 0.08, GOLD2, 'leg'))
    LM.append(cyl((7.3, sy * 2.7, sz * 2.7), 0.45, 0.12, GOLD2, rot=(0, math.pi / 2, 0), name='pad'))
lm = join(LM, 'lm')
gas = [sphere((-2.6, -2.0, 0), 1, GASM, 'gas', 2) for k in range(22)]
flash = sphere((-2.6, -2.2, 0), 1, FLASH, 'flash', 3)

# ------------------------------------------------ cabine em corte (x = CX)
CX = 200.0
def half_shell_cone(loc, r1, r2, depth, m, name):
    o = cone(loc, r1, r2, depth, m, rot=(0, math.pi / 2, 0), verts=64, name=name)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y < -0.05], context='VERTS')
    bm.to_mesh(o.data); bm.free()
    s_ = o.modifiers.new('sd', 'SOLIDIFY'); s_.thickness = 0.12
    return o
half_shell_cone((CX - 3.4, 0, 2.6), 2.6, 0.7, 3.0, WALL, 'cmshell')
for k in range(10):
    cyl((CX - 4.4 + (k % 5) * 0.35, 1.6, 2.2 + (k // 5) * 0.5), 0.07, 0.05, LEDS[k % 5], rot=(math.pi / 2, 0, 0), verts=10, name='cmled')
cyl((CX - 1.5, 0.3, 2.6), 0.55, 0.9, FLOORM, rot=(0, math.pi / 2, 0), name='tunnel')
LMX = CX + 1.8
box((LMX, 1.75, 2.6), (3.6, 0.15, 3.4), WALL2, 'lmback')
box((LMX, 0.0, 0.85), (3.6, 3.5, 0.15), FLOORM, 'lmfloor')
box((LMX, 0.0, 4.35), (3.6, 3.5, 0.15), WALL2, 'lmceil')
box((LMX + 1.85, 0.0, 2.6), (0.15, 3.5, 3.6), WALL2, 'lmside')
box((LMX - 1.85, 0.9, 2.6), (0.15, 1.8, 3.6), WALL2, 'lmside2')
leds = []
for k in range(24):
    m = mat('pl%d' % k, hexc(random.choice(['41c46f', 'ffd23f', 'f2f0ea', '5fb0ff', 'e0281e'])))
    leds.append(m)
    cyl((LMX - 1.2 + (k % 8) * 0.34, 1.66, 3.0 + (k // 8) * 0.34), 0.07, 0.05, m, rot=(math.pi / 2, 0, 0), verts=10, name='lmled')
box((LMX + 0.9, 1.66, 2.0), (1.0, 0.05, 0.6), FRAME, 'screen')
astros = [astronaut((CX - 3.6 + k * 0.6, 0.2, 2.5 + (k % 2) * 0.25), 'astro%d' % k, 0.8) for k in range(3)]
# canister redondo original do LM na parede
cyl((LMX - 1.2, 1.5, 1.6), 0.28, 0.35, CAN, rot=(math.pi / 2, 0, 0), name='lmcan')
# medidores (fora do corte, à direita)
GX = LMX + 2.6
for gx, lab, m in ((GX, 'CO₂', CO2), (GX + 1.1, '°C', THERM)):
    box((gx, 1.0, 2.6), (0.8, 0.4, 4.2), FRAME, 'gframe')
    text(lab if lab != 'CO₂' else 'CO2', (gx, 0.7, 5.15), 0.42, TXT, rot=(math.pi / 2, 0, 0), name='glab')
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0)); co2bar = bpy.context.object
for v in co2bar.data.vertices: v.co.z += 0.5
co2bar.location = (GX, 0.75, 0.6); co2bar.scale = (0.55, 0.3, 0.6); co2bar.data.materials.append(CO2)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0)); thbar = bpy.context.object
for v in thbar.data.vertices: v.co.z += 0.5
thbar.location = (GX + 1.1, 0.75, 0.6); thbar.scale = (0.55, 0.3, 3.0); thbar.data.materials.append(THERM)

# ------------------------------------------------ filtro quadrado x encaixe redondo (x = FX)
FX = 300.0
box((FX, 2.0, 2.5), (14, 0.3, 9), WALL, 'fwall')
bpy.ops.mesh.primitive_torus_add(major_radius=0.95, minor_radius=0.2, location=(FX + 2.2, 1.6, 2.5), rotation=(math.pi / 2, 0, 0))
port = bpy.context.object; port.data.materials.append(SILVER2)
cyl((FX + 2.2, 1.75, 2.5), 0.95, 0.1, FRAME, rot=(math.pi / 2, 0, 0), name='porthole')
cyl((FX + 2.2, 1.9, 2.5), 1.3, 0.2, SILVER, rot=(math.pi / 2, 0, 0), name='portbase')
CP = [box((0, 0, 0), (1.6, 1.6, 2.2), CAN, 'canbody', bevel=0.05)]
for k in range(5): CP.append(box((0, -0.82, -0.8 + k * 0.4), (1.3, 0.04, 0.12), SILVER2, 'grille'))
can = join(CP, 'square_can'); can.location = (FX - 3.0, 0.4, 2.5)
cards = [box((0, 0, 0), (1.9, 0.08, 2.5), CARD, 'card') for k in range(2)]
bag = box((0, 0, 0), (2.1, 2.1, 2.7), BAG, 'bag', bevel=0.25)
tapes = [box((0, 0, 0), (2.3, 2.3, 0.18), TAPE, 'tape') for k in range(3)]
hose = tube([(FX - 1.6, 0.4, 2.5), (FX - 0.3, 0.2, 2.1), (FX + 1.0, 0.6, 2.4), (FX + 2.0, 1.2, 2.5)], 0.22, HOSE, 'hose')
hose.data.bevel_factor_end = 0.0

# ------------------------------------------------ oceano (x = OX)
OX = 700.0
box((OX, 60, -0.1), (300, 300, 0.2), SEA, 'sea')
CAPS = [cone((0, 0, 0), 1.9, 0.35, 2.0, SILVER, name='cap'), cyl((0, 0, -1.05), 1.9, 0.15, DARK, name='heat')]
capsule = join(CAPS, 'capsule')
chutes = []
for k, (dx, dy) in enumerate(((-3.2, 0), (3.2, 0), (0, 2.6))):
    P = []
    bpy.ops.mesh.primitive_uv_sphere_add(radius=3.2, location=(dx, dy, 9), segments=24, ring_count=12)
    h = bpy.context.object; h.data.materials.append(CHUTE_A if k % 2 == 0 else CHUTE_B)
    bm = bmesh.new(); bm.from_mesh(h.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.6], context='VERTS'); bm.to_mesh(h.data); bm.free()
    s_ = h.modifiers.new('sd', 'SOLIDIFY'); s_.thickness = 0.08
    P.append(h)
    for a in range(6):
        ang = a * math.pi / 3
        P.append(tube([(dx + 3.0 * math.cos(ang), dy + 3.0 * math.sin(ang), 8.4), (0, 0, 1.0)], 0.02, WHITE, 'line'))
    chutes.append(P)
splash = []
for k in range(14):
    splash.append(sphere((OX, 0, 0), 0.4, FOAM, 'foam', 1))


# ============================================================ ANTÁRTIDA · ENDURANCE
import random, bmesh
random.seed(28)
SC10 = SC
s1, s2, s3, s4, s5, s6, s7, s8, s9, s10 = SC
def ease_io(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
POLAR = hexc('9fb4c8'); STORM = hexc('5d6b78'); DEEPW = hexc('050a14'); DUSK = hexc('7d93a8')
SEA = mat('sea', hexc('2e5f86')); ICE = mat('ice', hexc('eef4f8')); ICE2 = mat('ice2', hexc('cfe0ec')); ICE3 = mat('ice3', hexc('b8d0e2'))
HULL = mat('hull', hexc('3b3633')); DECK = mat('deck', hexc('a07a4e')); WOOD = mat('wood', hexc('6b4a2e')); SAIL = mat('sail', hexc('ece6d6'))
TRIM = mat('trim', hexc('c9a24a')); WHITEM = mat('whitem', hexc('f2f0ea'))
COAT = [mat('coat%d' % i, hexc(c)) for i, c in enumerate(['5a4a3a', '4a5a4a', '3d4656', '6a5440'])]
CAP = mat('cap', hexc('8c2f2a')); PANTS = mat('pants', hexc('2a2a2e')); BOOT = mat('boot', hexc('171717')); SKIN = mat('skin', hexc('b88f70'))
TENT = mat('tent', hexc('d9cfb6')); ROCKM = mat('rockm', hexc('3a3634')); SNOW = mat('snow', hexc('f4f7fa'))
WAVE = mat('wave', hexc('274a66')); BOAT = mat('boat', hexc('7a5a3a')); SEABED = mat('seabed', hexc('1a1e24'))
WRECK = mat('wreck', hexc('5a4836')); WRECKW = mat('wreckw', hexc('5b4a38')); TXTG = mat('txtg', hexc('d8b24a')); FLAKE = mat('flake', hexc('ffffff'))
STEAM = mat('steamc', hexc('3a3a3e'))

def man(loc, name, s=1.0, coat=None, arms_up=False, sit=False):
    """explorador sem rosto: casaco, gorro, cachecol; origem nos pés (ou no assento se sit)."""
    P = []; cm = coat or random.choice(COAT)
    lift = -0.42 if sit else 0.0
    P.append(cyl((0, 0, 1.0 * s + lift), 0.27 * s, 0.78 * s, cm, name='torso', bevel=0.05 * s))
    P.append(cyl((0, 0, 1.4 * s + lift), 0.2 * s, 0.1 * s, CAP, name='scarf'))
    P.append(sphere((0, 0, 1.57 * s + lift), 0.19 * s, SKIN, 'head', 3))
    c_ = sphere((0, 0.01 * s, 1.64 * s + lift), 0.2 * s, CAP, 'cap', 3); c_.scale = (1, 1, 0.72); P.append(c_)
    P.append(sphere((0, 0, 1.84 * s + lift), 0.06 * s, WHITEM, 'pompom', 2))
    for sx in (-1, 1):
        if arms_up:
            a = cyl((sx * 0.36 * s, 0, 1.4 * s + lift), 0.075 * s, 0.62 * s, cm, rot=(0, sx * 2.6, 0), name='arm')
        else:
            a = cyl((sx * 0.33 * s, -0.05 * s, 0.98 * s + lift), 0.075 * s, 0.62 * s, cm, rot=(0.25, sx * 0.2, 0), name='arm')
        P.append(a)
        P.append(sphere((sx * 0.37 * s, -0.12 * s, (0.7 if not arms_up else 1.72) * s + lift), 0.07 * s, BOOT, 'mitt', 2))
        if sit:
            P.append(cyl((sx * 0.13 * s, -0.25 * s, 0.22 * s), 0.1 * s, 0.5 * s, PANTS, rot=(math.pi / 2, 0, 0), name='thigh'))
            P.append(cyl((sx * 0.13 * s, -0.5 * s, 0.0), 0.095 * s, 0.4 * s, PANTS, name='shin'))
        else:
            P.append(cyl((sx * 0.13 * s, 0, 0.35 * s), 0.1 * s, 0.62 * s, PANTS, name='leg'))
            P.append(box((sx * 0.13 * s, -0.05 * s, 0.05 * s), (0.16 * s, 0.28 * s, 0.1 * s), BOOT, 'boot'))
    o = join(P, name)
    mnz = min(v.co.z for v in o.data.vertices) if not sit else -o.location.z
    cx, cy, cz = o.location
    for v in o.data.vertices: v.co.x += cx; v.co.y += cy; v.co.z += cz - (mnz + cz if not sit else 0)
    o.location = loc; return o
def cone(loc, r1, r2, depth, m, rot=(0, 0, 0), verts=48, name='cone'):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); return o
def sphere(loc, r, m, name='sph', sub=3):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=loc)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def heightfield(cx, cy, size, n, hf, m, name):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=n, y_subdivisions=n, size=size, location=(cx, cy, 0))
    o = bpy.context.object; o.name = name
    for v in o.data.vertices: v.co.z = hf(v.co.x + cx, v.co.y + cy)
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def floe(loc, r, m, name='floe'):
    o = cyl(loc, r, 0.35, m, verts=random.choice([6, 7, 8, 9]), name=name)
    o.rotation_euler = (0, 0, random.uniform(0, 6.28)); o.scale = (1, random.uniform(0.6, 1.0), 1)
    return o
def hull_mesh(L, W, H, m, name):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0)); o = bpy.context.object; o.name = name
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if abs(e.verts[0].co.x - e.verts[1].co.x) > 0.5], cuts=3)
    for v in bm.verts:
        x, y, z = v.co.x * L, v.co.y * W, v.co.z * H
        u = v.co.x + 0.5
        if u > 0.6: y *= max(0.08, 1 - ((u - 0.6) / 0.4) ** 1.6)
        if u < 0.08: y *= 0.85
        if z < 0: y *= 0.55
        v.co = (x, y, z)
    bm.to_mesh(o.data); bm.free(); o.data.materials.append(m); return o
def ship(loc, name, sails=True, wreck=False):
    P = []
    hm = WRECK if wreck else HULL
    P.append(hull_mesh(13, 3.4, 2.4, hm, 'hull'))
    P.append(box((-0.3, 0, 1.25), (11.8, 2.9, 0.12), WRECKW if wreck else DECK, 'deck'))
    P.append(box((-0.3, 0, 1.05), (12.4, 3.3, 0.12), WRECKW if wreck else TRIM, 'rail'))
    P.append(box((-4.2, 0, 1.8), (2.4, 2.0, 1.0), WRECKW if wreck else WOOD, 'cabin'))
    if not wreck: P.append(cyl((-1.6, 0, 2.4), 0.3, 2.2, HULL, name='funnel'))
    P.append(tube([(6.2, 0, 1.4), (9.2, 0, 2.6)], 0.12, WRECKW if wreck else WOOD, 'bowsprit'))
    masts = [(-3.0, 9.5), (0.6, 10.5), (4.0, 9.0)] if not wreck else [(0.6, 5.0), (4.0, 3.2)]
    for mx, mh in masts:
        P.append(cyl((mx, 0, 1.25 + mh / 2), 0.13, mh, WRECKW if wreck else WOOD, name='mast'))
        if not wreck:
            for k, hz in enumerate((0.55, 0.78)):
                P.append(cyl((mx, 0, 1.25 + mh * hz), 0.07, 3.6 - k * 0.8, WOOD, rot=(math.pi / 2, 0, 0), name='yard'))
                if sails:
                    sl = box((mx + 0.08, 0, 1.25 + mh * hz - 0.9), (0.08, 3.3 - k * 0.8, 1.7), SAIL, 'sail'); P.append(sl)
    o = join(P, name); c0 = o.location.copy()
    o.location = (loc[0] + c0.x, loc[1] + c0.y, loc[2] + c0.z)
    t = text('ENDURANCE', (0, 0, 0), 0.5, TXTG, rot=(math.pi / 2, 0, -math.pi / 2), name=name + '_name')
    bpy.context.view_layer.update()
    t.parent = o; t.location = (-6.55 - c0.x, -c0.y, 0.5 - c0.z)
    return o

# ------------------------------------------------ A: mar de gelo (origem)
sea = box((0, 40, -0.4), (400, 400, 0.2), SEA, 'sea')
end = ship((0, 0, 0.3), 'endurance')
floes = []
for k in range(70):
    a = random.uniform(0, 6.28); d = random.uniform(9, 60)
    floes.append(floe((math.cos(a) * d, math.sin(a) * d + 8, -0.2), random.uniform(1.5, 5), random.choice([ICE, ICE2, ICE3])))
icesheet = box((0, 30, -0.25), (400, 300, 0.3), ICE, 'icesheet')
crew = [man((random.uniform(5, 14), random.uniform(-8, -3), 0.03), 'crew%d' % k, 1.0) for k in range(14)]
tents = [cone((7 + k * 2.4, -1.5 + (k % 2) * 2.2, 0.55), 1.1, 0.05, 1.3, TENT, verts=4, name='tent') for k in range(5)]
crates = [box((5 + k * 1.1, -3.6, 0.05 + 0.3), (0.8, 0.7, 0.6), WOOD, 'crate') for k in range(4)]
boats3 = []
for k in range(3):
    bo = hull_mesh(5.5, 1.6, 0.9, BOAT, 'lifeboat%d' % k); bo.location = (12 + k * 3, -6 - k * 1.5, 0.05)
    boats3.append(bo)
island = cone((90, 70, -1), 22, 3, 16, ROCKM, verts=9, name='island'); island.scale = (1.3, 0.8, 1)
icap = cone((90, 70, 9.5), 6.5, 0.5, 6, SNOW, verts=9, name='icap'); icap.scale = (1.3, 0.8, 1)

# ------------------------------------------------ C: o bote nas ondas (x = WX)
WX = 300.0
bpy.ops.mesh.primitive_grid_add(x_subdivisions=120, y_subdivisions=120, size=160, location=(WX, 40, -0.5))
waves = bpy.context.object; waves.data.materials.append(WAVE)
wm = waves.modifiers.new('wave', 'WAVE'); wm.use_x = True; wm.use_y = False; wm.height = 2.2; wm.width = 7.0; wm.narrowness = 0.6; wm.speed = 0.18
wm.start_position_x = -60
caird = hull_mesh(7.0, 2.0, 1.1, BOAT, 'caird'); caird.location = (WX, 0, 0.8)
sail_c = box((0.4, 0, 2.2), (0.08, 1.6, 2.2), SAIL, 'csail'); mast_c = cyl((0.4, 0, 1.8), 0.08, 3.2, WOOD, name='cmast')
sail_c.location.x += WX; mast_c.location.x += WX
cmen = [man((WX - 2.4 + k * 0.95, (k % 2) * 0.4 - 0.2, 0.9), 'cman%d' % k, 0.8, sit=True) for k in range(6)]
for o in [sail_c, mast_c] + cmen:
    bpy.context.view_layer.update(); o.parent = caird; o.matrix_parent_inverse = caird.matrix_world.inverted()

# ------------------------------------------------ D: montanhas (x = MX)
MX = 500.0
PEAKS = [(-16, 34, 24, 13), (12, 44, 30, 16), (34, 28, 18, 11), (-34, 52, 22, 12), (2, 14, 9, 9), (-6, 4, 5, 7)]
def hmt(x, y):
    x -= MX; z = 0.0
    for dx, dy, hh, rr in PEAKS:
        z += hh * math.exp(-((x - dx) ** 2 + (y - dy) ** 2) / (2 * rr * rr))
    return z + 0.35 * math.sin(x * 0.7) * math.sin(y * 0.6)
mtn = heightfield(MX, 30, 160, 180, hmt, SNOW, 'mountains')
for k in range(26):
    x, y = MX + random.uniform(-40, 40), random.uniform(10, 70)
    if hmt(x, y) > 6:
        r_ = sphere((x, y, hmt(x, y) - 0.3), random.uniform(1.0, 2.5), ROCKM, 'outcrop', 1); r_.scale = (1.3, 1, 0.6)
TRAIL = [(MX - 14, -8), (MX - 9, -3), (MX - 4, 1), (MX - 1, 5), (MX + 2, 9), (MX + 5, 13), (MX + 8, 17)]
TRAIL = [(x, y, hmt(x, y)) for x, y in TRAIL]
walkers = [man(TRAIL[0], 'walker%d' % k, 1.0) for k in range(3)]
rope = None

# ------------------------------------------------ E: Ilha Elefante (x = EX)
EX = 700.0
box((EX, 40, -0.4), (190, 300, 0.2), SEA, 'sea2')
def hil(x, y):
    x -= EX
    beachz = 0.15
    cl = 16 * (1 / (1 + math.exp(-(y - 17) * 0.45))) * math.exp(-(x / 34) ** 2)
    edge = -1.2 * (1 / (1 + math.exp((y + 1) * 1.5)))
    return beachz + cl + edge + 0.15 * math.sin(x * 0.9) * math.cos(y * 0.7)
isl = heightfield(EX, 14, 90, 140, hil, ROCKM, 'elephant')
for k in range(30):
    x, y = EX + random.uniform(-30, 30), random.uniform(18, 34)
    sphere((x, y, hil(x, y) + 0.2), random.uniform(1.5, 3.0), SNOW, 'snowpatch', 1).scale = (1.4, 1, 0.35)
hut = []
for k in range(2):
    hb = hull_mesh(5.5, 1.6, 0.9, BOAT, 'hutboat'); hb.location = (EX - 3 + k * 5.6, 8, 1.15); hb.rotation_euler = (math.pi, 0, 0); hut.append(hb)
    box((EX - 3 + k * 5.6, 8, 0.4), (5.2, 1.6, 0.9), ROCKM, 'hutwall')
waiters = []
for k in range(22):
    x = EX - 9 + (k % 11) * 1.6 + random.uniform(-0.3, 0.3); y = 3.2 + (k // 11) * 1.6 + random.uniform(-0.3, 0.3)
    waiters.append(man((x, y, hil(x, y)), 'waiter%d' % k, 1.0))
flakes = []
for k in range(60):
    flakes.append(sphere((EX + random.uniform(-14, 14), random.uniform(-6, 10), 14), 0.07, FLAKE, 'flake', 1))
YP = [hull_mesh(9, 2.2, 1.8, HULL, 'yhull'), box((-1, 0, 1.3), (3, 1.6, 1.2), WHITEM, 'ybridge'),
      cyl((0.6, 0, 2.6), 0.35, 2.2, HULL, name='yfunnel'), cyl((-3, 0, 3.4), 0.08, 5, WOOD, name='ymast')]
yelcho = join(YP, 'yelcho'); yelcho.location = (EX + 70, -50, 0.6); yelcho.rotation_euler = (0, 0, math.radians(150))
rboat = hull_mesh(4.5, 1.5, 0.8, BOAT, 'rboat'); rboat.location = (EX + 18, -22, -0.1)

# ------------------------------------------------ G: fundo do mar (x = DX)
DX = 900.0
box((DX, 0, -0.1), (200, 200, 0.2), SEABED, 'seabed')
for k in range(40):
    r_ = sphere((DX + random.uniform(-40, 40), random.uniform(-30, 40), 0), random.uniform(0.3, 1.4), ROCKM, 'stone', 1); r_.scale = (1, 1, 0.4)
wreck = ship((DX, 0, 1.1), 'wreck', sails=False, wreck=True)
wreck.rotation_euler = (math.radians(4), math.radians(-3), math.radians(28))
for k in range(5):
    b_ = cyl((DX + random.uniform(-6, 6), random.uniform(-8, 8), 0.15), 0.07, random.uniform(1.5, 3), WRECKW, rot=(math.pi / 2, 0, random.uniform(0, 3)), name='debris')
silt = [sphere((DX + random.uniform(-20, 20), random.uniform(-20, 10), random.uniform(1, 18)), 0.05, FLAKE, 'silt', 1) for k in range(80)]

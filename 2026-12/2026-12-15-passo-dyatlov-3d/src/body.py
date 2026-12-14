# ============================================================ PASSO DYATLOV 1959
import random, bmesh
random.seed(1959)
s1, s2, s3, s4, s5, s6, s7, s8 = SC
FOL = T['follow']
K = 0.42                      # inclinação da encosta (~23°)
def zs(y): return K * y       # altura da superfície da encosta
def ease_io(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def sphere(loc, r, m, name='sph', sub=2):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=loc)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def cone(loc, r1, r2, depth, m, rot=(0, 0, 0), verts=24, name='cone', smooth=False):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name; o.data.materials.append(m)
    if smooth: bpy.ops.object.shade_smooth()
    return o
def person(loc, rotz, shirt, name='p'):
    x, y, z = loc
    parts = [cyl((x, y, z + 0.45), 0.14, 0.9, mat('pants', hexc('23262e')), verts=12, name='legs'),
             cyl((x, y, z + 1.2), 0.24, 0.65, shirt, verts=16, name='torso'),
             sphere((x, y, z + 1.68), 0.15, mat('hat', hexc('3a3f4a')), 'head', 1)]
    o = join(parts, name); o.rotation_euler = (0, 0, rotz); return o

NIGHT = hexc('0b1222'); DEEP = hexc('05080f'); DAWN = hexc('2a3550')
SNOW = mat('snow', hexc('a7bad3')); SECT = mat('sect', hexc('7d93b3')); CUTM = mat('cutm', hexc('a7bad3'))
TENT = mat('tent', hexc('c79a4e')); TENT2 = mat('tent2', hexc('6b5f3a')); SLIT = mat('slit', hexc('0a0a0a'))
SLAB = mat('slab', hexc('eef4fb')); PRINT = mat('print', hexc('26304a')); TREE = mat('tree', hexc('1f3a2e'))
MTN = mat('mtn', hexc('5a6f8c')); MTNS = mat('mtns', hexc('a9bad0')); PIN = mat('pin', hexc('e24c3a'))
FLAKE = mat('flake', hexc('dfe8f3')); SKI = mat('ski', hexc('8b5a2b'))
SHIRTS = [mat('s%d' % i, hexc(c)) for i, c in enumerate(('7a2e2e', '2e4f7a', '5a5a2e', '6a3f6a', '2e6a5a', '7a5a2e', '444c5a', '8a3a2a', '3a5a7a'))]

# ------------------------------------------------ encosta com o degrau cortado (perfil extrudado em x)
PROF = [(-420, zs(-420)), (-2.2, zs(-2.2)), (2.2, zs(-2.2)), (2.2, zs(2.2)), (260, zs(260)), (260, -260), (-420, -260)]
TZ = zs(-2.2)
SLAB_UP = (0, 4.8, zs(4.8) - 0.02)
def build_site(ox, XL, prof, tag):
    me = bpy.data.meshes.new('slope' + tag); ob = bpy.data.objects.new('slope' + tag, me); bpy.context.collection.objects.link(ob)
    bm = bmesh.new()
    L = [bm.verts.new((ox - XL, y, z)) for y, z in prof]; R = [bm.verts.new((ox + XL, y, z)) for y, z in prof]
    bm.faces.new(list(reversed(L))); bm.faces.new(R)
    n = len(prof)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((L[i], L[j], R[j], R[i]))
    bm.normal_update(); bm.to_mesh(me); bm.free()
    me.materials.append(SNOW); me.materials.append(SECT); me.materials.append(CUTM)
    for p in me.polygons:
        c = p.center
        if abs(p.normal.x) > 0.9: p.material_index = 1
        elif abs(c.y - 2.2) < 0.01 and abs(p.normal.z) < 0.1: p.material_index = 2
    # barraca
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0)); tent = bpy.context.object; tent.name = 'tent' + tag
    for v in tent.data.vertices:
        v.co.x *= 4.4; v.co.z = (v.co.z + 0.5) * 1.25
        if v.co.z > 0.5: v.co.y *= 0.05
        else: v.co.y *= 1.9
    tent.location = (ox, 0, TZ); tent.data.materials.append(TENT)
    for x in (-2.3, 2.3): cyl((ox + x, 0, TZ + 0.65), 0.04, 1.3, mat('pole', hexc('caa46a')), verts=8, name='pole')
    slit = box((ox + 0.6, -0.5, TZ + 0.62), (1.6, 0.06, 0.1), SLIT, 'slit' + tag); slit.rotation_euler = (-1.05, 0, 0)
    for k in range(6): cyl((ox - 3.2 - 0.25 * k, 1.2, TZ + 0.9), 0.03, 1.8, SKI, verts=6, name='skis')
    slab = box((0, 0, 0), (min(9.0, 2 * XL - 0.4), 5.0, 1.0), SLAB, 'slab' + tag)
    for v in slab.data.vertices: v.co.z += 0.5
    slab.rotation_euler = (math.atan(K), 0, 0)
    slab.location = (ox + SLAB_UP[0], SLAB_UP[1], SLAB_UP[2]); slab.scale = (1, 1, 0.08)
    return dict(ox=ox, tent=tent, slit=slit, slab=slab)
SITE = build_site(0.0, 70.0, PROF, 'm')
CX = 500.0     # corte didático (encosta estreita, para ver o perfil de lado)
CUTP = [(-30, zs(-30)), (-2.2, zs(-2.2)), (2.2, zs(-2.2)), (2.2, zs(2.2)), (20, zs(20)), (20, zs(-30) - 6), (-30, zs(-30) - 6)]
CUT = build_site(CX, 5.5, CUTP, 'c')
SITES = [SITE, CUT]
TENTO, SLITO, SLABO = SITE['tent'], SITE['slit'], SITE['slab']

# ------------------------------------------------ pegadas morro abaixo e floresta
PRINTS = []
for k in range(70):
    y = -4 - k * 3.4; x = 2.0 * math.sin(k * 0.21) + (0.5 if k % 2 else -0.5)
    o = box((x, y, zs(y) + 0.03), (0.5, 0.9, 0.06), PRINT, 'print'); o.rotation_euler = (math.atan(K), 0, 0)
    PRINTS.append(o)
for k in range(140):
    x = random.uniform(-65, 65); y = random.uniform(-400, -250)
    h = random.uniform(9, 16)
    cone((x, y, zs(y) + h / 2), h * 0.24, 0, h, TREE, verts=8, name='tree')
BIGTREE = cone((3, -248, zs(-248) + 11), 3.4, 0, 22, mat('cedar', hexc('284a38')), verts=10, name='cedar')

# ------------------------------------------------ 9 esquiadores (de costas / sem rosto)
GROUP = []
for k in range(9):
    GROUP.append(person((0, 0, 0), 0, SHIRTS[k], 'g%d' % k))

# ------------------------------------------------ neve sendo soprada (partículas)
FLAKES = [sphere((0, 0, -100), 0.055, FLAKE, 'flk', 1) for k in range(120)]

# ------------------------------------------------ montanhas (vista aérea) em MX
MX = 2000.0
box((MX, 0, -1), (3000, 3000, 2), mat('valley', hexc('2a3448')), 'valley')
random.seed(7)
for k in range(46):
    x = MX + random.uniform(-700, 700); y = random.uniform(-500, 900)
    if abs(x - MX) < 60 and abs(y) < 60: continue
    h = random.uniform(120, 300)
    cone((x, y, h / 2), h * random.uniform(1.1, 1.6), 0, h, MTN, verts=7, name='mtn')
    cone((x, y, h * 0.86), h * 0.2, 0, h * 0.28, MTNS, verts=7, name='mtncap')
cone((MX, 0, 120), 260, 0, 240, MTN, verts=9, name='deadmtn')
cone((MX, 0, 214), 52, 0, 52, MTNS, verts=9, name='deadcap')
PINO = join([sphere((MX - 70, -150, 175), 9, PIN, 'pinball'), cone((MX - 70, -150, 160), 5, 0, 22, PIN, rot=(math.pi, 0, 0), verts=12, name='pintip')], 'pin')

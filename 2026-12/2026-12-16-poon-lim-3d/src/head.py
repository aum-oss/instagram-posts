"""Cena 3D de Fukushima (Blender/bpy, motor Workbench). Uso:
python3 scene.py preview t1,t2,...   -> PNGs de quadros soltos em prev/
python3 scene.py render START END    -> frames em frames/ (índices de quadro)
"""
import bpy, math, json, sys, os
from mathutils import Vector

FPS = 30
T = json.load(open('/home/claude/poon3d/timing.json'))
WD = json.load(open('/home/claude/poon3d/words.json'))
def wt(scene, word, k=0):
    """tempo de início da k-ésima ocorrência de uma palavra na cena (1-based)."""
    hits = [s for w, s, e in WD[scene - 1] if w.strip('.,:?!').lower() == word.lower()]
    return hits[k]
SC = [s for s, d in T['scenes']]
TOTAL = T['total']
def F(t): return t * FPS + 1

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.fps = FPS
S.frame_start = 1; S.frame_end = int(math.ceil(TOTAL * FPS))
S.render.engine = 'BLENDER_WORKBENCH'
S.render.resolution_x, S.render.resolution_y = 1080, 1920
S.display.render_aa = '16'
sh = S.display.shading
sh.light = 'STUDIO'; sh.color_type = 'MATERIAL'; sh.use_world_space_lighting = True; sh.studiolight_rotate_z = 0.8
sh.show_shadows = True; sh.shadow_intensity = 0.45
sh.show_cavity = True; sh.cavity_type = 'BOTH'
sh.cavity_ridge_factor = 0.6; sh.cavity_valley_factor = 1.0
sh.curvature_ridge_factor = 0.5; sh.curvature_valley_factor = 0.7
sh.show_object_outline = True; sh.object_outline_color = (0.05, 0.04, 0.04)
S.display.light_direction = (-0.35, -0.45, 0.82)
S.display.shadow_shift = 0.08
w = bpy.data.worlds.new('w'); S.world = w; w.color = (0.93, 0.88, 0.80)
S.render.image_settings.file_format = 'PNG'
S.view_settings.view_transform = 'Standard'
S.view_settings.exposure = 0.55
S.display.render_aa = 'FXAA'

FONT = bpy.data.fonts.load('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf')

_m = {}
def mat(name, rgb, unique=False):
    if not unique and name in _m: return _m[name]
    m = bpy.data.materials.new(name); m.diffuse_color = (*rgb, 1)
    _m[name] = m; return m

def hexc(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)

def box(loc, size, m, name='box', bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 3
    o.data.materials.append(m); return o

def cyl(loc, r, depth, m, rot=(0, 0, 0), verts=32, name='cyl', bevel=0.0):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name
    if bevel:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 2
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o

def text(body, loc, size, m, rot=(0, 0, 0), name='txt', extrude=0.004):
    cu = bpy.data.curves.new(name, 'FONT'); cu.body = body; cu.font = FONT
    cu.size = size; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = extrude
    o = bpy.data.objects.new(name, cu); S.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot; o.data.materials.append(m); return o

def tube(pts, r, m, name='tube'):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'
    sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
    for p, c in zip(sp.points, pts): p.co = (*c, 1)
    cu.bevel_depth = r; cu.bevel_resolution = 4; cu.use_fill_caps = True
    cu.bevel_factor_mapping_end = 'SPLINE'
    o = bpy.data.objects.new(name, cu); S.collection.objects.link(o); o.data.materials.append(m)
    return o

def join(objs, name):
    bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.convert(target='MESH')
    bpy.ops.object.join()
    o = bpy.context.object; o.name = name
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    bpy.ops.object.origin_set(type='ORIGIN_GEOMETRY', center='BOUNDS')
    return o


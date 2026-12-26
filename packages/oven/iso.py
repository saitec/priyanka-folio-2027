"""The model shop: see-through plastic rooms and machines, ray traced from an isometric camera.

One camera for everything, and no perspective, so a piece that slides along any axis on the page still looks right:
the page only has to move its picture. Units are metres of the model. x runs down to the right, y up to the right, z up."""
import math, os, pathlib, tempfile, time, json, sys
import bpy, bmesh, mathutils
import numpy as np
from PIL import Image
import shop
from shop import COL, plastic, mat
V = mathutils.Vector
COL.update(jade=(.03, .42, .20), wine=(.62, .012, .10), honey=(.98, .47, .02), port=(.42, .020, .045), roof=(.98, .20, .01), amber=(.96, .36, .035), smoke=(.62, .25, .09), sky=(.05, .42, .85), grape=(.20, .03, .66), rose=(.90, .10, .30), mint=(.10, .62, .42), ice=(.42, .60, .74), tang=(.98, .20, .01), lemon=(.98, .72, .02), sun=(.98, .56, .025))
EL = math.asin(1 / math.sqrt(3)); R = mathutils.Matrix.Rotation(math.radians(45), 3, 'Z') @ mathutils.Matrix.Rotation(math.pi / 2 - EL, 3, 'X')
RIGHT, UP, OUT_ = R @ V((1, 0, 0)), R @ V((0, 1, 0)), R @ V((0, 0, 1))
def at(p): p = V(p); return p.dot(RIGHT), p.dot(UP)   # where a point lands on the picture
lin = lambda v: np.where(v <= .04045, v / 12.92, ((np.maximum(v, 0) + .055) / 1.055) ** 2.4)
srgb = lambda v: np.where(v <= .0031308, v * 12.92, 1.055 * np.maximum(v, 1e-9) ** (1 / 2.4) - .055)

def stage(box, px, samples, back=None, night=False):
    """box: x0, y0, x1, y1 on the picture, in metres. back: 0 black or 1 white behind everything"""
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0
    sc = shop.reset(w * 100, h * 100, samples, px / 100); sc.cycles.adaptive_threshold = .03
    cam = sc.camera; c = RIGHT * ((x0 + x1) / 2) + UP * ((y0 + y1) / 2); cam.data.ortho_scale = max(w, h); cam.location = c + OUT_ * 60; cam.rotation_euler = R.to_euler(); cam.data.clip_end = 200
    for o in list(sc.objects):
        if o.type == 'LIGHT': bpy.data.objects.remove(o)
    n = sc.world.node_tree; d = next(q for q in n.nodes if q.type == 'VECT_MATH'); d.inputs[1].default_value = R @ V((-.42, .74, .52))
    n.nodes['Background'].inputs[1].default_value = .42
    ramp = next(q for q in n.nodes if q.type == 'VALTORGB')   # a brighter room than the flat tools had, so a rounded rim never goes black
    for e in ramp.color_ramp.elements: k = max(e.color[0], .46 + .3 * e.position); e.color = (k, k, k * 1.02, 1)
    if not night:   # what you see bent through a rim is a bright room, so edges glow with their colour and never go black
        q = n.nodes; a = q.new('ShaderNodeLightPath'); m = q.new('ShaderNodeMixShader'); w = q.new('ShaderNodeBackground'); w.inputs[0].default_value = (1, 1, 1, 1); w.inputs[1].default_value = 1.0
        b = q.new('ShaderNodeMath'); b.operation = 'GREATER_THAN'; b.inputs[1].default_value = 1.5; n.links.new(a.outputs['Ray Depth'], b.inputs[0]); c = q.new('ShaderNodeMath'); c.operation = 'MAXIMUM'; n.links.new(a.outputs['Is Transmission Ray'], c.inputs[0]); g = q.new('ShaderNodeMath'); g.operation = 'MULTIPLY'; n.links.new(a.outputs['Is Glossy Ray'], g.inputs[0]); n.links.new(b.outputs[0], g.inputs[1]); n.links.new(g.outputs[0], c.inputs[1]); n.links.new(c.outputs[0], m.inputs[0]); n.links.new(q['Background'].outputs[0], m.inputs[1]); n.links.new(w.outputs[0], m.inputs[2]); n.links.new(m.outputs[0], q['World Output'].inputs[0])
    def card(p, size, power, col=(1, 1, 1), sy=None, mirror=False, diffuse=True):
        l = bpy.data.lights.new('l', 'AREA'); l.shape = 'RECTANGLE'; l.size = size; l.size_y = sy or size; l.energy = power; l.color = col
        o = bpy.data.objects.new('l', l); sc.collection.objects.link(o); o.location = R @ V(p); o.rotation_euler = (-(R @ V(p))).to_track_quat('-Z', 'Y').to_euler(); o.visible_diffuse = diffuse
    if night: n.links.clear(); b = n.nodes['Background']; b.inputs[1].default_value = .0; n.links.new(b.outputs[0], n.nodes['World Output'].inputs[0])
    else:
        card((-6, 13, 8), 4.5, 1900, (1, .975, .94)); card((11, 2, 9), 5, 330, (.90, .95, 1))
        card((-8, 9, 7), 2.2, 1500, (1, 1, 1), 9, True, False); card((9, -7, 6), .7, 260, (1, 1, 1), 9, True, False)
    if back is not None:
        m = bpy.data.materials.new('back'); m.use_nodes = True; q = m.node_tree; e = q.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (back, back, back, 1); q.links.new(e.outputs[0], q.nodes['Material Output'].inputs['Surface'])
        s = 90; o = shop.obj('back', [tuple(-OUT_ * 70 + RIGHT * a * s + UP * b * s) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(0, 1, 2, 3)], m); o.visible_diffuse = o.visible_shadow = o.visible_glossy = False
    return sc
def picture():
    f = tempfile.mktemp('.png'); shop.shoot(f); a = np.asarray(Image.open(f)).astype(float); pathlib.Path(f).unlink(); return a[..., :3] / (65535 if a.max() > 255 else 255)
def bounds(build):
    """How much room the thing takes on the picture"""
    shop.reset(100, 100); build(); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); P = []
    for o in bpy.context.scene.objects:
        if o.type in ('MESH', 'CURVE') and not o.hide_render:
            e = o.evaluated_get(dg); me = e.to_mesh(); P += [at(o.matrix_world @ v.co) for v in me.vertices]; e.to_mesh_clear()
    P = np.array(P); return P[:, 0].min(), P[:, 1].min(), P[:, 0].max(), P[:, 1].max()
def write(path, ink, a, q=86):
    rgb = np.where(a[..., None] > 0, ink / np.maximum(a, 1e-4)[..., None], 0); Image.fromarray((np.clip(np.dstack([rgb, a]), 0, 1) * 255 + .5).astype('uint8'), 'RGBA').save(path, quality=q, method=6, alpha_quality=88)
def bake(out, name, build, px=130, samples=40, shade=0, glow=False, body=True):
    """body: the thing. shade: its coloured shadow on the floor at that height. glow: its own lamps, with the room dark"""
    t = time.time(); x0, y0, x1, y1 = bounds(build); p = .12; b = [x0 - p, y0 - p, x1 + p, y1 + p]; info = {}
    def ready(b): w, h = b[2] - b[0], b[3] - b[1]; info.update(x=round((b[0] + b[2]) / 2, 4), y=round((b[1] + b[3]) / 2, 4), w=round(w, 4), h=round(h, 4)); return b
    ready(b)
    if body:
        P = []
        for k in (1, 0): stage(b, px, samples, k); build(); P.append(picture())
        a = np.clip((1 - (P[0] - P[1]).min(2) - .012) / .988, 0, 1); ink = np.clip(P[0] - (1 - a)[..., None], 0, None); a = np.clip(np.maximum(a, ink.max(2)), 0, 1); a[a < .01] = 0; write(out / f'{name}.webp', ink, a)
    if shade is not False:
        m = .9; s = [x0 - m * .7, y0 - m * 1.3, x1 + max(m * 2, .6 * (y1 - y0)), y1 + m]; F = []
        for thing in (0, 1):
            stage(s, px * .5, samples + 20, None); g = 40; shop.obj('floor', [(-g, -g, shade), (g, -g, shade), (g, g, shade), (-g, g, shade)], [(0, 1, 2, 3)], mat('floor', Base_Color=(.8, .8, .8), Roughness=1., Specular_IOR_Level=0.))
            if thing:
                build()
                for o in bpy.context.scene.objects:
                    if o.type in ('MESH', 'CURVE') and o.name != 'floor': o.visible_camera = False
            F.append(lin(picture()))
        r = srgb(np.clip(F[1] / np.maximum(F[0], 1e-3), 0, 1)); a = np.clip((1 - r.min(2) - .02) / .98, 0, 1); H, W = a.shape; yy, xx = np.mgrid[0:H, 0:W]; k = np.clip(np.minimum.reduce([xx, yy, W - 1 - xx, H - 1 - yy]) / (px * .22), 0, 1); a = a * k * k * (3 - 2 * k)
        ink = np.clip(r - (1 - np.clip(1 - r.min(2), 0, 1))[..., None], 0, 1); ink = ink * (a / np.maximum(1 - r.min(2), 1e-3))[..., None]; write(out / f'{name}-shade.webp', ink, a, 80)
        info['shade'] = [round((s[0] + s[2]) / 2, 4), round((s[1] + s[3]) / 2, 4), round(s[2] - s[0], 4), round(s[3] - s[1], 4)]
    if glow:
        shop.LIT[0] = True; stage(b, px * .8, samples + 60, None, True); build(); shop.LIT[0] = False; c = lin(picture()) * 1.7; c = c / (1 + .3 * c.max(2, keepdims=True)) * 1.25; ink = np.clip(srgb(np.clip(c, 0, 1)) - .015, 0, 1); write(out / f'{name}-glow.webp', ink, ink.max(2), 82); info['glow'] = 1
    print(f'{name}: {time.time() - t:.0f} s', flush=True); return info

# ------------------------------------------------------------ materials
DEEP = dict(port=.1, roof=.86, amber=.7, smoke=.16)   # plastics that stay dark even where they are thin
def plastic(col, depth=.5):
    """Tinted where the light crosses its skin more than by how far it travels, so a long rim stays bright"""
    if col == 'clear': return shop.plastic(col, depth * 5)
    m = shop.plastic(col, depth * 6); pk = max(COL[col]) / DEEP.get(col, 1); k = .40 * (.5 / depth) ** .5
    for q in m.node_tree.nodes:
        if q.type == 'VALTORGB': q.color_ramp.elements[0].color = (*[max(v / pk, .012) ** k for v in COL[col]], 1); q.color_ramp.elements[1].color = (*[max(v / pk, .012) ** (k * 1.45) * .92 for v in COL[col]], 1)
    t = m.node_tree; n = t.nodes   # past the second bounce the skin stops tinting: light that zigzags along a rim would otherwise be dyed until it is black
    sig = [-math.log(max(v / max(COL[col]), .004)) / (depth * 4.8) for v in COL[col]]; s = max(sig); ab = next(q for q in n if q.type == 'VOLUME_ABSORPTION'); ab.inputs['Color'].default_value = (*[1 - v / s for v in sig], 1)   # its own colour is never absorbed, however far the light goes
    for q in n:
        if q.type == 'MATH' and q.operation == 'MULTIPLY_ADD': first = not q.inputs[2].is_linked; q.inputs[1].default_value = -(.95 if first else .62) * s; q.inputs[2].default_value = s
    r = next(q for q in n if q.type == 'VALTORGB'); g = next(q for q in n if q.type == 'BSDF_PRINCIPLED'); lp = n.new('ShaderNodeLightPath'); c = n.new('ShaderNodeMath'); c.operation = 'GREATER_THAN'; c.inputs[1].default_value = 1.5; x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'
    t.links.new(lp.outputs['Ray Depth'], c.inputs[0]); t.links.new(c.outputs[0], x.inputs['Factor']); a, b = [q for q in x.inputs if q.type == 'RGBA']; t.links.new(r.outputs[0], a); b.default_value = (1, 1, 1, 1); t.links.new([q for q in x.outputs if q.type == 'RGBA'][0], g.inputs['Base Color'])
    # by day the plastic holds a little light of its own, seen only by the camera and only where a wall is steep: a rim is a deep colour, never a black line
    if not shop.LIT[0]:
        e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = (*[max(v / pk, .05) ** .7 for v in COL[col]], 1); h = n.new('ShaderNodeAddShader'); f = n.new('ShaderNodeMath'); f.operation = 'MULTIPLY'; f.inputs[1].default_value = .09 if col in ('amber', 'smoke') else .12 if depth == .45 else .26
        to = g.outputs[0].links[0].to_socket; t.links.new(lp.outputs['Is Transmission Ray'], f.inputs[0]); t.links.new(f.outputs[0], e.inputs[1]); t.links.new(g.outputs[0], h.inputs[0]); t.links.new(e.outputs[0], h.inputs[1]); t.links.new(h.outputs[0], to)
    return m
def candy(col, rough=.22): return mat('candy ' + str(col), Base_Color=COL[col] if isinstance(col, str) else col, Roughness=rough, Coat_Weight=.6, Coat_Roughness=.06)
def cream(): return mat('cream', Base_Color=(.86, .84, .80), Roughness=.32, Coat_Weight=.3, Coat_Roughness=.1)
def cloth(c): return mat('cloth', Base_Color=c, Roughness=.75, Sheen_Weight=.5)
def wood(c=(.52, .27, .11)): return mat('wood', Base_Color=c, Roughness=.42, Coat_Weight=.3, Coat_Roughness=.15)
steel, gold, black = shop.steel, shop.gold, shop.black
def bulb(p=26, c=(1, .66, .30)):
    """Lights the room hard, but looks warm and not burnt out itself"""
    m = shop.lamp(p, c, (.98, .90, .72))
    if shop.LIT[0]: n = m.node_tree; e = n.nodes['Emission']; l = n.nodes.new('ShaderNodeLightPath'); q = n.nodes.new('ShaderNodeMath'); q.operation = 'MULTIPLY_ADD'; q.inputs[1].default_value = 1.1 - p; q.inputs[2].default_value = p; n.links.new(l.outputs['Is Camera Ray'], q.inputs[0]); n.links.new(q.outputs[0], e.inputs[1])
    return m
def clear(): return plastic('clear', .9)

# ------------------------------------------------------------ shapes
def soft(o, r, seg=5):
    b = o.modifiers.new('soft', 'BEVEL'); b.width = r; b.segments = seg; b.limit_method = 'ANGLE'; b.harden_normals = False; o.data.shade_smooth(); return o
def slab(x0, y0, z0, x1, y1, z1, m, r=.05, seg=5):
    v = [(x, y, z) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]; o = shop.obj('slab', v, [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m); return soft(o, min(r, (x1 - x0) * .49, (y1 - y0) * .49, (z1 - z0) * .49), seg)
def block(cx, cy, z, w, d, h, m, r=.05): return slab(cx - w / 2, cy - d / 2, z, cx + w / 2, cy + d / 2, z + h, m, r)
def turned(profile, m, at=(0, 0, 0), n=64, smooth=35):
    """profile: [(radius, height)] from the bottom up"""
    v = []; f = []
    for r, z in profile: v += [(max(r, 1e-4) * math.cos(2 * math.pi * i / n), max(r, 1e-4) * math.sin(2 * math.pi * i / n), z) for i in range(n)]
    for j in range(len(profile) - 1): f += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
    f += [tuple(range(n))[::-1], tuple((len(profile) - 1) * n + i for i in range(n))]; return shop.obj('turned', v, f, m, smooth, at)
def drum(x, y, z, r, h, m, e=.03, r2=None):
    r2 = r if r2 is None else r2; e = min(e, r * .5, h * .5); A = [(r - e + e * math.sin(t), e - e * math.cos(t)) for t in np.linspace(0, math.pi / 2, 5)]; B = [(r2 - e + e * math.cos(t), h - e + e * math.sin(t)) for t in np.linspace(0, math.pi / 2, 5)]; return turned([(0, 0)] + A + B + [(0, h)], m, (x, y, z), smooth=60)
def ball(x, y, z, r, m, sz=1): return turned([(r * math.cos(t), r * sz * math.sin(t)) for t in np.linspace(-math.pi / 2, math.pi / 2, 28)], m, (x, y, z), smooth=80)
def wire(pts, r, m, closed=False):
    c = bpy.data.curves.new('wire', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 5; c.use_fill_caps = True; s = c.splines.new('POLY'); s.points.add(len(pts) - 1); s.use_cyclic_u = closed; s.use_smooth = True
    for q, p in zip(s.points, pts): q.co = (*p, 1)
    o = bpy.data.objects.new('wire', c); bpy.context.scene.collection.objects.link(o); c.materials.append(m); return o
def spring(x, y, z0, z1, r, turns, w, m): n = turns * 24; return wire([(x + r * math.cos(2 * math.pi * turns * i / n), y + r * math.sin(2 * math.pi * turns * i / n), z0 + (z1 - z0) * i / n) for i in range(n + 1)], w, m)
def sheet(poly, axis, a, t, m, r=.04):
    """A flat shape (shapely, holes and all) standing up: axis 'x' or 'y' is the way it faces, a is where, t is how thick"""
    c = bpy.data.curves.new('sheet', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = t / 2 - r; c.bevel_depth = r; c.bevel_resolution = 4; c.offset = -r
    for ring in (g for q in getattr(poly, 'geoms', [poly]) for g in (q.exterior, *q.interiors)):
        k = np.array(ring.coords)[:-1]; s = c.splines.new('POLY'); s.points.add(len(k) - 1); s.use_cyclic_u = True
        for q, p in zip(s.points, k): q.co = (p[0], p[1], 0, 1)
    o = bpy.data.objects.new('sheet', c); bpy.context.scene.collection.objects.link(o); c.materials.append(m)
    M = {'x': mathutils.Matrix(((0, 0, 1), (1, 0, 0), (0, 1, 0))), 'y': mathutils.Matrix(((1, 0, 0), (0, 0, -1), (0, 1, 0))), 'z': mathutils.Matrix.Identity(3)}[axis]; o.matrix_world = mathutils.Matrix.Translation({'x': (a, 0, 0), 'y': (0, a, 0), 'z': (0, 0, a)}[axis]) @ M.to_4x4(); return o
def screw(x, y, z, r=.075): drum(x, y, z, r, .035, steel(), .015); slab(x - r * .7, y - .012, z + .03, x + r * .7, y + .012, z + .038, black(), .003); slab(x - .012, y - r * .7, z + .03, x + .012, y + r * .7, z + .038, black(), .003)

"""Priyanka's own designs, small: six facades for the town, and two pieces of joinery from the apartment. Modelled by eye from the renders."""
from things import *
from rooms import oak, marble, flutes, armchair, green
def white(): return mat('render', Base_Color=(.93, .92, .90), Roughness=.42, Coat_Weight=.3)
def grey(k=.2, q=.8): return mat('concrete', Base_Color=(k * q, k * q * .97, k * q * .93), Roughness=.55, Coat_Weight=.15)
def timber(): return mat('timber', Base_Color=(.48, .22, .09), Roughness=.45, Coat_Weight=.3)
def coursed(name, a, b, joint, w, h, rough=.6):   # bricks or stone in courses, right on both faces of a corner
    m = mat(name, Roughness=rough, Coat_Weight=.12); t = m.node_tree; n = t.nodes; c = n.new('ShaderNodeNewGeometry'); s = n.new('ShaderNodeSeparateXYZ'); u = n.new('ShaderNodeMath'); v = n.new('ShaderNodeCombineXYZ'); k = n.new('ShaderNodeTexBrick'); f = n.new('ShaderNodeBump')
    t.links.new(c.outputs['Position'], s.inputs[0]); t.links.new(s.outputs[0], u.inputs[0]); t.links.new(s.outputs[1], u.inputs[1]); t.links.new(u.outputs[0], v.inputs[0]); t.links.new(s.outputs[2], v.inputs[1]); t.links.new(v.outputs[0], k.inputs['Vector'])
    for q, z in (('Color1', a), ('Color2', b), ('Mortar', joint)): k.inputs[q].default_value = (*z, 1)
    k.inputs['Scale'].default_value = 1; k.inputs['Brick Width'].default_value = w; k.inputs['Row Height'].default_value = h; k.inputs['Mortar Size'].default_value = min(.008, h * .1); k.inputs['Mortar Smooth'].default_value = .2; f.inputs['Strength'].default_value = .5; f.inputs['Distance'].default_value = .01; f.invert = True
    p = n['Principled BSDF']; t.links.new(k.outputs['Color'], p.inputs['Base Color']); t.links.new(k.outputs['Fac'], f.inputs['Height']); t.links.new(f.outputs[0], p.inputs['Normal']); return m
def brick(): return coursed('brick', (.62, .17, .07), (.44, .10, .045), (.62, .50, .40), .16, .06)
def ashlar(): return coursed('ashlar', (.40, .41, .43), (.24, .25, .27), (.62, .62, .62), .30, .085)
def panels(k=.6): return coursed('panels', (k, k * .97, k * .92), (k * .9, k * .87, k * .82), (k * .45,) * 3, .62, .5, .5)
def vines(at, z, k, n):   # a planter: soft dark clumps, thick on top, with a few trails over the edge
    g = np.random.default_rng(int(1000 * abs(at(0)[0] + 3 * at(1)[1] + z))); c = [candy(q, .7) for q in ((.035, .17, .045), (.06, .26, .05), (.10, .34, .07))]
    def leaf(x, y, ox, oy, o, h, r, q): ball(x + ox * o, y + oy * o, z + h, r, c[q], .8)
    for i in range(int(n * 2.6)): t = (i + g.random()) / (n * 2.6); x, y, ox, oy = at(t); leaf(x, y, ox, oy, (g.random() * .7) * k, (.1 + .35 * g.random()) * k, k * (.42 + .22 * g.random()), g.integers(3))
    for i in range(int(n * .9)):
        x, y, ox, oy = at(g.random()); d = .8 + 1.5 * g.random()
        for a in np.linspace(.1, d, int(3 + d * 2.4)): leaf(x, y, ox, oy, k * (.85 + .1 * math.sin(a * 7)), -a * k, k * (.32 - .09 * a), g.integers(3))
def leafy(x0, x1, y, z, k=.09, n=None): vines(lambda t: (x0 + (x1 - x0) * t, y, 0, -1), z, k, n or int((x1 - x0) / .1) + 1)
def leafx(x, y0, y1, z, k=.09): vines(lambda t: (x, y0 + (y1 - y0) * t, 1, 0), z, k, int((y1 - y0) / .1) + 1)
def loft(): return mat('loft', Base_Color=(.40, .385, .36), Roughness=.6)   # roofs, a shade darker than the walls so they don't vanish into a white page
def pane(x, z, w, h, y, l=16):   # a lit window in a dark frame, in the front
    slab(x - w / 2 - .035, y - .05, z - .035, x + w / 2 + .035, y, z + h + .035, black(), .012); slab(x - w / 2, y - .065, z, x + w / 2, y - .04, z + h, bulb(l), .008); wire([(x, y - .07, z), (x, y - .07, z + h)], .012, black())
def side(y, z, w, h, x, l=16):
    slab(x, y - w / 2 - .035, z - .035, x + .05, y + w / 2 + .035, z + h + .035, black(), .012); slab(x + .04, y - w / 2, z, x + .065, y + w / 2, z + h, bulb(l), .008); wire([(x + .07, y, z), (x + .07, y, z + h)], .012, black())
def bars(x0, x1, y, z0, z1, step=.09, m=None, r=.016):
    m = m or black(); [wire([(x0 + i * step, y, z0), (x0 + i * step, y, z1)], r, m) for i in range(int((x1 - x0) / step + .01) + 1)]; wire([(x0, y, z1), (x1, y, z1)], r, m)
def plot(col, a=1.18, b=1.18): slab(-a, -b, 0, a, b, .1, plastic(col, .5), .045)
R = {}
def house(f): R[f.__name__] = f; return f
@house
def r_maheshwari():
    """Long and white, grooved stone, a glazed bay on the corner, the grey stone wing, and a bar terrace under a pergola"""
    plot('ice', 1.78, 1.2); w = mat('lime', Base_Color=(.99, .985, .97), Roughness=.42, Coat_Weight=.3); H = .70; top = .1 + 3 * H; F = -.82; X = 1.48; slab(-1.5, F, .1, X, .86, top, w, .02)
    for i in range(15): slab(.94, F - .015, .16 + i * .138, X + .01, F + .01, .172 + i * .138, grey(.6), .003); slab(X - .008, F, .16 + i * .138, X + .015, -.36, .172 + i * .138, grey(.6), .003)
    a, b, m = -.66, -.1, F - .2; st = grey(.46); slab(a, m, .1, b, F, top + .62, w, .02); slab(a + .05, m - .012, .1 + H * 1.45, b - .05, m + .01, .1 + H * 2.35, st, .006)   # the stair bay steps forward, with grey between its windows
    slab(-1.52, F - .07, .1, a, F, top - .05, ashlar(), .012); slab(a - .05, m - .06, top + .6, b + .05, .1, top + .68, loft(), .016); slab(a, F, top, b, .06, top + .62, w, .02); side(-.42, top + .2, .3, .34, b, 18)   # the stone wing
    for q in range(1, 4): slab(-1.55, F - .11, .1 + q * H - .045, a, .89, .1 + q * H + .02, w, .016); slab(a - .03, m - .035, .1 + q * H - .045, b + .03, F, .1 + q * H + .01, w, .012); slab(b, F - .05, .1 + q * H - .045, X + .05, .89, .1 + q * H + .02, w, .016)
    slab(-.50, m - .03, .1, -.26, m, .56, timber(), .012)
    for q in range(3):
        z = .1 + q * H; pane(-1.09, z + .12, .46, .44, F - .07, 22); pane(.66, z + .2, .2, .34, F, 18)
        pane((a + b) / 2, z + .62, .3, .38, m, 24); slab(-.03, F - .012, z + .04, .47, F + .01, z + .64, grey(.3), .01); pane(.22, z + .08, .42, .5, F, 24)
        if q: slab(-.05, F - .2, z - .02, .49, F, z + .04, w, .01); bars(-.03, .47, F - .185, z + .04, z + .21, .05); leafy(.0, .44, F - .18, z + .21, .045)
        side(-.05, z + .2, .26, .34, X, 18); side(.52, z + .16, .16, .42, X + .03, 18)
    for q in (1, 2):   # the glazed bay on the corner
        z = .1 + q * H; b = X - .46; e = X + .12; f = F - .12; h = -.42; slab(b, f, z + .02, e, h, z + .1, w, .012); slab(b, f, z + .56, e, h, z + .64, w, .012); slab(b + .04, f + .04, z + .1, e - .04, h - .04, z + .56, bulb(16), .01)
        for x in (b + .04, b + .21, b + .38, e - .04): wire([(x, f + .035, z + .1), (x, f + .035, z + .56)], .014, black())
        for y in (f + .19, f + .34, h - .04): wire([(e - .035, y, z + .1), (e - .035, y, z + .56)], .014, black())
        wire([(b + .04, f + .035, z + .42), (e - .035, f + .035, z + .42), (e - .035, h - .04, z + .42)], .012, black())
    slab(X - .02, .28, .1, X + .025, .82, top - .05, ashlar(), .01); slab(-1.53, F - .04, top + .02, X + .05, .88, top + .16, w, .02); slab(-1.46, F + .03, top + .1, X - .02, .81, top + .17, wood(), .01)
    leafy(-1.42, a - .1, F - .02, top + .2, .07); leafy(b + .1, 1.36, F - .02, top + .2, .07); leafx(X + .02, -.7, .1, top + .2, .07); block(1.0, .42, top + .1, .8, .7, .6, w, .02); slab(.55, .02, top + .68, 1.45, .82, top + .74, loft(), .015); pane(1.0, top + .24, .26, .32, .07)
    for x in (-1.36, -.76, .25): [wire([(x, y, top + .16), (x, y, top + .68)], .024, black()) for y in (-.66, .72)]
    [slab(-1.42 + i * .19, (.1 if -.75 < -1.42 + i * .19 < -.05 else -.74), top + .67, -1.38 + i * .19, .78, top + .71, black(), .006) for i in range(9)]; block(-.75, .4, top + .17, .7, .22, .2, black(), .02); wire([(-1.05, .28, top + .4), (-.45, .28, top + .4)], .02, bulb(60))
@house
def r_nagesh():
    """One dark band that runs along the top, down the side and back under the balcony"""
    plot('tang'); w = white(); g = grey(.16); slab(-.82, -.78, .1, .95, 1.0, 3.0, w, .03); slab(-.76, -.7, 2.98, .9, .95, 3.02, loft(), .01)
    a = rr(-1.02, 1.38, 1.0, 3.02, .3); b = rr(-1.5, 1.62, .78, 2.82, .2); band = a.difference(b).difference(rect(-1.6, 1.62, -1.0, 2.82)); sheet(band, 'y', -.88, .34, g, .025)
    slab(-.7, -.8, 1.66, .74, -.74, 2.78, mat('tile', Base_Color=(.74, .74, .73), Roughness=.4), .01); pane(-.05, 1.66, .52, .62, -.78, 26); wire([(-.9, -.86, 2.78), (.7, -.86, 2.78)], .02, bulb(50)); slab(-1.0, -1.04, 2.2, .1, -.86, 2.3, w, .02); leafy(-.8, 0, -.98, 2.36, .08); leafy(-.95, .9, -1.03, 1.66, .08)
    slab(-.1, -.86, .78, .85, -.76, 1.3, timber(), .01); pane(.38, .86, .5, .36, -.86, 26); leafy(.1, .66, -.95, .84, .07); pane(-.56, .84, .3, .42, -.78)
    slab(-1.0, -1.06, .1, 1.0, -.92, .7, coursed('gate', (.75, .73, .70), (.58, .56, .53), (.35, .35, .35), .34, .13), .02); [slab(-.92 + i * .092, -1.09, .14, -.86 + i * .092, -1.05, .66, timber() if i % 7 else black(), .008) for i in range(20)]
    for q in (.85, 1.65, 2.3): [side(y, q, .11, .46, .95) for y in (-.32, -.12, .08)]; side(.62, q + .1, .3, .3, .95)
    block(.2, .45, 3.0, 1.0, .8, .42, grey(.16), .03); leafy(-.9, .9, -.85, 3.1, .08); leafx(.95, -.7, .9, 3.08, .08)
@house
def r_f1():
    """White concrete that swoops round every balcony, timber behind"""
    plot('leaf'); w = white(); slab(-.95, -.7, .1, .95, 1.0, 2.9, timber(), .03); sheet_ = rect(-1.02, .1, 1.02, 2.98)
    blob = lambda q: Polygon(q).buffer(-.10, 10).buffer(.10, 10)
    for q in ([(-.9, 1.98), (-.38, 1.98), (-.56, 2.78), (-.9, 2.78)], [(-.2, 1.98), (.88, 1.98), (.88, 2.78), (-.36, 2.78)], [(-.9, 1.12), (-.30, 1.12), (-.40, 1.84), (-.9, 1.84)], [(.18, 1.10), (.88, 1.10), (.88, 1.70), (.40, 1.80)], [(-.9, .56), (-.24, .56), (-.34, 1.0), (-.9, 1.0)], [(.1, .56), (.86, .56), (.86, .98), (.0, .98)], [(-.86, -.4), (.86, -.4), (.86, .42), (-.86, .42)]): sheet_ = sheet_.difference(blob(q))
    sheet(sheet_, 'y', -.86, .3, w, .018)
    slab(.95, -.7, .1, 1.02, 1.0, 2.98, w, .02); slab(-.95, -.71, .1, .95, -.69, .42, black(), .005); bars(-.9, .94, -.74, .1, .42, .05, timber()); [pane(x, z, a, h, -.7, 22) for x, z, a, h in ((-.7, 2.04, .28, .55), (.3, 2.04, .5, .58), (.7, 1.14, .3, .46), (-.55, .58, .3, .34), (.45, .58, .4, .32), (-.06, 1.2, .24, .5))]
    bars(-.94, -.32, -.72, 1.12, 1.84, .055, cream(), .018); leafy(-.9, -.45, -.93, 2.04, .08); leafy(-.1, .9, -.93, 2.03, .08); leafy(.32, .9, -.93, 1.16, .08); leafy(.12, .85, -.93, .62, .07); leafy(-.95, .95, -.88, 3.05, .1); leafx(.92, -.6, .8, 3.05); [side(.1 + .2 * (i % 2), z, .74, .3, 1.02) for i, z in enumerate((.72, 1.45, 2.2))]; leafx(1.04, -.1, .5, 1.42, .05); block(.3, .5, 2.9, .8, .7, .42, loft(), .03)
@house
def r_f4():
    """Dark plaster and brick, a glowing panel, and one long window with round corners"""
    plot('honey'); g = grey(.13); slab(-1.0, -.8, .1, 1.0, 1.0, 2.62, g, .06); w = rr(-.02, .72, .92, 1.42, .2); f = rect(-.14, .6, 1.02, 1.56).difference(w); sheet(f, 'y', -.88, .22, brick(), .02); sheet(w, 'y', -.80, .06, bulb(20), .01); wire([(x, -.93, z) for x, z in list(rr(0, .74, .9, 1.40, .19).exterior.coords)[:-1]], .02, bulb(40), True)
    p = rr(-.92, .72, -.3, 2.36, .2); sheet(p, 'y', -.83, .07, coursed('sand', (.80, .60, .38), (.70, .50, .30), (.45, .30, .18), .3, .3), .02); wire([(x, -.87, z) for x, z in list(p.exterior.coords)[:-1]], .022, bulb(60), True); pane(.38, 1.66, .5, .62, -.8, 30); slab(-.12, -1.0, 2.36, 1.06, -.78, 2.5, white(), .05); bars(-.1, .98, -.96, 1.58, 1.84, .07); leafy(.06, .84, -.95, .82, .07); leafy(-.05, .1, -.92, 1.72, .1); leafy(.75, .9, -.92, 1.7, .1)
    bars(-.2, .6, -.88, .12, .58, .055, timber()); wire([(-.9, -.84, .56), (-.3, -.84, .56)], .02, bulb(50)); leafy(-.88, -.34, -.92, .24, .08); leafy(-.95, .95, -.82, 2.72, .09); block(-.05, .4, 2.62, 1.2, .9, .34, loft(), .04); side(-.25, .75, .26, 1.5, 1.0); [side(.4, z, .5, .26, 1.0) for z in (.8, 1.35, 1.95)]
@house
def r_f3():
    """Concrete frames stacked one on the other, brick between, lamps under every slab"""
    plot('sky'); g = grey(.24); slab(-.95, -.55, .1, .95, 1.0, 2.8, panels(.36), .03); slab(.7, -.98, .1, 1.0, -.5, 2.85, brick(), .02)
    for z, x0, x1, m in ((.72, -.98, .74, g), (1.42, -1.02, .74, white()), (2.12, -.98, .74, g), (2.78, -1.0, 1.02, g)): slab(x0, -1.02, z, x1, -.5, z + .1, m, .02)
    slab(-1.0, -1.02, .1, -.72, -.5, 1.42, brick(), .02); slab(-1.02, -1.02, 1.42, -.92, -.5, 2.2, white(), .02); slab(.98, -.55, .1, 1.03, 1.0, 2.86, g, .02)
    for z in (.84, 1.54, 2.24): pane(-.02, z, .5, .5, -.55, 24); bars(-.68, .66, -.98, z - .02, z + .2, .075); leafy(-.6, -.2, -.9, z + .1, .09); leafy(.3, .62, -.9, z + .08, .09); wire([(-.6, -.86, z + .55), (.6, -.86, z + .55)], .016, bulb(60))
    bars(-.68, .66, -.94, .12, .68, .05); leafy(-.95, .95, -.9, 2.96, .11); [side(.62, z, .26, .26, 1.03) for z in (1.0, 1.7, 2.4)]; slab(1.0, -.12, .1, 1.06, .26, 2.85, brick(), .012); [side(.07, z, .16, .5, 1.055) for z in (.85, 1.55, 2.25)]
    for x in (.05, .5): drum(x, .5, 2.86, .2, .46, cream(), .05); wire([(x + .205 * math.cos(t), .5 + .205 * math.sin(t), 3.1) for t in np.linspace(0, 6.2, 24)], .012, grey(.6), True)
@house
def r_sandeep():
    """A framed bay that leans over the street, and a fluted tower beside it"""
    plot('rose'); w = mat('fair', Base_Color=(.60, .55, .48), Roughness=.5, Coat_Weight=.2); slab(-.75, -.6, .1, .2, 1.0, 3.0, w, .03); [drum(.30 + i * .175, -.44 - .05 * (i % 2), .1, .125, 3.18 + .1 * (i % 2), w, .05) for i in range(5)]; slab(.18, -.4, .1, 1.0, 1.0, 3.1, panels(.62), .04)
    fr = rr(-1.05, .92, .2, 2.2, .14); sheet(fr.difference(rr(-.96, 1.01, .11, 2.11, .09)), 'y', -.82, .46, white(), .025); pane(-.36, 1.62, .5, .42, -.6, 30); pane(-.4, 1.04, .6, .5, -.6, 30); slab(-.96, -1.0, 1.54, .11, -.6, 1.6, white(), .01); bars(-.92, .08, -.96, 1.03, 1.24, .08); bars(-.92, -.62, -.96, 1.6, 2.1, .06, timber()); leafy(-.5, .02, -.9, 1.68, .07)
    pane(-.3, 2.42, .44, .3, -.6, 26); pane(-.5, .2, .3, .52, -.6, 30); slab(.1, -.95, .1, 1.06, -.6, .42, stone(), .03); bars(-1.0, .06, -1.02, .1, .42, .07); [wire([(x, -.66, z), (x, -.66, z + .08)], .03, bulb(60)) for x in (.5, .77) for z in (.8, 1.4, 2.0)]; [slab(.99, y, .5, 1.04, y + .1, 3.0, timber(), .02) for y in (-.05, .2)]; [side(.68, z, .42, .3, 1.0) for z in (.8, 1.6, 2.4)]; drum(.62, .5, 3.1, .22, .26, cream(), .05)

# ---------------------------------------------------- from Ajay and Ritu's apartment
@house
def j_kitchen():
    p = plastic('honey', .6); slab(-2, .52, 0, 2, .66, 3.3, p, .06); slab(-2, -.75, -.14, 2, .66, 0, p, .06); c = mat('gloss', Base_Color=(.70, .55, .40), Roughness=.12, Coat_Weight=1.); k = black(); m = marble((.58, .44, .32), (.95, .91, .84), 1.1)
    block(-.62, .15, .08, 2.6, .7, .74, c, .02); block(-.62, .12, .84, 2.66, .78, .08, stone(), .02); slab(-1.94, .46, .92, .7, .52, 1.6, m, .01); block(-.62, .28, 1.62, 2.6, .46, .95, c, .02)
    for x in (-1.27, -.62, .03): slab(x - .008, .04, 1.64, x + .008, .056, 2.55, k, .002)
    for z in (.3, .56): slab(-1.4, -.215, z, -.3, -.19, z + .03, k, .004)
    for x in (-1.42, -.28): slab(x - .008, -.21, .1, x + .008, -.19, .8, k, .002)
    wire([(-1.85, .3, 1.6), (.6, .3, 1.6)], .025, bulb(50)); slab(-1.35, -.12, .925, -.4, .3, .95, k, .01); [drum(x, y, .95, .09, .04, steel(), .01) for x in (-1.15, -.87, -.6) for y in (0, .18)]; turned([(.12, 0), (.14, .18), (.12, .18)], candy('tang'), (-1.15, .16, .99)); wire([(-1.01, .16, 1.12), (-.72, .12, 1.14)], .02, k)
    [turned([(.05, 0), (.055, .18), (.02, .25), (.02, .32)], plastic(q, .3), (x, .3, .93)) for x, q in ((.05, 'leaf'), (.2, 'wine'))]; plant(.45, .15, .93, .55, candy('tang'))
    block(1.32, .15, .02, 1.16, .74, 2.6, c, .02)
    for z, h in ((.34, .34), (.95, .52), (1.52, .4)): slab(.86, -.24, z, 1.5, -.2, z + h, k, .02); slab(.93, -.255, z + .07, 1.32, -.235, z + h - .07, bulb(18), .01)
    slab(1.58, -.235, .1, 1.592, -.2, 2.55, k, .002)
    for x in (-1.75, 1.75): screw(x, .59, 3.3, .07)
@house
def j_bed():
    p = plastic('wine', .7); slab(-2, .52, 0, 2, .66, 3.3, p, .06); slab(-2, -2.0, -.14, 2, .66, 0, p, .06); w = mat('walnut', Base_Color=(.33, .13, .055), Roughness=.35, Coat_Weight=.4); mi = mat('mirror', Base_Color=(.75, .78, .80), Metallic=1., Roughness=.06); q = cloth((.94, .92, .88)); st = marble((.72, .64, .52), (.94, .91, .85), 1.)
    x = -1.2
    for a, m in ((.36, w), (.28, mi), (.14, w), (.17, mi), (.62, w), (.44, mi), (.36, w)): slab(x, .42, .04, x + a - .02, .52, 2.95, m, .008); x += a
    for s in (-1, 1): slab(s * 1.55 - .33, .44, .04, s * 1.55 + .33, .52, 2.95, st, .01); wire([(s * 1.55 + a, .42, z) for a, z in ((-.2, 1.2), (.2, 1.2), (.2, 2.6), (-.2, 2.6))], .018, black(), True); drum(s * 1.55, .3, 1.85, .1, .26, bulb(40), .03); block(s * 1.5, .15, 0, .55, .5, .52, w, .02); slab(s * 1.5 - .25, -.115, .25, s * 1.5 + .25, -.1, .28, gold(), .005); drum(s * 1.5, .15, .52, .05, .2, gold()); turned([(.17, -.24), (.11, 0), (.001, .001)], bulb(30), (s * 1.5, .15, .96), smooth=50)
    block(0, -.72, .04, 1.96, 2.2, .28, w, .04); block(0, -.7, .32, 1.86, 2.1, .24, q, .1); slab(-1.0, .26, .3, 1.0, .42, 1.08, q, .07); slab(-.97, -1.79, .4, .97, -.25, .63, cloth((.86, .80, .70)), .1); [block(a, .05, .54, .78, .42, .24, q, .1) for a in (-.45, .45)]; block(0, -.18, .58, 1.1, .2, .2, cloth((.75, .05, .07)), .08); wire([(-.55, .4, 2.95), (.6, .4, 2.95)], .02, bulb(40))
    for a in (-1.75, 1.75): screw(a, .59, 3.3, .07)

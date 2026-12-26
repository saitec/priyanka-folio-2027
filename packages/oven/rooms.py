"""The rooms. Each is a tray of coloured plastic four metres square with two back walls, and something in it that lights up."""
from iso import *
from shapely.geometry import box as rect, Point, Polygon, LineString
import shapely.affinity as aff
H = 2.5; S = 2.0; Z = .285
def rr(x0, y0, x1, y1, r): return rect(x0 + r, y0 + r, x1 - r, y1 - r).buffer(r, 12)
def pale(col, k=.5): return tuple(.40 + .55 * (v / max(COL[col])) ** k for v in COL[col])
def shell(col, holes_x=(), holes_y=(), walls=True, h=H, deep=.55, floor=None):
    p = plastic(col, deep); slab(-S, -S, 0, S, S, .26, p, .11, 7); slab(-S + .2, -S + .2, .2, S - .2, S - .2, .285, floor or mat('floor ' + col, Base_Color=pale(col, .7), Roughness=.3, Coat_Weight=.5, Coat_Roughness=.08), .03)
    for x, y in ((S - .11, -S + .11), (S - .11, S - .3 if walls else S - .11), (-S + .3 if walls else -S + .11, -S + .11)): screw(x, y, .255, .06)
    if walls:
        a = rr(-S, .1, S, h, .16)
        for q in holes_x: a = a.difference(q)
        sheet(a, 'x', -S + .10, .20, p, .07); b = rr(-S + .02, .1, S, h, .16)
        for q in holes_y: b = b.difference(q)
        sheet(b, 'y', S - .10, .20, p, .07)
def shade_(x, y, z, r=.3, p=20): turned([(r, -.34), (r * .55, 0), (.001, .001)], bulb(p), (x, y, z), smooth=50)
def plant(x, y, z=Z, s=1., pot=None):
    drum(x, y, z, .17 * s, .3 * s, pot or cream(), .03, .22 * s)
    for a, b, c, r in ((0, 0, .62, .27), (.17, .05, .46, .2), (-.14, .1, .5, .2), (0, -.16, .44, .18)): ball(x + a * s, y + b * s, z + c * s, r * s, candy('leaf', .35))
def stone(): return mat('stone', Base_Color=(.93, .92, .90), Roughness=.15, Coat_Weight=.5)
def tree(x, y, z, s=1., c='leaf'):
    drum(x, y, z, .07 * s, .7 * s, wood()); ball(x, y, z + 1.15 * s, .55 * s, candy(c, .4)); ball(x + .32 * s, y - .1 * s, z + .9 * s, .34 * s, candy(c, .4)); ball(x - .3 * s, y - .16 * s, z + .95 * s, .32 * s, candy(c, .4))
def screwpost(x, y, z, h, r=.06): wire([(x, y, z), (x, y, z + h)], r * .5, steel()); spring(x, y, z, z + h, r, max(4, int(h * 12)), .014, steel())

ON = [False]   # the second picture of a room: something in it has been opened, filled or built
def living():
    shell('jade', holes_y=[rr(-.9, .75, 1.3, 2.0, .14)]); c = cloth((.92, .20, .13)); z = Z
    drum(.35, -.35, z, 1.18, .03, cloth((.95, .91, .82)), .01)
    block(-1.28, -.15, z + .1, .85, 2.7, .34, c, .12); block(-1.62, -.15, z + .1, .3, 2.7, .82, c, .13); block(-1.28, 1.32, z + .1, .85, .28, .6, c, .12); block(-1.28, -1.6, z + .1, .85, .28, .6, c, .12); block(-1.14, .5, z + .42, .62, 1.18, .2, c, .09); block(-1.14, -.78, z + .42, .62, 1.18, .2, c, .09)
    block(-1.38, .95, z + .6, .18, .46, .44, cloth((.98, .76, .12)), .08); drum(.4, -.3, z, .1, .3, steel()); drum(.4, -.3, z + .3, .62, .09, plastic('honey', .4), .035); drum(.55, -.2, z + .39, .1, .16, candy('sky'))
    drum(1.35, 1.35, z, .2, .05, steel()); wire([(1.35, 1.35, z), (1.35, 1.35, 1.75)], .03, steel()); shade_(1.35, 1.35, 2.1, .36); plant(-.35, 1.5, s=1.15)
    if ON[0]:   # the cat has the sofa
        k = cloth((.96, .60, .22)); w = cloth((.97, .93, .86)); x, y, h = -1.05, -.72, z + .62
        o = ball(x, y, h + .2, .3, k, .72); o.scale = (.95, 1.35, 1); ball(x + .12, y - .42, h + .34, .2, k, .92); ball(x + .27, y - .46, h + .29, .085, w, .8)
        for q in (-.1, .1): turned([(.075, 0), (.001, .15)], k, (x + .1 + q, y - .42 - q * .3, h + .49))
        wire([(x + .1 + .38 * math.cos(t), y + .1 + .45 * math.sin(t), h + .07) for t in np.linspace(1.9, -.6, 18)], .06, k)
def fridge(z):
    c = candy('sky')
    if not ON[0]: block(1.5, 1.42, z, .62, .78, 1.75, c, .1); wire([(1.24, 1.0, 1.0), (1.24, 1.0, 1.7)], .025, steel()); return
    w = mat('in', Base_Color=(.93, .96, 1), Roughness=.3); lit = bulb(10, (.92, .97, 1)); x0, x1, y0, y1 = 1.19, 1.81, 1.03, 1.81
    slab(x0, y1 - .07, z, x1, y1, z + 1.75, c, .03); slab(x0, y0, z, x0 + .06, y1, z + 1.75, c, .03); slab(x1 - .06, y0, z, x1, y1, z + 1.75, c, .03); slab(x0, y0, z, x1, y1, z + .1, c, .03); slab(x0, y0, z + 1.66, x1, y1, z + 1.75, c, .03); slab(x0 + .06, y1 - .1, z + .1, x1 - .06, y1 - .065, z + 1.66, lit, .005)
    for h in (.5, .88, 1.26): slab(x0 + .05, y0 + .05, z + h, x1 - .05, y1 - .08, z + h + .03, w, .008)
    slab(x0 - .05, y0 - .62, z + .02, x0 + .04, y0 - .01, z + 1.73, c, .035); slab(x0 + .04, y0 - .56, z + .1, x0 + .06, y0 - .07, z + 1.65, w, .008); [drum(x0 + .11, y0 - .2 - a * .16, z + .9, .05, .22, candy(k), .02) for a, k in enumerate(('leaf', 'rose'))]; slab(x0 + .04, y0 - .56, z + .86, x0 + .18, y0 - .07, z + .9, w, .01)
    for a, h, q, k in ((1.36, 1.29, .1, 'tang'), (1.6, 1.29, .1, 'lemon'), (1.34, .53, .11, 'rose'), (1.6, .53, .12, 'leaf')): ball(a, 1.2, z + h + q, q, candy(k))
    for a, k in ((1.33, 'leaf'), (1.5, 'tang'), (1.67, 'grape')): drum(a, 1.2, z + .91, .06, .24, candy(k), .02); drum(a, 1.2, z + 1.14, .03, .07, w, .01)
    for a, k in ((1.35, 'red'), (1.52, 'red'), (1.67, 'lime')): ball(a, 1.18, z + .2, .085, candy(k))
def kitchen():
    shell('honey', holes_x=[rr(-1.2, 1.25, .5, 2.1, .12)]); z = Z; w = cream(); top = stone()
    block(-1.42, -.55, z, .75, 2.2, .78, w, .04); block(-.1, 1.42, z, 3.2, .75, .78, w, .04); block(-1.40, -.33, z + .78, .82, 2.66, .08, top, .03); block(-.1, 1.40, z + .781, 3.3, .82, .08, top, .03)
    for x in (-.55, .2, .95): slab(x - .33, 1.02, z + .1, x + .33, 1.05, z + .7, candy('tang'), .015); block(x, .99, z + .6, .3, .05, .035, steel(), .012)
    for y in (-1.3, -.55, .2): slab(-1.05, y - .33, z + .1, -1.02, y + .33, z + .7, candy('tang'), .015)
    for x, y in ((.02, 1.28), (.42, 1.28), (.02, 1.58), (.42, 1.58)): drum(x, y, z + .86, .13, .03, black(), .01)
    turned([(.42, 0), (.40, .1), (.16, .34), (.13, .95)], steel(), (.22, 1.52, 1.5)); fridge(z)
    block(.45, -.65, z, 1.7, .8, .74, plastic('tang', .6), .08); block(.45, -.65, z + .74, 1.9, .96, .08, top, .03)
    for x in (-.1, .95): drum(x, -1.42, z, .2, .04, steel()); drum(x, -1.42, z, .03, .5, steel()); drum(x, -1.42, z + .5, .22, .1, candy('sky'), .045)
    for x in (0, .9): ball(x, -.65, 1.95, .17, bulb(60)); wire([(x, -.65, 2.1), (x, -.65, 2.5)], .015, steel())
    turned([(.1, 0), (.24, .1), (.25, .12), (.2, .1)], candy('sky'), (.45, -.6, z + .82))
    for a in range(3): ball(.45 + .09 * math.cos(a * 2.1), -.6 + .09 * math.sin(a * 2.1), z + .98, .085, candy('lemon'))
def bedroom():
    shell('grape', holes_x=[rr(-1.0, .9, .9, 2.0, .14)], deep=.7); z = Z; k = cloth((.98, .72, .12)); w = cloth((.96, .95, .97))
    block(.0, .45, z, 1.95, 2.5, .3, wood(), .06); block(0, .4, z + .3, 1.85, 2.35, .24, w, .1); block(0, 1.72, z, 2.3, .14, 1.15, candy('rose'), .07)
    
    if ON[0]:   # up early: covers thrown back, a book and a tray
        slab(-.96, -.82, z + .3, .96, -.1, z + .62, k, .11); o = slab(-.98, -.14, 0, .98, .12, .2, w, .09); o.location.z = z + .55; o = slab(-.9, -.62, 0, .7, -.12, .16, k, .07); o.location = (0, 0, z + .60); o.rotation_euler = (0, 0, .12)
        block(-.35, .42, z + .54, .72, .5, .05, wood(), .02); drum(-.5, .42, z + .59, .09, .13, candy('sky'), .02); drum(-.2, .4, z + .59, .16, .025, cream(), .01); ball(-.2, .4, z + .65, .075, candy('tang'), .7)
        for q in (-1, 1): o = slab(0, 0, 0, .24, .32, .03, cream(), .008); o.location = (.45, .3, z + .56); o.rotation_euler = (0, -.22 if q > 0 else math.pi + .22, 0)
    else: slab(-.96, -.82, z + .3, .96, .62, z + .6, k, .11); slab(-.97, .45, z + .52, .97, .72, z + .64, w, .05)
    for x in (-.47, .47): block(x, 1.28, z + .52, .8, .48, .2, w, .1)
    for x in (-1.38, 1.38): block(x, 1.42, z, .5, .5, .5, cream(), .06); drum(x, 1.42, z + .5, .05, .25, steel()); shade_(x, 1.42, z + 1.12, .24, 14)
    drum(-.1, -1.25, z, .75, .03, cloth((.95, .55, .70)), .01, .75); block(1.3, -1.1, z, .55, .55, .36, cloth((.95, .32, .45)), .12)
def bath():
    shell('sky', holes_y=[Point(-.95, 1.55).buffer(.42, 24)], floor=mat('tile', Base_Color=(.80, .93, .97), Roughness=.12, Coat_Weight=.6)); z = Z; w = mat('enamel', Base_Color=(.95, .95, .95), Roughness=.12, Coat_Weight=1.)
    import numpy as np
    a = rr(-1.35, -.62, 1.05, .62, .6); sheet(a.difference(a.buffer(-.12)), 'z', z + .36, .72, w, .05).location = (0, .55, z + .36); sheet(a.buffer(-.05), 'z', 0, .14, w, .03).location = (0, .55, z + .1); sheet(a.buffer(-.1), 'z', 0, .1, plastic('sky', .35), .03).location = (0, .55, z + .56)
    u = .34 if ON[0] else 0; ball(-.6, .5, z + .74 + u, .17, candy('lemon')); ball(-.47, .42, z + .96 + u, .11, candy('lemon')); ball(-.36, .36, z + .95 + u, .045, candy('tang'))
    if ON[0]:   # somebody left the tap on
        g = np.random.default_rng(4); wire([(-.9, .8, z + 1.0), (-.9, .8, z + .6)], .03, plastic('sky', .4))
        for k in range(120): t, q = g.random() * 6.283, g.random() ** .5; ball(-.15 + 1.05 * q * math.cos(t), .55 + .5 * q * math.sin(t), z + .66 + .32 * (1 - q * q) * g.random(), .07 + .11 * g.random(), w)
        for k in range(26): t = g.random() * 2.2 - 1.9; ball(-.15 + 1.25 * math.cos(t), .55 + .72 * math.sin(t), z + .62 * g.random() ** 1.6 + .05, .05 + .08 * g.random(), w)
        for a, b, h, q in ((-.2, .2, 1.25, .09), (.5, .5, 1.5, .13), (.1, .8, 1.75, .07)): ball(a, b, z + h, q, plastic('ice', .8))
    for x, y, r in ((.4, .4, .16), (.62, .62, .12), (.3, .75, .13), (.6, .3, .1)): ball(x, y, z + .66, r, w)
    wire([(-1.1, .95, z), (-1.1, .95, z + 1.0), (-1.02, .88, z + 1.1), (-.9, .8, z + 1.0)], .035, gold())
    block(1.4, -.2, z, .7, 1.1, .7, candy('rose'), .07); drum(1.4, -.2, z + .7, .3, .14, w, .05); wire([(1.68, -.2, z + .7), (1.68, -.2, z + 1.05), (1.45, -.2, z + 1.05)], .03, gold())
    drum(1.35, 1.72, 1.55, .001, .001, steel()); drum(.2, -1.15, z, .62, .04, cloth((.98, .80, .25)), .015); ball(.9, 1.55, 1.98, .19, bulb(60)); ball(1.45, 1.55, 1.98, .19, bulb(60)); plant(-1.5, -1.3, s=.9, pot=candy('tang'))
def study():
    shell('sun', holes_y=[rr(-1.5, 1.2, -.3, 2.05, .12)], deep=.6); z = Z
    block(-1.25, .1, z + .72, 1.05, 2.5, .09, wood(), .03)
    for x, y in ((-.82, -1.05), (-1.65, -1.05), (-.82, 1.25), (-1.65, 1.25)): drum(x, y, z, .05, .73, steel())
    slab(-1.62, -.75, z + .82, -.9, .55, z + .85, mat('print', Base_Color=(.03, .14, .55), Roughness=.6), .005)
    for a, b, c, d in ((-1.5, -.6, -1.02, -.6), (-1.5, .4, -1.02, .4), (-1.5, -.6, -1.5, .4), (-1.02, -.6, -1.02, .4), (-1.5, -.05, -1.02, -.05), (-1.25, -.05, -1.25, .4)): wire([(a, b, z + .856), (c, d, z + .856)], .012, mat('line', Base_Color=(1, 1, 1)))
    block(-1.0, .1, z + .85, .1, 1.5, .04, plastic('tang', .3), .015); block(-1.0, -.7, z + .85, .4, .1, .05, plastic('tang', .3), .015)
    drum(-1.4, .95, z + .81, .16, .04, black()); wire([(-1.4, .95, z + .85), (-1.55, .95, z + 1.3), (-1.2, .8, z + 1.62)], .028, steel()); turned([(.24, -.2), (.1, .06), (.001, .061)], bulb(), (-1.17, .78, z + 1.6)); ball(.5, -.2, 2.2, .24, bulb(45)); wire([(.5, -.2, 2.4), (.5, -.2, 2.75)], .014, steel())
    drum(-.1, .1, z, .3, .05, steel()); drum(-.1, .1, z, .05, .45, steel()); drum(-.1, .1, z + .42, .34, .12, candy('tang'), .05); block(.18, .1, z + .6, .1, .6, .55, candy('tang'), .05); wire([(.1, .1, z + .5), (.22, .1, z + .7)], .03, steel())
    block(.95, 1.62, z, 1.6, .42, 1.9, cream(), .04)
    for i, zz in enumerate((.12, .72, 1.32)):
        slab(.22, 1.38, z + zz, 1.68, 1.50, z + zz + .48, mat('inside', Base_Color=(.60, .50, .36), Roughness=.6), .01); x = .3
        for j, (c, w, h) in enumerate(((('tang', .11, .38), ('sky', .09, .42), ('leaf', .13, .34), ('rose', .1, .4), ('grape', .12, .36)) * 2)[i * 2:i * 2 + 7 - i * 2]): slab(x, 1.32, z + zz + .02, x + w, 1.48, z + zz + .02 + h, candy(c), .015); x += w + .03
    block(1.1, -1.0, z, .8, .8, .1, candy('sky'), .04); 
    if ON[0]: import things; things.home0(1.05, -1.05, z + .1, .56)   # the white card model, built
    else: block(1.1, -1.0, z + .1, .62, .62, .42, mat('model', Base_Color=(.93, .92, .9), Roughness=.5), .02); block(1.0, -.95, z + .52, .36, .42, .34, mat('model', Base_Color=(.93, .92, .9), Roughness=.5), .02)
def dining():
    shell('wine', holes_x=[Polygon([(-.75, .28), (.75, .28)] + [(.75 * math.cos(t), 1.25 + .75 * math.sin(t)) for t in np.linspace(0, math.pi, 32)])], deep=.7); z = Z
    drum(.1, -.05, z, .5, .06, gold()); drum(.1, -.05, z, .1, .68, gold()); drum(.1, -.05, z + .68, 1.05, .09, stone(), .04)
    for a in range(5):
        t = a * 2 * math.pi / 5 + .55; x, y = .1 + 1.42 * math.cos(t), -.05 + 1.42 * math.sin(t); c = cloth((.98, .60, .30)); drum(x, y, z + .38, .3, .13, c, .06); drum(x, y, z, .04, .4, gold())
        P = [(x + .3 * math.cos(t + q), y + .3 * math.sin(t + q), z + .78) for q in np.linspace(-1.1, 1.1, 14)]; o = wire(P, .1, c); drum(.1 + .74 * math.cos(t), -.05 + .74 * math.sin(t), z + .77, .19, .025, candy((.9, .93, .95)), .01)
    turned([(.12, 0), (.17, .1), (.08, .28), (.1, .34)], candy('sky'), (.1, -.05, z + .77)); ball(.1, -.05, z + 1.22, .17, candy('leaf', .4))
    turned([(.62, -.28), (.58, -.1), (.16, .06), (.001, .061)], bulb(9), (.1, -.05, 2.35)); block(1.35, 1.62, z, .001, .001, .001, gold())
def garden():
    shell('leaf', walls=False, deep=.6, floor=mat('grass', Base_Color=(.30, .66, .16), Roughness=.8)); z = Z
    a = rr(-.1, -1.55, 1.6, .9, .35); sheet(a, 'z', z + .03, .10, stone(), .03); sheet(a.buffer(-.14), 'z', z + .06, .10, plastic('aqua', .5), .03)
    tree(-1.2, 1.15, z, 1.15); tree(-1.25, -1.25, z, .8, 'lime'); tree(1.2, 1.45, z, .62, 'lime')
    block(-.95, .0, z + .14, .62, 1.3, .1, cream(), .04); o = block(-.95, .72, z + .2, .62, .1, .55, cloth((.98, .72, .12)), .05); block(-.95, -.02, z + .24, .56, 1.2, .1, cloth((.98, .72, .12)), .05)
    drum(-.15, 1.35, z, .03, 1.5, cream()); turned([(.9, 0), (.45, .24), (.02, .42), (.001, .421)], candy('rose'), (-.15, 1.35, z + 1.25), 8, 20)
    for p in ((1.7, -1.7), (1.7, .2), (-.4, -1.7)): drum(*p, z, .04, .36, steel()); ball(*p, z + .42, .11, bulb())
    ball(.8, -.5, z + .18, .2, candy('tang'))
    if ON[0]:   # flowers
        g = np.random.default_rng(7)
        for k in range(46):
            x, y = g.uniform(-1.75, 1.75), g.uniform(-1.75, 1.75)
            if (-.25 < x < 1.72 and -1.68 < y < 1.02) or (-1.35 < x < -.55 and -.75 < y < .85): continue
            h = .16 + .2 * g.random(); c = candy(('rose', 'lemon', 'grape', 'tang')[g.integers(4)]); wire([(x, y, z), (x, y, z + h)], .015, candy('leaf')); ball(x, y, z + h, .09, c, .55); ball(x, y, z + h + .045, .038, candy('lemon'))
def stairs():
    shell('ice', holes_x=[rr(-1.2, .8, 1.2, 1.9, .5)], deep=1.); z = Z; p = plastic('rose', .6)
    for i in range(8): slab(-1.3, -1.45 + i * .37, z + i * .27, .5, -1.45 + (i + 1) * .37 + .08, z + i * .27 + .16, p, .05)
    wire([(.5, -1.45, z + .1), (.5, 1.5, z + 2.2)], .05, cream()); wire([(.5, -1.3, z + 1.0), (.5, 1.25, z + 2.85)], .045, gold())
    for i in range(0, 8, 2): wire([(.5, -1.27 + i * .37, z + .2 + i * .27), (.5, -1.27 + i * .37, z + 1.0 + i * .27)], .02, gold())
    ball(1.3, -.2, z + .24, .24, candy('sky')); plant(1.4, 1.35, s=1.2, pot=candy('lemon')); ball(1.2, .4, 2.2, .2, bulb(60)); wire([(1.2, .4, 2.3), (1.2, .4, 2.7)], .014, steel())
    if ON[0]:   # the architect, on her way up
        import things; k = len(bpy.context.scene.objects); things.me(); w = V((.2, -.12, Z + 1.02))
        for o in list(bpy.context.scene.objects)[k:]: o.scale = (.62,) * 3; o.location = V(o.location) * .62 + w
def garage():
    shell('rose', holes_y=[rr(-1.4, 1.1, 1.4, 1.95, .14)], deep=.6); z = Z; c = candy('sky', .12)
    block(0, -.1, z + .22, 1.45, 2.9, .42, c, .18); block(0, .1, z + .58, 1.28, 1.6, .46, plastic('ice', .6), .2); block(0, .1, z + .98, 1.12, 1.25, .07, c, .035)
    for x in (-.72, .72):
        for y in (-1.02, .85): o = drum(0, 0, -.1, .3, .2, black(), .05); o.rotation_euler = (0, math.pi / 2, 0); o.location = (x - .1, y, z + .28); o = drum(0, 0, 0, .15, .02, steel(), .008); o.rotation_euler = (0, math.pi / 2, 0); o.location = (x + .11, y, z + .28)
    for x in (-.45, .45): o = drum(0, 0, 0, .12, .05, bulb(), .02); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (x, -1.53, z + .46)
    block(0, -1.55, z + .22, 1.3, .1, .1, steel(), .04); drum(1.5, 1.45, z, .28, .7, candy('lemon'), .06); wire([(-1.2, 1.72, 2.12), (1.2, 1.72, 2.12)], .06, bulb(50))
def roof():
    p = plastic('roof', .26); t = Polygon([(-2.2, 0), (2.2, 0), (0, 1.75)]).buffer(-.12).buffer(.12)
    slab(-2.12, -2.12, 0, 2.12, 2.12, .2, p, .09)
    for s in (-1, 1):
        n = 9; a = math.atan2(1.72, 2.12)
        for i in range(n):
            u = (i + .5) / n; o = slab(-.14, -2.1, -.05, .14 if i < n - 1 else .16, 2.1, .06, p, .045); o.rotation_euler = (0, s * a, 0); o.location = (s * 2.12 * (1 - u), 0, .2 + 1.72 * u)
    sheet(Polygon([(-1.85, .18), (1.85, .18), (0, 1.68)]).difference(Point(0, .72).buffer(.3, 24)), 'y', -1.9, .14, cream(), .04); sheet(Point(0, .72).buffer(.27, 24), 'y', -1.9, .08, bulb(), .03)
    wire([(0, -2.1, 1.98), (0, 2.1, 1.98)], .1, p); block(-.95, 1.1, .9, .46, .46, 1.35, candy('rose'), .05); block(-.95, 1.1, 2.2, .58, .58, .12, cream(), .04)
    if ON[0]:   # somebody lit the fire
        for a, h, q in ((0, 2.5, .17), (.1, 2.78, .24), (-.04, 3.12, .31), (.16, 3.5, .24), (.3, 3.78, .15)): ball(-.95 + a, 1.1, h, q, mat('smoke', Base_Color=(.80, .80, .84), Roughness=.6), .9)

# ---------------------------------------------------- the four floors of the Maheshwari Residence, after Priyanka's renders
def oak(k=1.): return mat('oak', Base_Color=(.74 * k, .52 * k, .31 * k), Roughness=.45, Coat_Weight=.25, Coat_Roughness=.2)
def marble(a, b, scale=1.6, rough=.12):
    m = mat('marble', Roughness=rough, Coat_Weight=.6); n = m.node_tree; c = n.nodes.new('ShaderNodeTexCoord'); t = n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = scale; t.inputs['Detail'].default_value = 7; t.inputs['Distortion'].default_value = 2.2
    r = n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .36; r.color_ramp.elements[1].position = .62; r.color_ramp.elements[0].color = (*a, 1); r.color_ramp.elements[1].color = (*b, 1); e = r.color_ramp.elements.new(.5); e.color = (*[(x * .6 + y * .4) for x, y in zip(a, b)], 1); n.links.new(c.outputs['Object'], t.inputs['Vector']); n.links.new(t.outputs['Fac'], r.inputs[0]); n.links.new(r.outputs[0], n.nodes['Principled BSDF'].inputs['Base Color']); return m
def green(): return marble((.06, .20, .07), (.62, .72, .44), 1.3)
def flutes(axis, a, lo, hi, z0, z1, m, step=.13, r=.06):
    k = int((hi - lo) / step)
    for i in range(k + 1): q = lo + i * step; wire([(a, q, z0), (a, q, z1)] if axis == 'x' else [(q, a, z0), (q, a, z1)], r, m)
def wear(x, y, w, d, z=Z, m=None): return sheet(rr(x - w / 2, y - d / 2, x + w / 2, y + d / 2, min(w, d) * .24), 'z', z + .01, .02, m, .005)
def armchair(x, y, t, c, s=1.):
    z = Z; drum(x, y, z + .06, .42 * s, .34 * s, c, .1); wire([(x + .36 * s * math.cos(t + q), y + .36 * s * math.sin(t + q), z + .5 * s) for q in np.linspace(-1.75, 1.75, 20)], .15 * s, c)
def ground():
    """Pale oak, ivory stone, white rounded sofas, a two-tier oval table"""
    w = 1.55; arch = [rr(-1.05, .5, .55, 2.05, .06)]; shell('jade', holes_y=arch, holes_x=[rr(-.2, .28, 1.1, 1.95, .05)], floor=mat('ivory', Base_Color=(.90, .86, .79), Roughness=.25, Coat_Weight=.4)); z = Z; c = cloth((.95, .93, .90)); k = black()
    flutes('x', -1.76, -1.55, -.45, z, 2.3, oak(), .15, .07); flutes('y', 1.76, .75, 1.7, z, 2.3, oak(), .15, .07)
    for y in (-.2, .23, .67, 1.1): wire([(-1.86, y, z), (-1.86, y, 1.95)], .03, k)
    for q in (.28, .84, 1.4, 1.95): wire([(-1.86, -.2, q), (-1.86, 1.1, q)], .03, k)
    for x in (-1.05, -.52, .02, .55): wire([(x, 1.86, .5), (x, 1.86, 2.05)], .03, k)
    for q in (.5, 1.27, 2.05): wire([(-1.05, 1.86, q), (.55, 1.86, q)], .03, k)
    block(-.1, 1.22, z + .08, 2.5, .8, .36, c, .15); block(-.1, 1.52, z + .08, 2.5, .3, .78, c, .14)
    for x in (-.85, -.1, .65): block(x, 1.14, z + .4, .72, .6, .18, c, .08)
    block(.95, 1.32, z + .56, .4, .16, .36, cloth((.45, .62, .52)), .07); block(-1.1, 1.32, z + .56, .4, .16, .36, cloth((.88, .62, .55)), .07)
    wear(-.1, -.35, 2.6, 1.7, m=cloth((.86, .55, .42))); wear(-.1, -.35, 2.3, 1.4, z + .012, cloth((.94, .88, .78)))
    for h, s, x in ((.0, 1.0, -.15), (.2, .82, .02)): p = Point(0, 0).buffer(.62 * s, 40); import shapely.affinity as A; o = sheet(A.scale(p, 1.25, .72), 'z', 0, .16, stone(), .05); o.location = (x, -.35, z + .14 + h)
    drum(-.15, -.35, z, .3, .1, stone()); turned([(.09, 0), (.13, .08), (.06, .22)], candy('jade'), (.2, -.3, z + .43)); ball(-.25, -.42, z + .49, .07, wood())
    armchair(-1.2, -1.35, .75, c, 1.05); armchair(1.4, -1.0, 2.6, c, 1.05); block(-1.78, 1.45, 1.0, .05, .5, .8, k, .02); block(-1.74, 1.45, 1.05, .04, .4, .7, cloth((.92, .50, .30)), .02); ball(-1.72, 1.45, 1.42, .11, cloth((.96, .86, .66)), 1.2)
    drum(1.5, 1.5, z, .16, .04, gold()); wire([(1.5, 1.5, z), (1.5, 1.5, 1.6)], .025, gold()); ball(1.5, 1.5, 1.75, .21, bulb(44)); wire([(-1.7, 1.7, 2.36), (1.6, 1.7, 2.36)], .03, bulb(20))
def first():
    """Oak floor, stone table on a black base, burgundy and bronze, the long bronze chandelier and the bar behind"""
    shell('port', holes_x=[rr(-1.3, .5, .2, 2.0, .05)], floor=oak()); z = Z; br = mat('bronze', Base_Color=(.36, .16, .07), Metallic=1., Roughness=.25); k = black(); c = cloth((.55, .70, .62)); dark = marble((.10, .05, .04), (.42, .27, .19), 1.8)
    flutes('x', -1.76, .5, 1.5, z, 2.3, cloth((.88, .78, .66)), .12, .07)
    for y in (-1.3, -.8, -.3, .2): wire([(-1.86, y, .5), (-1.86, y, 2.0)], .025, k)
    for (a, b), (d, e) in zip(((-1.3, 1.25), (-.55, 1.25), (-.55, 1.25)), ((-.55, 2.0), (.2, 2.0), (.2, .5))): wire([(-1.84, a, b), (-1.84, d, e)], .016, br)
    block(.35, 1.62, z, 2.3, .36, 2.0, mat('burgundy', Base_Color=(.20, .015, .03), Roughness=.25, Coat_Weight=.6), .04)
    for i, h in enumerate((.95, 1.4)): slab(-.62, 1.40, z + h, 1.32, 1.46, z + h + .36, mat('in', Base_Color=(.62, .40, .22), Roughness=.6), .01); [turned([(.05, 0), (.055, .14), (.02, .19), (.02, .27)], (plastic('leaf', .3), plastic('tang', .3), plastic('honey', .3))[(j + i) % 3], (-.5 + j * .24, 1.33, z + h + .01)) for j in range(8)]; slab(-.62, 1.24, z + h - .04, 1.32, 1.46, z + h, br, .012)
    wire([(-.6, 1.36, z + 1.8), (1.3, 1.36, z + 1.8)], .025, bulb(40)); slab(-.76, 1.18, z, 1.46, 1.5, z + .8, dark, .04); slab(-.82, 1.1, z + .8, 1.52, 1.52, z + .87, stone(), .02)
    block(.05, -.4, z + .7, 2.2, 1.0, .1, stone(), .04); block(.05, -.4, z, .9, .5, .06, k, .02); block(.05, -.4, z, .34, .3, .72, k, .03)
    for x in (-.65, .05, .75):
        for s in (-1, 1): y = -.4 + s * .82; block(x, y, z + .32, .46, .42, .16, c, .07); block(x, y + s * .2, z + .4, .46, .1, .52, c, .05); [wire([(x + a, y + b, z), (x + a, y + b, z + .34)], .028, oak(.7)) for a in (-.17, .17) for b in (-.15, .15)]; drum(x, -.4 + s * .3, z + .8, .14, .02, candy((.9, .9, .88)), .008)
    turned([(.05, 0), (.1, .1), (.04, .22)], k, (.05, -.4, z + .8)); [wire([(.05, -.4, z + 1.0), (.05 + .16 * math.cos(a), -.4 + .16 * math.sin(a), z + 1.38)], .012, wood()) for a in range(6)]
    for i in range(15): wire([(-.65 + i * .1, -.4, 1.98), (-.65 + i * .1, -.4, 2.36)], .042, br)
    wire([(-.6, -.4, 1.99), (.7, -.4, 1.99)], .03, bulb(60)); armchair(1.35, -1.45, 2.2, c)
def second():
    """Green veined stone, fluted cream walls, a green sofa and the black glass pendants"""
    shell('leaf', holes_y=[], floor=mat('pale', Base_Color=(.86, .80, .68), Roughness=.4), deep=.7); z = Z; g = green(); cr = cloth((.93, .89, .80)); sg = cloth((.42, .55, .33)); k = black()
    flutes('x', -1.76, -1.75, 1.6, z, 2.36, mat('cream', Base_Color=(.90, .84, .72), Roughness=.5), .14, .066); slab(-1.72, -.95, 1.0, -1.62, .75, 2.1, g, .02); wire([(-1.6, -.9, 2.16), (-1.6, .7, 2.16)], .022, bulb(26))
    block(.35, 1.55, z, 2.9, .6, .76, oak(), .03); block(.35, 1.53, z + .76, 3.0, .66, .07, stone(), .02); slab(-1.1, 1.72, z + .83, 1.8, 1.8, 1.65, marble((.45, .32, .24), (.90, .80, .70), 3.), .01); block(.35, 1.68, 1.68, 2.9, .34, .62, mat('sage', Base_Color=(.17, .22, .12), Roughness=.35, Coat_Weight=.4), .03); flutes('y', 1.5, -.6, 1.3, 1.72, 2.02, plastic('ink', .4), .09, .03)
    block(1.42, 1.45, z, .7, .62, 1.75, steel(), .06); wire([(1.2, 1.1, z + .5), (1.2, 1.1, z + 1.4)], .022, k); wire([(-1.0, 1.5, 1.63), (1.0, 1.5, 1.63)], .022, bulb(22))
    q = rr(-.05, .05, 1.65, .85, .39); sheet(q, 'z', z + .38, .74, g, .05); sheet(q.buffer(.06), 'z', z + .78, .09, g, .03); turned([(.07, 0), (.17, .1), (.16, .1)], cream(), (.5, .45, z + .83)); [ball(.5 + .06 * math.cos(a * 2), .45 + .06 * math.sin(a * 2), z + .95, .065, candy('red')) for a in range(3)]
    for x in (.35, 1.25): drum(x, .45, 1.72, .15, .34, plastic('leaf', .35), .06); ball(x, .45, 1.86, .085, bulb(70)); wire([(x, .45, 2.05), (x, .45, 2.75)], .02, k)
    wear(-.35, -1.05, 2.0, 1.45, m=cloth((.95, .92, .86))); block(-1.2, -.55, z + .06, .75, 1.7, .32, cr, .13); block(-1.48, -.55, z + .06, .26, 1.7, .72, cr, .12); block(-.55, -1.62, z + .06, 1.8, .6, .32, sg, .13) if 0 else None
    [block(-1.12, y, z + .34, .56, .78, .16, cr, .07) for y in (-.96, -.14)]; block(-1.2, -1.55, z + .06, .75, .4, .56, sg, .14); block(-1.36, -.2, z + .5, .16, .4, .36, sg, .06); block(-.2, -1.0, z + .1, .95, .6, .16, k, .03); block(-.08, -1.0, z + .26, .8, .68, .07, stone(), .02); turned([(.06, 0), (.1, .1), (.05, .2)], candy('grape'), (-.05, -.95, z + .33)); plant(1.5, -1.35, s=1.25, pot=k)
def terrace():
    """The carved bar on its patterned plinth, stools with blue seats, a pergola and the plants"""
    d = mat('deck', Base_Color=(.34, .15, .06), Roughness=.35, Coat_Weight=.3); shell('aqua', walls=False, deep=.6, floor=d); z = Z; k = black(); br = gold()
    for i in range(12): slab(-1.78, -1.78 + i * .3, z + .002, 1.78, -1.78 + i * .3 + .27, z + .02, mat('deck', Base_Color=(.36 + .05 * (i % 3), .17 + .02 * (i % 3), .07), Roughness=.35, Coat_Weight=.3), .008)
    slab(-1.45, -1.2, z, 1.5, 1.25, z + .16, stone(), .02); im = tiles(); o = shop.obj('tile', [(-1.42, -1.17, z + .163), (1.47, -1.17, z + .163), (1.47, 1.22, z + .163), (-1.42, 1.22, z + .163)], [(0, 1, 2, 3)], im); u = o.data.uv_layers.new(); [setattr(l, 'uv', q) for l, q in zip(u.data, ((0, 0), (7, 0), (7, 6), (0, 6)))]
    z += .16; cv = mat('carved', Base_Color=(.42, .37, .31), Roughness=.75); block(.0, -.05, z, 1.9, .55, .82, cv, .04)
    for x in (-.62, 0, .62):   # the carving: a medallion, scrolls either side
        for r, w in ((.24, .045), (.14, .035)): wire([(x + r * math.cos(t), -.34, z + .42 + r * math.sin(t)) for t in np.linspace(0, 6.283, 30)], w, cv)
        ball(x, -.35, z + .42, .07, cv); [ball(x + .24 * math.cos(t), -.36, z + .42 + .24 * math.sin(t), .05, cv) for t in np.linspace(0, 5.5, 8)]
    slab(-1.12, -.5, z + .82, 1.12, .32, z + .91, k, .03); wire([(-.95, -.36, z + .78), (.95, -.36, z + .78)], .022, bulb(60)); block(1.18, .3, z, .42, 1.1, .82, cv, .04); block(1.18, .3, z + .826, .6, 1.25, .09, k, .03)
    for x in (-.8, 0, .8): drum(x, -.92, z, .17, .03, br); wire([(x, -.92, z), (x, -.92, z + .56)], .03, br); drum(x, -.92, z + .54, .19, .1, cloth((.05, .16, .42)), .04); wire([(x + .17 * math.cos(t), -.92 + .17 * math.sin(t), z + .82) for t in np.linspace(-2.6, -.5, 10)], .035, cloth((.05, .16, .42)))
    block(0, 1.0, z, 1.7, .22, 1.5, k, .02); slab(-.78, .86, z + .62, .78, .9, z + 1.42, mat('hatch', Base_Color=(.55, .22, .12), Roughness=.5), .01)
    for h in (.62, .9, 1.18): slab(-.8, .72, z + h, .8, .9, z + h + .03, wood(), .01); [turned([(.045, 0), (.05, .12), (.018, .17), (.018, .23)], plastic(('leaf', 'honey', 'tang', 'sky', 'rose')[int(j + h * 10) % 5], .3), (-.7 + j * .155, .8, z + h + .03)) for j in range(10)]
    wire([(-.75, .78, z + 1.46), (.75, .78, z + 1.46)], .025, bulb(40))
    for x, y in ((-1.62, -.2), (1.62, -.2), (1.62, 1.62), (-1.62, 1.62)): block(x, y, Z, .1, .1, 2.25, k, .02)
    for a in (-.2, 1.62): slab(-1.7, a - .05, 2.5, 1.7, a + .05, 2.6, k, .02)
    for i in range(9): slab(-1.7 + i * .415, -.3, 2.6, -1.7 + i * .415 + .05, 1.7, 2.67, k, .01)
    for x in (-.45, .1, .6): ball(x, .05, 1.98, .1, bulb(90)); wire([(x, .05, 2.05), (x, .05, 2.6)], .012, br)
    for x, y, s in ((-1.35, 1.35, 1.2), (1.4, 1.35, 1.1), (-1.4, .4, .8), (-1.4, -1.3, .9)):
        block(x, y, Z, .42 * s, .42 * s, .34, k, .03)
        for j in range(11): t = j * 2.4; r = (.18 + .1 * (j % 3)) * s; wire([(x, y, Z + .34), (x + r * .5 * math.cos(t), y + r * .5 * math.sin(t), Z + .34 + .5 * s), (x + r * 1.3 * math.cos(t), y + r * 1.3 * math.sin(t), Z + .34 + (.62 + .1 * (j % 2)) * s)], .032 * s, candy('leaf' if j % 2 else 'lime', .4))
def tiles():
    from PIL import ImageDraw
    f = pathlib.Path(tempfile.gettempdir()) / 'tile.png'
    if not f.exists():
        i = Image.new('RGB', (256, 256), (236, 230, 218)); d = ImageDraw.Draw(i); c = (38, 40, 48); [d.ellipse((x - 74, y - 74, x + 74, y + 74), outline=c, width=20) for x in (0, 256) for y in (0, 256)]; d.polygon([(128, 60), (152, 104), (196, 128), (152, 152), (128, 196), (104, 152), (60, 128), (104, 104)], fill=(178, 78, 48)); d.ellipse((112, 112, 144, 144), fill=(236, 230, 218)); i.save(f)
    m = mat('tile', Roughness=.3, Coat_Weight=.4); n = m.node_tree; t = n.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(str(f)); n.links.new(t.outputs[0], n.nodes['Principled BSDF'].inputs['Base Color']); return m

ROOMS = dict(living=living, kitchen=kitchen, bedroom=bedroom, bath=bath, study=study, dining=dining, garden=garden, stairs=stairs, garage=garage, roof=roof, m0=ground, m1=first, m2=second, m3=terrace)
def second_look(f):
    def go():
        ON[0] = True
        try: f()
        finally: ON[0] = False
    return go
AGAIN = ('living', 'kitchen', 'bedroom', 'bath', 'study', 'garden', 'stairs', 'roof')
for k in AGAIN: ROOMS[k + '-b'] = second_look(ROOMS[k])

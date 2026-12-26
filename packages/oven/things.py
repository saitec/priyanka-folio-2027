"""Everything that isn't a room: the arches, the cabinet, the plans, the crane, the town, the stairs and the small tools."""
from iso import *
from rooms import rr, pale, stone, tree, plant, rect, Point, Polygon, LineString
WORK = pathlib.Path(__file__).resolve().parents[2] / 'apps/web/work'
T = {}; OPT = {}
def thing(name, **o):
    def keep(f): T[name] = f; OPT[name] = o; return f
    return keep

# ---------------------------------------------------- seven arches, one inside the other
def arch(i):
    col = ('rose', 'tang', 'lemon', 'leaf', 'aqua', 'sky', 'grape')[i]; ro = 3.1 - i * .41; ri = ro - .36 if i < 6 else 0; leg = 1.25
    shape = lambda r: Polygon([(-r, 0), (r, 0)] + [(r * math.cos(t), leg + r * math.sin(t)) for t in np.linspace(0, math.pi, 72)])
    p = shape(ro).difference(shape(ri).buffer(0)) if ri else shape(ro)
    if ri: p = Polygon([(ro, 0)] + [(ro * math.cos(t), leg + ro * math.sin(t)) for t in np.linspace(0, math.pi, 72)] + [(-ro, 0), (-ri, 0)] + [(ri * math.cos(t), leg + ri * math.sin(t)) for t in np.linspace(math.pi, 0, 72)] + [(ri, 0)])
    sheet(p, 'y', 0, 1.15, plastic(col, .45), .09)
    if ri:
        for s in (-1, 1): sc = (ro + ri) / 2 * s; o = drum(0, 0, 0, .085, .04, steel(), .015); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (sc, -.57, .3)
        o = ball((ro + ri) / 2 * math.cos(1.2), -.0, leg + (ro + ri) / 2 * math.sin(1.2), .1, steel())
    else: ball(.32, -.62, 1.05, .09, gold())
for i in range(7): T[f'arch{i}'] = (lambda i=i: arch(i)); OPT[f'arch{i}'] = dict(px=100)

# ---------------------------------------------------- the crockery cabinet
def cup(x, y, z, c, r=.13): turned([(r * .6, 0), (r, .06), (r, r * 1.7), (r * .8, r * 1.7), (r * .8, .06)], candy(c), (x, y, z)); wire([(x + r, y, z + .17), (x + r + .09, y, z + .15), (x + r + .07, y, z + .07), (x + r - .01, y, z + .06)], .02, candy(c))
@thing('cab-body')
def cab():
    p = plastic('amber', .6); w = wood()
    slab(-2, .52, 0, 2, .66, 3.5, p, .06); slab(-2, -.6, 0, -1.86, .55, 3.5, p, .06); slab(1.86, -.6, 0, 2, .55, 3.5, p, .06); slab(-2, -.6, 3.36, 2, .6, 3.5, p, .06); slab(-2, -.6, 0, 2, .6, .14, p, .06); slab(-1.9, -.58, 1.52, 1.9, .55, 1.62, stone(), .03); slab(-1.9, -.5, 2.42, 1.9, .55, 2.48, plastic('ice', .8), .02)
    for x, c in ((-1.4, 'sky'), (-.95, 'rose'), (-.5, 'lemon')): cup(x, -.1, 1.62, c)
    turned([(.18, 0), (.3, .2), (.32, .42), (.14, .55), (.16, .68)], candy('aqua'), (.3, -.05, 1.62)); 
    for i in range(6): drum(1.2, -.05, 1.62 + i * .055, .33 - i * .012, .045, candy(('sky', (.93, .92, .9))[i % 2]), .015)
    for x, c in ((-1.3, 'grape'), (-.8, 'grape'), (.9, 'leaf'), (1.35, 'leaf')): turned([(.13, 0), (.02, .04), (.02, .28), (.15, .4), (.14, .62)], plastic(c, .3), (x, -.05, 2.48))
    turned([(.2, 0), (.34, .12), (.36, .2), (.33, .2)], gold(), (.1, 0, 2.48)); wire([(-1.8, -.35, 3.3), (1.8, -.35, 3.3)], .035, bulb(34))
    for x in (-1.75, 1.75): screw(x, -.4, 3.5, .08)
def drawer(i):
    def go():
        p = plastic('tang', .55); x = (-1.24, 0, 1.24)[i]; slab(x - .59, -.62, .2, x + .59, -.52, 1.46, p, .05); wire([(x - .24, -.62, 1.16), (x - .24, -.74, 1.16), (x + .24, -.74, 1.16), (x + .24, -.62, 1.16)], .035, steel())
        slab(x - .54, -.55, .24, x + .54, .42, .32, cream(), .02)
        for s in (-1, 1): slab(x + s * .5 - .03, -.55, .24, x + s * .5 + .03, .42, .8, cream(), .02)
        slab(x - .54, .36, .24, x + .54, .42, .8, cream(), .02)
        if i == 0: [cup(x + a, y, .34, c, .15) for a, y, c in ((-.22, -.25, 'sky'), (.2, -.25, 'lemon'), (-.22, .12, 'rose'), (.2, .12, 'leaf'))]
        if i == 1: [drum(x, -.08, .34 + k * .07, .37, .055, candy(('rose', (.93, .92, .9), 'sky')[k % 3]), .02) for k in range(7)]
        if i == 2: [wire([(x - .32 + k * .13, -.4, .42), (x - .32 + k * .13, .25, .42)], .03, (gold, steel)[k % 2]()) for k in range(6)]; [ball(x - .32 + k * .13, .25, .42, .065, (gold, steel)[k % 2]()) for k in range(6)]
    return go
for i in range(3): T[f'cab-d{i}'] = drawer(i); OPT[f'cab-d{i}'] = dict(shade=False, px=130)
@thing('cab-door', shade=False)
def door():
    slab(-1.86, -.70, 1.72, .02, -.62, 3.32, plastic('smoke', .36), .04)
    for k in range(9): wire([(-1.74 + k * .2, -.71, 1.8), (-1.74 + k * .2, -.71, 3.24)], .035, plastic('smoke', .36))
    block(-.08, -.75, 2.3, .05, .08, .5, steel(), .02)

# ---------------------------------------------------- her plans for the Nagesh house, printed on a slab
def plate(file, col):
    def go():
        W, L = 2.7, 2.7 * 1356 / 850; slab(-W / 2 - .16, -L / 2 - .16, 0, W / 2 + .16, L / 2 + .16, .3, candy(col, .12), .1, 7)
        im = bpy.data.images.load(tmp_png(file)); m = mat('plan', Roughness=.45, Coat_Weight=.4); n = m.node_tree; t = n.nodes.new('ShaderNodeTexImage'); t.image = im; n.links.new(t.outputs[0], n.nodes['Principled BSDF'].inputs['Base Color'])
        o = shop.obj('print', [(-W / 2, -L / 2, .312), (W / 2, -L / 2, .312), (W / 2, L / 2, .312), (-W / 2, L / 2, .312)], [(0, 1, 2, 3)], m); u = o.data.uv_layers.new()
        for l, q in zip(u.data, ((0, 0), (1, 0), (1, 1), (0, 1))): l.uv = q
        for x in (-1, 1):
            for y in (-1, 1): screw(x * (W / 2 + .02), y * (L / 2 + .02), .295, .1)
    return go
def tmp_png(f):
    p = pathlib.Path(tempfile.gettempdir()) / f'{f}.png'
    if not p.exists(): Image.open(WORK / f'{f}.webp').convert('RGB').save(p)
    return str(p)
for k, (f, c) in enumerate((('n_plan_g', 'tang'), ('n_plan_1', 'lemon'), ('n_plan_2', 'rose'))): T[f'plan{k}'] = plate(f, c); OPT[f'plan{k}'] = dict(px=170, samples=26)

# ---------------------------------------------------- the crane
@thing('crane-mast', px=110)
def mast():
    p = plastic('lemon', .5); block(0, 0, 0, 1.6, 1.6, .3, plastic('ink', .6) if 0 else candy('ink'), .1); z1 = 5.2
    for x in (-.24, .24):
        for y in (-.24, .24): slab(x - .06, y - .06, .3, x + .06, y + .06, z1, p, .03)
    for k in range(8):
        a, b = .4 + k * .6, 1.0 + k * .6
        for q in (((-.24, -.24, a), (.24, -.24, b)), ((.24, -.24, a), (.24, .24, b))): wire(q, .032, steel())
        for q in (((-.24, -.24, b), (.24, -.24, b)), ((.24, -.24, b), (.24, .24, b))): wire(q, .032, steel())
    block(0, 0, z1, .8, .8, .7, candy('tang'), .1); block(.42, -.1, z1 + .2, .06, .5, .36, plastic('sky', .5), .02); 
    for y in (-.18, .18): slab(-2.0, y - .05, z1 + .75, 4.6, y + .05, z1 + .85, p, .03)
    slab(-2.0, -.05, z1 + 1.15, 4.4, .05, z1 + 1.25, p, .03)
    for k in range(11): x = -1.9 + k * .58; wire([(x, -.18, z1 + .8), (x + .29, 0, z1 + 1.2), (x + .58, -.18, z1 + .8)], .026, steel())
    block(-1.6, 0, z1 + .1, .8, .6, .62, candy('ink'), .08); wire([(0, 0, z1 + 2.1), (4.3, 0, z1 + 1.25)], .025, steel()); wire([(0, 0, z1 + 2.1), (-1.9, 0, z1 + 1.25)], .025, steel()); slab(-.07, -.07, z1 + .7, .07, .07, z1 + 2.15, p, .03); ball(0, 0, z1 + 2.25, .13, bulb(20, (1, .2, .1)))
@thing('crane-load', px=110, shade=False)
def load():
    z1 = 5.2; block(3.4, 0, z1 + .62, .5, .56, .14, candy('tang'), .04)
    for y in (-.1, .1): wire([(3.4, y, 3.6), (3.4, y, z1 + .65)], .018, steel())
    drum(3.4, 0, 3.42, .14, .2, candy('tang'), .04); wire([(3.4 + .1 * math.cos(t), 0, 3.32 + .12 * math.sin(t)) for t in np.linspace(1.6, 5.6, 20)], .035, steel())
    for x, y in ((-.55, -.55), (.55, -.55), (.55, .55), (-.55, .55)): wire([(3.4, 0, 3.22), (3.4 + x, y, 2.5)], .016, steel())
    home0(3.4, 0, 1.3, .62)

# ---------------------------------------------------- the town
def win(x, y, z, w, h, face, l=22):
    if face == 'y': slab(x - w / 2, y - .03, z, x + w / 2, y + .02, z + h, bulb(l), .015)
    else: slab(x - .02, y - w / 2, z, x + .03, y + w / 2, z + h, bulb(l), .015)
def gable(x, y, z, w, d, h, m):
    q = Polygon([(-w / 2, 0), (w / 2, 0), (0, h)]).buffer(-.04).buffer(.04); o = sheet(q, 'y', y, d, m, .04); o.location = (x, y, z)
def home0(x=0, y=0, z=0, k=1., body='tang', top='rose'):
    block(x, y, z, 1.9 * k, 1.9 * k, 1.3 * k, plastic(body, .7), .1 * k); block(x, y, z + .1 * k, 1.5 * k, 1.5 * k, 1.0 * k, cream(), .04 * k); gable(x, y, z + 1.3 * k, 2.1 * k, 2.1 * k, 1.05 * k, plastic(top, .5)); s = y - .97 * k
    block(x - .35 * k, s, z + .06 * k, .42 * k, .06, .8 * k, candy('grape'), .02); win(x + .4 * k, s, z + .5 * k, .48 * k, .42 * k, 'y'); win(x + .97 * k, y - .4 * k, z + .5 * k, .4 * k, .42 * k, 'x'); win(x + .97 * k, y + .4 * k, z + .5 * k, .4 * k, .42 * k, 'x'); block(x + .5 * k, y + .4 * k, z + 1.6 * k, .28 * k, .28 * k, .8 * k, candy('ink'), .03)
@thing('home0', px=100)
def _(): home0()
@thing('home1', px=100)
def _():
    block(0, 0, 0, 2, 2, 1.1, plastic('sky', .6), .1); block(0, 0, .1, 1.6, 1.6, .85, cream(), .04); block(-.25, .25, 1.1, 1.5, 1.5, 1.0, plastic('lemon', .6), .1); block(-.25, .25, 1.15, 1.1, 1.1, .8, cream(), .04); win(-.45, -1.0, .32, .7, .5, 'y'); win(1.0, -.2, .3, .9, .5, 'x'); win(-.25, -.5, 1.4, .8, .42, 'y'); win(.5, .3, 1.4, .8, .42, 'x'); block(.45, -1.0, .06, .36, .06, .75, candy('rose'), .02); tree(.72, -.72, 1.1, .42)
@thing('home2', px=100)
def _():
    q = lambda r: Polygon([(-r, 0), (r, 0)] + [(r * math.cos(t), 1.5 + r * math.sin(t)) for t in np.linspace(0, math.pi, 48)]); sheet(q(1.0), 'y', 0, 1.9, plastic('leaf', .6), .1); sheet(q(.78), 'y', 0, 1.6, cream(), .05); sheet(q(.36).buffer(0), 'y', -.96, .08, candy('tang'), .03).scale = (1, .55, 1); win(0, -.97, 1.55, .5, .42, 'y'); win(.97, -.35, .7, .42, .55, 'x'); win(.97, .4, .7, .42, .55, 'x')
@thing('home3', px=100)
def _():
    for i, (c, w) in enumerate((('grape', 1.8), ('rose', 1.6), ('tang', 1.4))): block(0, 0, i * .95, w, w, .95, plastic(c, .6), .09); block(0, 0, i * .95 + .08, w - .35, w - .35, .78, cream(), .04); [win(x, -w / 2 - .0, i * .95 + .28, .38, .42, 'y') for x in (-.36, .36)]; [win(w / 2, y, i * .95 + .28, .38, .42, 'x') for y in (-.36, .36)]
    drum(.3, .3, 2.85, .28, .4, candy('ink'), .05); tree(-.35, -.3, 2.85, .34)
@thing('home4', px=100)
def _():
    slab(-1, -1, 0, 1, 1, .16, plastic('leaf', .6), .06); slab(-1, .1, .1, 1, 1, 1.4, plastic('rose', .6), .09); slab(-.85, .25, .15, .85, .85, 1.25, cream(), .04); slab(-1, -1, .1, -.2, .2, 1.0, plastic('lemon', .6), .09); win(.4, .1, .4, .7, .5, 'y'); win(1.0, .55, .4, .5, .5, 'x'); win(-.2, -.4, .32, .6, .4, 'x'); win(-.6, -1.0, .32, .4, .4, 'y'); tree(.5, -.5, .16, .6)
@thing('tower', px=100)
def _():
    block(0, 0, 0, 1.8, 1.8, 3.9, plastic('sky', .5), .12)
    for k in range(5): block(0, 0, .15 + k * .74, 1.45, 1.45, .1, cream(), .03); [block(a, b, .3 + k * .74, .3, .3, .18, bulb(16), .05) for a, b in ((-.4, -.4), (.4, -.4), (.4, .4))]
    block(0, 0, 3.9, 1.2, 1.2, .22, candy('ink'), .06)

# ---------------------------------------------------- fourteen years of stairs: a step, and what stands on it
HUE = ('sky', 'tang', 'rose', 'leaf', 'grape', 'lemon', 'aqua', 'honey', 'jade')
def step(i):
    def go(): h = .5 + i * .28; block(0, 0, 0, 2.7, 1.7, h, plastic(HUE[i], .7), .1); [(drum(x, 0, .1, .1, h - .3, steel(), .02) if h > .5 else None, spring(x, 0, .1, h - .15, .24, max(3, int(h * 5)), .03, steel()), drum(x, 0, .06, .34, .07, cream(), .02), drum(x, 0, h - .18, .34, .07, cream(), .02)) for x in (-.62, .68)]
    return go
for i in range(9): T[f'step{i}'] = step(i); OPT[f'step{i}'] = dict(px=110)
J = dict(px=250, shade=False)
@thing('job0', **J)
def cap():
    drum(0, 0, .0, .34, .32, candy('ink'), .05, .38); o = slab(-.55, -.55, 0, .55, .55, .07, candy('ink'), .03); o.location.z = .32; ball(0, 0, .41, .06, gold()); wire([(0, 0, .41), (.3, -.35, .41), (.5, -.52, .38), (.52, -.55, .05)], .025, gold()); drum(.52, -.55, -.12, .05, .2, gold(), .02)
@thing('job1', **J)
def coffee():
    turned([(.24, 0), (.36, .1), (.42, .55), (.37, .55), (.34, .46), (.001, .46)], candy((.93, .92, .9)), (0, 0, .06)); drum(0, 0, .48, .35, .03, mat('coffee', Base_Color=(.16, .06, .02), Roughness=.2), .01); drum(0, 0, 0, .58, .06, candy('tang'), .025); wire([(.38 + .2 * math.sin(t), 0, .34 - .16 * math.cos(t)) for t in np.linspace(.2, 2.9, 16)], .05, candy((.93, .92, .9)))
@thing('job2', **J)
def phonebox():
    r = candy('red'); block(0, 0, 0, .78, .78, .12, r, .03); [block(a, b, .1, .1, .1, 1.35, r, .02) for a in (-.32, .32) for b in (-.32, .32)]; block(0, 0, 1.4, .8, .8, .24, r, .05); ball(0, 0, 1.6, .36, r, .35); slab(-.24, -.42, 1.47, .24, -.39, 1.58, cream(), .01); slab(.39, -.24, 1.47, .42, .24, 1.58, cream(), .01)
    for z in (.42, .72, 1.02): slab(-.3, -.37, z, .3, -.33, z + .04, r, .01); slab(.33, -.3, z, .37, .3, z + .04, r, .01)
    slab(-.28, -.35, .12, .28, -.33, 1.4, plastic('ice', .8), .005); slab(.33, -.28, .12, .35, .28, 1.4, plastic('ice', .8), .005); ball(0, 0, 1.1, .14, bulb(40))
@thing('job3', **J)
def books():
    for i, (c, w, a) in enumerate((('grape', 1.0, .1), ('leaf', .92, -.12), ('tang', .8, .2))): o = slab(-w / 2, -w * .36, 0, w / 2, w * .36, .2, candy(c), .04); q = slab(-w / 2 + .04, -w * .36 - .01, .035, w / 2 + .01, w * .36 - .03, .165, cream(), .01); o.rotation_euler = q.rotation_euler = (0, 0, a); o.location.z = q.location.z = i * .205
    ball(.0, 0, .79, .2, candy('red'), .9); wire([(0, 0, .95), (.04, 0, 1.08)], .02, wood()); ball(.1, 0, 1.06, .07, candy('leaf'), .5)
@thing('job4', **J)
def flag(): home0(-.08, .05, 0, .5, 'lemon', 'grape'); wire([(.55, -.4, 0), (.55, -.4, 1.6)], .03, steel()); slab(.57, -.42, 1.15, 1.05, -.38, 1.55, candy('tang'), .02)
@thing('job5', **J)
def hexa():
    h = lambda r: Polygon([(r * math.cos(a * math.pi / 3 + math.pi / 6), r * math.sin(a * math.pi / 3 + math.pi / 6)) for a in range(6)]); s = sheet(h(.62).difference(h(.34)), 'z', .16, .3, plastic('aqua', .4), .05); q = sheet(h(.46).difference(h(.24)), 'z', .44, .26, plastic('grape', .5), .05); ball(0, 0, .72, .19, gold())
@thing('job6', **J)
def easel():
    slab(-.55, -.03, .35, .55, .03, 1.15, candy('leaf', .6), .02); slab(-.62, -.05, .28, .62, .05, .36, wood(), .02); slab(-.62, -.05, 1.12, .62, .05, 1.2, wood(), .02); slab(-.62, -.05, .3, -.54, .05, 1.2, wood(), .02); slab(.54, -.05, .3, .62, .05, 1.2, wood(), .02)
    for a, b in ((-.45, -.12), (.45, -.12), (0, .4)): wire([(a, 0 if b < 0 else .05, .35), (a * 1.15, b, 0)], .035, wood())
    k = mat('chalk', Base_Color=(1, 1, 1), Roughness=.9); wire([(-.3, -.04, .55), (-.3, -.04, .8), (0, -.04, 1.0), (.3, -.04, .8), (.3, -.04, .55), (-.3, -.04, .55)], .016, k)
@thing('job7', **J)
def flask():
    g = plastic('ice', .9); turned([(.45, 0), (.5, .06), (.13, .75), (.13, 1.05), (.17, 1.1)], g, smooth=30); turned([(.42, .05), (.44, .08), (.27, .40), (.001, .401)], candy('grape')); 
    for x, y, z, r in ((.05, 0, .55, .05), (-.05, .04, .7, .04), (.02, 0, .86, .035), (.06, -.02, 1.22, .06)): ball(x, y, z, r, candy('grape'))
@thing('job8', **J)
def site():   # a house on a pile of its drawings
    for a, b, h, c in ((-.2, 0, .13, (.05, .22, .75)), (.2, 0, .13, (.05, .22, .75)), (0, 0, .46, (.05, .22, .75))): wire([(a, -.62, h), (a, .62, h)], .17 if h > .2 else .15, mat('roll', Base_Color=c, Roughness=.5)); wire([(a, -.64, h), (a, .64, h)], .1, cream())
    home0(0, 0, .62, .34)
def hat():
    p = candy('lemon'); turned([(.55 * math.cos(t), .12 + .5 * math.sin(t)) for t in np.linspace(0, math.pi / 2, 24)], p, smooth=80); drum(0, 0, .06, .68, .07, p, .03); wire([(0, .53 * math.cos(t), .14 + .5 * math.sin(t)) for t in np.linspace(.1, math.pi - .1, 30)], .07, p); wire([(.2, .49 * math.cos(t), .14 + .47 * math.sin(t)) for t in np.linspace(.2, math.pi - .2, 30)], .035, p); wire([(-.2, .49 * math.cos(t), .14 + .47 * math.sin(t)) for t in np.linspace(.2, math.pi - .2, 30)], .035, p)

@thing('me', px=230)
def me():
    """A peg doll of an architect: long hair, a hard hat, a roll of drawings under her arm"""
    q = math.sqrt(.5); f = lambda r, a, z: (r * math.cos(a - math.pi / 4), r * math.sin(a - math.pi / 4), z)   # a = 0 faces the camera
    w = mat('skin', Base_Color=(.62, .33, .17), Roughness=.45, Coat_Weight=.3); hair = mat('hair', Base_Color=(.018, .010, .010), Roughness=.3, Coat_Weight=.6)
    turned([(.40, 0), (.44, .05), (.41, .32), (.25, .86), (.14, .98), (.001, .99)], candy('tang'), smooth=60); ball(0, 0, 1.24, .32, w)
    ball(-.07 * q, .07 * q, 1.27, .345, hair); o = turned([(.16, 0), (.27, .1), (.33, .45), (.28, .62)], hair, (-.13 * q, .13 * q, .72), smooth=60)
    ball(*f(.045, 0, 1.225), .315, w)
    for a in (-.33, .33): ball(*f(.352, a, 1.24), .032, black())
    wire([f(.362, a, 1.13 - .035 * math.cos(a * 5)) for a in np.linspace(-.22, .22, 9)], .013, mat('mouth', Base_Color=(.35, .03, .04)))
    for a in (-.62, .62): ball(*f(.31, a, 1.155), .05, mat('cheek', Base_Color=(.80, .22, .18), Roughness=.6), .7)
    y = candy('lemon'); turned([(.345 * math.cos(t), 1.42 + .27 * math.sin(t)) for t in np.linspace(0, 1.55, 20)], y, (-.03, .03, 0), smooth=80); drum(.03, -.03, 1.40, .40, .045, y, .02); wire([f(.35 * math.cos(t), 0, 1.44 + .27 * math.sin(t)) for t in np.linspace(.1, 1.5, 14)] , .05, y)
    a, b = f(.40, 1.15, .42), f(.40, -.95, .72); wire([a, b], .085, mat('roll', Base_Color=(.05, .22, .75), Roughness=.5)); wire([tuple(a[k] + (b[k] - a[k]) * t for k in range(3)) for t in (-.02, 1.02)], .055, cream()); wire([f(.36, t, .62 + .0 * t) for t in np.linspace(-1.3, 1.0, 12)], .075, candy('tang'))

# ---------------------------------------------------- what she does, one thing each
@thing('board', px=120)
def board():
    slab(-1.7, -1.3, 0, 1.7, 1.3, .2, plastic('honey', .6), .08); m = mat('print', Base_Color=(.02, .13, .60), Roughness=.6); slab(-1.45, -1.08, .2, 1.45, 1.08, .225, m, .005); k = mat('chalk', Base_Color=(1, 1, 1)); z = .232
    for q in ([(-1.1, -.7), (.5, -.7), (.5, .75), (-1.1, .75), (-1.1, -.7)], [(-1.1, .05), (-.4, .05)], [(-.05, .05), (.5, .05)], [(-.3, -.7), (-.3, -.25)], [(.5, -.7), (1.15, -.7), (1.15, .1), (.5, .1)]): wire([(*p, z) for p in q], .022, k)
    wire([(-.4 + .36 * math.cos(t), .05 + .36 * math.sin(t), z) for t in np.linspace(0, 1.57, 12)], .012, k)
    sheet(Polygon([(.1, -.9), (1.35, -.9), (1.35, .75)]).difference(Polygon([(.65, -.66), (1.1, -.66), (1.1, -.05)])), 'z', .34, .13, plastic('rose', .4), .04); o = wire([(-1.0, -.3, .36), (.2, .5, .42)], .07, candy('lemon')); ball(.2, .5, .42, .085, candy('rose')); wire([(-1.0, -.3, .36), (-1.14, -.39, .34)], .03, black())
@thing('chair', px=130)
def chair():
    c = plastic('tang', .5); sheet(rr(-.85, -.8, .85, .8, .35), 'z', .9, .22, c, .1); s = sheet(rr(-.85, 0, .85, 1.5, .4), 'y', .78, .22, c, .1); s.location.z = 1.0; s.rotation_mode = 'QUATERNION'
    for x in (-.65, .65):
        for y in (-.6, .65): wire([(x, y, .84), (x * 1.15, y * 1.2, 0)], .06, gold())
    block(.0, .42, 1.1, .9, .3, .62, cloth((.12, .45, .85)), .13)
    for x in (-.55, .55): spring(x, .55, 1.0, 1.35, .09, 4, .025, steel())
@thing('swatch', px=130)
def swatch(turn=25):
    for i, c in enumerate(('wine', 'tang', 'lemon', 'leaf', 'sky', 'grape')): q = rr(-.36, -.35, .36, 2.3, .16).difference(Point(0, 0).buffer(.12)); o = sheet(q, 'z', 0, .13, plastic(c, .32), .045); o.location = (0, 0, .1 + i * .145); o.rotation_euler = (0, 0, math.radians(62 - i * turn))
    drum(0, 0, 0, .11, 1.05, gold(), .03); drum(0, 0, .98, .2, .1, gold(), .04)
T['swatch-b'] = lambda: swatch(60); OPT['swatch-b'] = dict(px=130)
@thing('board-b', px=120)
def built(): board(); home0(-.35, -.1, .24, .72)   # the drawing, stood up
@thing('chair-b', px=130)
def turned_round():
    k = len(bpy.context.scene.objects); chair()
    for o in list(bpy.context.scene.objects)[k:]: o.matrix_world = mathutils.Matrix.Rotation(math.pi / 2, 4, 'Z') @ (mathutils.Matrix.Translation(o.location) @ o.rotation_euler.to_matrix().to_4x4() if o.rotation_mode != 'QUATERNION' else o.matrix_basis)
# a dovetail: the walnut half drops into the oak half
def tails(g=0): return [Polygon([(-.01, y - .13 - g), (.5 + g, y - .24 - g), (.5 + g, y + .24 + g), (-.01, y + .13 + g)]) for y in (-.5, .2, .8)]
def side(x0, x1): return Polygon([(x0, -.85), (x1, -.85), (x1, 1.05), (x0, 1.05)])
def grain(a, b):
    m = wood(a); t = m.node_tree; n = t.nodes; w = n.new('ShaderNodeTexWave'); c = n.new('ShaderNodeTexCoord'); r = n.new('ShaderNodeValToRGB'); w.bands_direction = 'Y'; w.inputs['Scale'].default_value = 2.2; w.inputs['Distortion'].default_value = 5; w.inputs['Detail'].default_value = 3
    r.color_ramp.elements[0].color = (*a, 1); r.color_ramp.elements[1].color = (*b, 1); t.links.new(c.outputs['Object'], w.inputs['Vector']); t.links.new(w.outputs['Fac'], r.inputs[0]); t.links.new(r.outputs[0], n['Principled BSDF'].inputs['Base Color']); return m
@thing('joint-a', px=130)
def joint_a():
    p = side(0, 2.0)
    for q in tails(.012): p = p.difference(q)
    sheet(p, 'z', .45, .9, grain((.80, .56, .30), (.62, .38, .17)), .03)
@thing('joint-b', px=130, shade=False)
def joint_b():
    p = side(-2.0, 0)
    for q in tails(): p = p.union(q)
    sheet(p, 'z', .45, .9, grain((.24, .10, .045), (.13, .05, .02)), .03)
@thing('pendant', px=130)
def pendant():
    drum(0, 0, 0, .85, .14, stone(), .05); wire([(0, .55, .1), (0, .55, 2.2)] + [(0, .55 - .75 * (1 - math.cos(t)) , 2.2 + .55 * math.sin(t)) for t in np.linspace(.1, 2.7, 24)], .06, gold()); turned([(.78, -.5), (.68, -.18), (.2, .12), (.12, .2), (.001, .21)], plastic('lemon', .5), (0, -.8, 2.25)); ball(0, -.8, 1.92, .3, bulb(30))
@thing('hat', px=130)
def bighat(): hat(); [setattr(o, 'scale', (1.8,) * 3) or setattr(o, 'location', o.location * 1.8) for o in bpy.context.scene.objects if o.type in ('MESH', 'CURVE') and o.name not in ('back', 'floor')]
@thing('bell-body', px=130)
def bell():
    drum(0, 0, 0, 1., .16, candy('ink'), .06); turned([(.84 * math.cos(t), .2 + .66 * math.sin(t)) for t in np.linspace(0, math.pi / 2 - .12, 24)], plastic('tang', .4), smooth=80); drum(0, 0, .16, .14, .5, steel(), .02)
@thing('bell-top', px=130, shade=False)
def belltop(): drum(0, 0, .84, .08, .24, steel(), .02); drum(0, 0, 1.05, .22, .12, candy('rose'), .05)
@thing('post', px=130)
def post():
    p = plastic('jade', .5); slab(-1.2, -.35, 0, 1.2, .35, 1.6, p, .12); slab(-.95, -.5, .3, .95, -.36, 1.3, cream(), .04); wire([(-.9, -.53, 1.24), (0, -.53, .72), (.9, -.53, 1.24)], .03, candy('rose')); o = ball(0, -.55, .74, .15, candy('red'))

# ---------------------------------------------------- what the town stands on: a plate with roads, trees and a few cars
def car(x, y, z, c, along):
    w, d = (.42, .84) if along == 'y' else (.84, .42); block(x, y, z + .07, w, d, .17, candy(c, .12), .07); block(x, y, z + .2, w * .78, d * .58 if along == 'y' else d * .78, .17, plastic('ice', .6), .06)
    for a in (-.3, .3):
        for b in (-.42, .42): p = (x + b * .42, y + a * .84) if along == 'y' else (x + a * .84, y + b * .42); ball(*p, z + .08, .075, black())
@thing('base', px=85, samples=36)
def base():
    d = 2.75; s = 2.5 * d + .3; slab(-s, -s, -.42, s, s, -.06, plastic('mint', .5), .16, 7); g = mat('ground', Base_Color=(.80, .90, .74), Roughness=.6); r = mat('road', Base_Color=(.40, .41, .47), Roughness=.6); w = mat('dash', Base_Color=(1, 1, 1), Roughness=.5)
    slab(-s + .2, -s + .2, -.08, s - .2, s - .2, -.03, r, .02)
    for i in range(5):
        for j in range(5): block((i - 2) * d, (j - 2) * d, -.05, 2.2, 2.2, .05, g, .024)
    for i in range(4):
        q = (i - 1.5) * d
        for k in range(22): a = -s + .5 + k * .62; slab(q - .02, a, -.03, q + .02, a + .26, -.024, w, .002); slab(a, q - .02, -.03, a + .26, q + .02, -.024, w, .002)
    for (i, j) in ((4, 4), (0, 4), (4, 0), (0, 0)):
        for a, b, k, c in ((-.5, .4, .8, 'leaf'), (.5, .5, .6, 'lime'), (.3, -.5, .7, 'leaf'), (-.6, -.5, .5, 'lime')): tree((i - 2) * d + a, (j - 2) * d + b, 0, k, c)
    for x, y, c, al in ((.5, -1.6, 'tang', 'y'), (-.5, 2.2, 'sky', 'y'), (1.5, -5.0, 'lemon', 'y'), (-1.5, -3.6, 'rose', 'y'), (.5, 4.9, 'grape', 'y')): car(x * d + (.0), y, -.03, c, al)
    for x, y, c in ((-4.4, -.5, 'rose'), (3.9, -1.5, 'sky'), (4.6, .5, 'lemon'), (-3.5, 1.5, 'tang')): car(x, y * d, -.03, c, 'x')

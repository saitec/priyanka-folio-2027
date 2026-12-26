"""Makes every model on the page: apps/web/models/*.webp and models.js, which says how big each one is and where it sits.

    uv venv oven && uv pip install --python oven/bin/python bpy==5.3.1 shapely pillow scipy scikit-image svgpathtools fonttools brotli
    oven/bin/python bake.py                 everything that isn't there yet (about an hour on four cores)
    oven/bin/python bake.py living home     only what starts with these, again
    oven/bin/python bake.py --again         everything, whether it's there or not
    oven/bin/python bake.py --half 0        half of the list, --half 1 the other half: two at once is quicker

-b is the same thing again with something in it opened, filled or built.
Everything is ray traced on white and again on black. What changes between the two is what you can see through it,
so a model sits right on a light page and on a dark one. -shade is its coloured shadow. -glow is its own lamps in a dark room."""
import json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import iso, rooms, things, real
OUT = HERE.parents[1] / 'apps/web/models'; OUT.mkdir(exist_ok=True); INFO = HERE / 'sizes'; INFO.mkdir(exist_ok=True)
ALL = {**{k: (f, dict(px=105, shade=False if k.endswith('-b') else 0)) for k, f in rooms.ROOMS.items()}, **{k: (f, things.OPT.get(k, {})) for k, f in things.T.items()}, **{k: (f, dict(px=130 if k[0] == 'j' else 115)) for k, f in real.R.items()}}
def pack():
    d = {p.stem: json.loads(p.read_text()) for p in sorted(INFO.glob('*.json'))}
    (OUT / 'models.js').write_text('// Written by packages/oven/bake.py. x, y: the middle of the picture from the model\'s own zero, y up. w, h: its size. All in metres of the model.\nexport default ' + json.dumps(d, separators=(',', ':')) + ';\n')
if __name__ == '__main__':
    a = sys.argv[1:]; names = list(ALL)
    again = '--again' in a; a = [q for q in a if q != '--again']; names = names[-12:] + names[:-12]
    if '--half' in a: h = int(a[a.index('--half') + 1]); names = names[h::2]; a = []
    for n in names:
        if a and not any(n.startswith(q) for q in a): continue
        if not a and not again and (INFO / f'{n}.json').exists(): continue
        f, o = ALL[n]; i = iso.bake(OUT, n, f, px=o.get('px', 110), samples=o.get('samples', 28), shade=o.get('shade', 0), glow=n in rooms.ROOMS or n.startswith(('home', 'tower', 'pendant', 'crane-load', 'cab-body', 'r_', 'j_')))
        (INFO / f'{n}.json').write_text(json.dumps({k: [float(q) for q in v] if isinstance(v, list) else float(v) for k, v in i.items()})); pack()

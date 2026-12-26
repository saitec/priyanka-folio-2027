"""Takes stray pure-red reflections out of a house's lamp layer. Run after baking home0: python glow.py ../../apps/web/models/home0-glow.webp"""
import sys, numpy as np
from PIL import Image
for f in sys.argv[1:]:
    a = np.asarray(Image.open(f).convert('RGBA')).astype(float); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    red = np.clip((r - 2.6 * np.maximum(g, b) - 20) / 60, 0, 1); a[..., 3] *= 1 - red; Image.fromarray(a.round().astype('uint8')).save(f, quality=90, method=6, exact=True)

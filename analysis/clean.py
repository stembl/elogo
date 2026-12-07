"""Build the clean (integer-exponent) version, compare with the original, write previews."""
import sys, json, math
import numpy as np
from PIL import Image
from scipy.optimize import minimize
sys.path.insert(0, sys.argv[1])
from elogo import NAMES, PHI, raster, lengths, sample, load_exponents

png, fit_json, out_json, prev_png = sys.argv[2:6]
leg = int(sys.argv[6]) if len(sys.argv) > 6 else 2
a = np.array(Image.open(png)); mask = a[..., 3] >= 128
f = json.load(open(fit_json)); B = f["L"]["t"]

CLEAN = dict(load_exponents()); CLEAN["hleg"] = leg


def L_of(exps):
    return {k: (0.0 if exps[k] is None else B * PHI ** exps[k]) for k in NAMES}


Lc = L_of(CLEAN)


def iou_at(o):
    m = raster(Lc, o[0], o[1], mask.shape)
    return (m & mask).sum() / (m | mask).sum()


best = max(((iou_at((f["ox"] + dx, f["oy"] + dy)), dx, dy)
            for dx in range(-8, 9, 2) for dy in range(-12, 13, 2)))
print("clean IoU vs original", best)
json.dump(dict(exps=CLEAN, L=Lc, B=B, iou=best[0], ox=f["ox"] + best[1], oy=f["oy"] + best[2]),
          open(out_json, "w"), indent=1)

# preview: original grey, fit red, clean blue
mf = raster(f["L"], f["ox"], f["oy"], mask.shape)
mc = raster(Lc, f["ox"] + best[1], f["oy"] + best[2], mask.shape)
img = np.full(mask.shape + (3,), 255, np.uint8)
img[mask] = (190, 190, 190)
for m, col in ((mf, (220, 40, 40)), (mc, (40, 90, 220))):
    edge = m & ~np.roll(m, 1, 0) | m & ~np.roll(m, 1, 1) | m & ~np.roll(m, -1, 0) | m & ~np.roll(m, -1, 1)
    img[edge] = col
Image.fromarray(img).resize((804, 804), Image.NEAREST).save(prev_png)

"""Fit the parametric E to the measured centerline; write lengths and exponents."""
import sys, json, math
import numpy as np
from PIL import Image
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
sys.path.insert(0, sys.argv[1])
from elogo import NAMES, PHI, sample, raster

png, ridge_npy, lm_json, out_json = sys.argv[2:6]
a = np.array(Image.open(png)); mask = a[..., 3] >= 128
r = np.load(ridge_npy); R = r[:, :2]
LM = json.load(open(lm_json))
t = LM["stroke_t"]

init = dict(t=t, H=310, W=191, Wb=194, xv=123, yv=120, xa=121, xb=132, yul=49, yll=82, xll=-1,
            htop=53, hleg=100, a1=30, b1=50, a2=60, b2=20, a3=15, b3=20, a4=20, b4=30,
            a5=40, b5=60, a6=40, b6=30)
free = [k for k in NAMES if k != "t"]
x0 = np.array([104.0, 46.0] + [init[k] for k in free])
treeR = cKDTree(R)


def unpack(x):
    L = dict(zip(free, x[2:])); L["t"] = t
    return x[0], x[1], L


def resid(x):
    ox, oy, L = unpack(x)
    C = sample(L, 120) + [ox, oy]
    d1, _ = cKDTree(C).query(R)          # ridge -> curve
    d2, _ = treeR.query(C[::3])          # curve -> ridge
    segs_end0 = np.array([L["W"] + ox, L["htop"] + oy])
    segs_end6 = np.array([L["Wb"] + ox, L["H"] - L["hleg"] + oy])
    caps = [3 * (segs_end0[1] + t / 2 - LM["ink_tophook_end"]),
            3 * (segs_end6[1] - t / 2 - LM["ink_bothook_end"])]
    return np.concatenate([d1, 0.5 * d2, caps])


sol = least_squares(resid, x0, diff_step=1e-3, max_nfev=4000)
# t from ink area: area = t * centerline length + pi t^2 / 4 (two round caps); then refit with it
_, _, L1 = unpack(sol.x)
P = sample(L1, 2000); Lc = np.linalg.norm(np.diff(P, axis=0), axis=1).sum()
t = float((-Lc + np.sqrt(Lc ** 2 + np.pi * mask.sum())) / (np.pi / 2))
print("t from area", round(t, 2), "px (distance-transform estimate", round(LM["stroke_t"], 2), ")")
sol = least_squares(resid, sol.x, diff_step=1e-3, max_nfev=4000)
ox, oy, L = unpack(sol.x)
m = raster(L, ox, oy, mask.shape)
iou = (m & mask).sum() / (m | mask).sum()
rr = resid(sol.x)[:len(R)]
print("rms ridge->curve px", float(np.sqrt((rr ** 2).mean())), "max", float(rr.max()), "IoU", float(iou))
exps = {k: math.log(L[k] / t, PHI) if L[k] > 0 else None for k in NAMES}
json.dump(dict(ox=ox, oy=oy, L=L, exps=exps, iou=float(iou), rms=float(np.sqrt((rr ** 2).mean()))),
          open(out_json, "w"), indent=1)
for k in NAMES:
    e = exps[k]
    print(f"{k:5s} {L[k]:8.2f}  e={e if e is None else round(e, 3)}")

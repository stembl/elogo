"""elogo: the golden E, built from one equation.

    L = t * PHI**n        PHI = (1 + sqrt 5) / 2

t is the stroke thickness (the base). Every length of the mark is t times a whole
power of PHI; the powers live in elogo.json. The centerline is 6 cubic Bezier
segments through 7 knots whose tangents are vertical or horizontal, so the only
numbers are knot positions and handle lengths.

Coordinates: y down, origin at the top-left of the centerline box.
"""
import json
from pathlib import Path

import numpy as np

PHI = (1 + 5 ** 0.5) / 2
ROOT = Path(__file__).resolve().parent
SPEC = ROOT / "elogo.json"

# Every length in the design, in order: (name, meaning).
DIMS = [
    ("t",    "stroke thickness (the base, n = 0)"),
    ("H",    "height of the centerline box"),
    ("W",    "width of the centerline box, to the top hook"),
    ("Wb",   "width to the leg"),
    ("xv",   "middle vertex: x"),
    ("yv",   "middle vertex: y (the top portion of the E)"),
    ("xa",   "top apex: x"),
    ("xb",   "bottom apex: x"),
    ("yul",  "upper-left turn: down from the top"),
    ("yll",  "lower-left turn: up from the bottom"),
    ("xll",  "lower-left turn: inset from the left (null = 0)"),
    ("htop", "top hook: drop from the top to the hook end"),
    ("hleg", "leg: rise from the bottom to the leg end"),
    ("a1", "handle: top hook end, upward"),
    ("b1", "handle: top apex, to the right"),
    ("a2", "handle: top apex, to the left"),
    ("b2", "handle: upper-left turn, upward"),
    ("a3", "handle: upper-left turn, downward"),
    ("b3", "handle: middle vertex, upward"),
    ("a4", "handle: middle vertex, downward"),
    ("b4", "handle: lower-left turn, upward"),
    ("a5", "handle: lower-left turn, downward"),
    ("b5", "handle: bottom apex, to the left"),
    ("a6", "handle: bottom apex, to the right"),
    ("b6", "handle: leg end, downward"),
]
NAMES = [d[0] for d in DIMS]


def load_exponents(path=SPEC):
    return json.loads(Path(path).read_text())["exponents"]


def lengths(t=1.0, exps=None):
    """Exponents -> lengths. A null exponent means length 0."""
    exps = load_exponents() if exps is None else exps
    return {k: (0.0 if exps[k] is None else t * PHI ** exps[k]) for k in NAMES}


def knots(L):
    P = np.array
    return [P([L["W"], L["htop"]]),            # K0 top hook end, tangent up
            P([L["xa"], 0.0]),                 # K1 top apex, tangent left
            P([0.0, L["yul"]]),                # K2 upper-left turn, tangent down
            P([L["xv"], L["yv"]]),             # K3 middle vertex, tangent down
            P([L["xll"], L["H"] - L["yll"]]),  # K4 lower-left turn, tangent down
            P([L["xb"], L["H"]]),              # K5 bottom apex, tangent right
            P([L["Wb"], L["H"] - L["hleg"]])]  # K6 leg end, tangent up


def segments(L):
    """Cubic Bezier segments [(p0, c0, c1, p1), ...]."""
    K0, K1, K2, K3, K4, K5, K6 = knots(L)
    P = np.array
    up, dn, lf, rt = P([0, -1.0]), P([0, 1.0]), P([-1.0, 0]), P([1.0, 0])
    return [
        (K0, K0 + up * L["a1"], K1 + rt * L["b1"], K1),
        (K1, K1 + lf * L["a2"], K2 + up * L["b2"], K2),
        (K2, K2 + dn * L["a3"], K3 + up * L["b3"], K3),
        (K3, K3 + dn * L["a4"], K4 + up * L["b4"], K4),
        (K4, K4 + dn * L["a5"], K5 + lf * L["b5"], K5),
        (K5, K5 + rt * L["a6"], K6 + dn * L["b6"], K6),
    ]


def sample(L, n=200):
    out = []
    for p0, c0, c1, p1 in segments(L):
        s = np.linspace(0, 1, n)[:, None]
        out.append((1 - s) ** 3 * p0 + 3 * (1 - s) ** 2 * s * c0 + 3 * (1 - s) * s ** 2 * c1 + s ** 3 * p1)
    return np.vstack(out)


def ink_box(L):
    """(x0, y0, x1, y1) of the stroked mark, round caps included."""
    pts = sample(L); h = L["t"] / 2
    (x0, y0), (x1, y1) = pts.min(0) - h, pts.max(0) + h
    return x0, y0, x1, y1


def path_d(L, ox=0.0, oy=0.0, k=1.0):
    f = lambda p: f"{ox + k * p[0]:.2f},{oy + k * p[1]:.2f}"
    segs = segments(L)
    d = "M" + f(segs[0][0])
    for p0, c0, c1, p1 in segs:
        d += f" C{f(c0)} {f(c1)} {f(p1)}"
    return d


def fit_in(L, x, y, w, h, fill=0.84):
    """Scale k and offset (ox, oy) that center the mark's ink box in a box, at `fill` of its limiting side."""
    x0, y0, x1, y1 = ink_box(L)
    k = fill * min(w / (x1 - x0), h / (y1 - y0))
    return k, x + w / 2 - k * (x0 + x1) / 2, y + h / 2 - k * (y0 + y1) / 2


def stroke_path(L, ox, oy, k, color, extra=""):
    return (f'<path d="{path_d(L, ox, oy, k)}" fill="none" stroke="{color}" stroke-width="{L["t"] * k:.2f}" '
            f'stroke-linecap="round" stroke-linejoin="round"{extra}/>')


def svg(L, size=512, color="#fff", bg=None, fill=0.84):
    """Standalone square SVG of the mark."""
    k, ox, oy = fit_in(L, 0, 0, size, size, fill)
    bgr = f'<rect width="{size}" height="{size}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}">'
            f'{bgr}{stroke_path(L, ox, oy, k, color)}</svg>\n')


def raster(L, ox, oy, shape, k=1.0, ss=4):
    """Boolean mask of the stroked mark (round caps) at scale k, offset (ox, oy). Needs Pillow."""
    from PIL import Image, ImageDraw
    h, w = shape
    im = Image.new("L", (w * ss, h * ss), 0)
    dr = ImageDraw.Draw(im)
    r = L["t"] / 2 * k * ss
    for x, y in sample(L, 400):
        X, Y = (ox + k * x) * ss, (oy + k * y) * ss
        dr.ellipse([X - r, Y - r, X + r, Y + r], fill=255)
    return np.array(im.resize((w, h), Image.BOX)) >= 128

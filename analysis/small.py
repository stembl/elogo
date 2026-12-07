"""Small-size examples: original vs clean (stroke t) vs clean (stroke t*phi), real pixels, enlarged."""
import sys, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, sys.argv[1])
from elogo import PHI, raster, sample

c = json.load(open(sys.argv[2])); png = sys.argv[3]; out = sys.argv[4]
orig = Image.open(png)
BG, FG = (26, 26, 25), (255, 255, 255)


def mark(L, px):
    """Raster the mark into a px*px tile, framed like the original (ink box ~84% of the tile)."""
    pts = sample(L); T = L["t"]
    x0, y0 = pts.min(0) - T / 2; x1, y1 = pts.max(0) + T / 2
    k = px * 0.84 / max(x1 - x0, y1 - y0)
    ox = px / 2 - k * (x0 + x1) / 2; oy = px / 2 - k * (y0 + y1) / 2
    ss = 8
    m = raster(L, ox * ss, oy * ss, (px * ss, px * ss), k=k * ss, ss=1)
    a = Image.fromarray((m * 255).astype(np.uint8)).resize((px, px), Image.BOX)
    return a


def tile_from_alpha(a):
    im = Image.new("RGB", a.size, BG); im.paste(Image.new("RGB", a.size, FG), mask=a); return im


def orig_at(px):
    a = orig.split()[3].resize((px, px), Image.BOX)
    return tile_from_alpha(a)


Lt = dict(c["L"]); Lp = dict(c["L"]); Lp["t"] = Lt["t"] * PHI
sizes = [64, 32, 24, 16]
cols = [("Original", orig_at), ("Clean, stroke t", lambda p: tile_from_alpha(mark(Lt, p))),
        ("Clean, stroke t·φ", lambda p: tile_from_alpha(mark(Lp, p)))]
CELL, PAD, LAB, TOP = 192, 18, 70, 34
W = LAB + len(cols) * (CELL + PAD); H = TOP + len(sizes) * (CELL + PAD)
sheet = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 15)
except Exception:
    font = ImageFont.load_default()
for j, (name, fn) in enumerate(cols):
    d.text((LAB + j * (CELL + PAD), 8), name, fill=(20, 20, 20), font=font)
for i, px in enumerate(sizes):
    y = TOP + i * (CELL + PAD)
    d.text((6, y + CELL // 2 - 8), f"{px} px", fill=(20, 20, 20), font=font)
    for j, (name, fn) in enumerate(cols):
        t = fn(px)
        big = t.resize((CELL, CELL), Image.NEAREST)
        sheet.paste(big, (LAB + j * (CELL + PAD), y))
        t.save(f"{out}_{j}_{px}.png")
sheet.save(out + ".png")
# also a large clean t*phi tile to check the counters stay open
tile_from_alpha(mark(Lp, 402)).save(out + "_tphi_402.png")
print("ok")

"""Build every output from elogo.json:  python3 build.py

dist/elogo_white.svg   white mark, transparent
dist/elogo_black.svg   black mark, transparent
dist/elogo_dark.svg    white on #1a1a19
dist/elogo_light.svg   black on white
docs/construction.svg  the construction drawing with its phi dimensions
docs/cover.svg         the cover print (see cover.py)
"""
from pathlib import Path

from elogo import PHI, ROOT, lengths, path_d, segments
import cover

FONT = 'font-family="Helvetica Neue, Helvetica, Arial, sans-serif"'
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def lab(base, n, x, y, size, anchor="middle", weight=500, color="#111", halo=None):
    """Text like t·φ³ with a real superscript (tspan), so it renders with any font."""
    h = (f' paint-order="stroke" stroke="{halo}" stroke-width="{size * .35:.1f}" stroke-linejoin="round"' if halo else "")
    sup = "" if n in (None, 1) else f'<tspan dy="{-size * .42:.1f}" font-size="{size * .66:.1f}">{str(n)}</tspan>'
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size:.1f}" font-weight="{weight}" text-anchor="{anchor}" '
            f'fill="{color}" {FONT}{h}>{base}{sup}</text>')


def dims(L, ox, oy, k, color, size, halo=None, gap=1.0):
    """Construction lines, knots and phi dimensions for the mark placed at (ox, oy) scale k."""
    t, H, W = L["t"], L["H"], L["W"]
    X = lambda x: ox + k * x
    Y = lambda y: oy + k * y
    g, m = [], size * 2.2 * gap
    ys = [0, t * PHI, t * PHI ** 3, H - t * PHI ** 2, H]
    xs = [0, t * PHI ** 3, W]
    for x in xs:
        g.append(f'<line x1="{X(x):.1f}" y1="{Y(0) - m:.1f}" x2="{X(x):.1f}" y2="{Y(H) + m * .7:.1f}" stroke="{color}" stroke-width="{size * .06:.2f}" stroke-dasharray="{size * .3:.1f} {size * .25:.1f}"/>')
    for y in ys:
        g.append(f'<line x1="{X(0) - m:.1f}" y1="{Y(y):.1f}" x2="{X(W) + m * .7:.1f}" y2="{Y(y):.1f}" stroke="{color}" stroke-width="{size * .06:.2f}" stroke-dasharray="{size * .3:.1f} {size * .25:.1f}"/>')
    sw = size * .07

    def arrow(x0, y0, x1, y1):
        return f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{color}" stroke-width="{sw:.2f}" marker-start="url(#ar)" marker-end="url(#ar)"/>'
    rx = X(W) + m * 1.1
    g += [arrow(rx, Y(0), rx, Y(t * PHI ** 3)), lab("t·φ", 3, rx + size * .4, (Y(0) + Y(t * PHI ** 3)) / 2 + size * .35, size, "start", color=color, halo=halo),
          arrow(rx, Y(t * PHI ** 3), rx, Y(H)), lab("t·φ", 4, rx + size * .4, (Y(t * PHI ** 3) + Y(H)) / 2 + size * .35, size, "start", color=color, halo=halo),
          arrow(rx + size * 4.2, Y(0), rx + size * 4.2, Y(H)), lab("H = t·φ", 5, rx + size * 4.6, Y(H / 2) + size * .35, size, "start", color=color, halo=halo)]
    lx = X(0) - m * 1.1
    g += [arrow(lx, Y(0), lx, Y(t * PHI)), lab("t·φ", None, lx - size * .4, Y(t * PHI / 2) + size * .35, size, "end", color=color, halo=halo),
          arrow(lx, Y(H - t * PHI ** 2), lx, Y(H)), lab("t·φ", 2, lx - size * .4, Y(H - t * PHI ** 2 / 2) + size * .35, size, "end", color=color, halo=halo)]
    ty = Y(0) - m * 1.1
    g += [arrow(X(0), ty, X(t * PHI ** 3), ty), lab("t·φ", 3, X(t * PHI ** 3 / 2), ty - size * .45, size, color=color, halo=halo),
          arrow(X(t * PHI ** 3), ty, X(W), ty), lab("t·φ", 2, X((t * PHI ** 3 + W) / 2), ty - size * .45, size, color=color, halo=halo)]
    by = Y(H) + m * 1.0
    g += [arrow(X(0), by, X(W), by), lab("W = t·φ", 4, X(W / 2), by + size * 1.25, size, color=color, halo=halo)]
    for p0, *_ in segments(L):
        g.append(f'<circle cx="{X(p0[0]):.1f}" cy="{Y(p0[1]):.1f}" r="{size * .2:.1f}" fill="#fff" stroke="{color}" stroke-width="{sw:.2f}"/>')
    K6 = (L["Wb"], H - L["hleg"])
    g.append(f'<circle cx="{X(K6[0]):.1f}" cy="{Y(K6[1]):.1f}" r="{size * .2:.1f}" fill="#fff" stroke="{color}" stroke-width="{sw:.2f}"/>')
    return "".join(g)


def marker(color, size):
    return (f'<marker id="ar" viewBox="0 0 8 8" refX="4" refY="4" markerWidth="{size * .5:.1f}" markerHeight="{size * .5:.1f}" '
            f'markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0,1 L7,4 L0,7" fill="none" stroke="{color}" stroke-width="1.3"/></marker>')


def construction(L):
    k, size = 2.0, 18
    W, H = 900, 820
    ox = (W - k * L["W"]) / 2 - 20; oy = 95
    d = path_d(L, ox, oy, k)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
            f'<defs>{marker("#111", size)}</defs><rect width="{W}" height="{H}" fill="#fff"/>'
            f'<path d="{d}" fill="none" stroke="#e4e4df" stroke-width="{L["t"] * k:.1f}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="#111" stroke-width="1.6"/>'
            + dims(L, ox, oy, k, "#111", size, halo="#fff")
            + lab("L = t·φ", "n", 40, H - 36, 34, "start", 700)
            + '</svg>\n')


def main():
    L = lengths(1.0)          # unit base: the SVGs scale freely
    out = ROOT / "dist"; out.mkdir(exist_ok=True)
    from elogo import svg
    files = {"elogo_white.svg": svg(L, color="#fff"), "elogo_black.svg": svg(L, color="#000"),
             "elogo_dark.svg": svg(L, color="#fff", bg="#1a1a19"), "elogo_light.svg": svg(L, color="#000", bg="#fff")}
    for n, s in files.items():
        (out / n).write_text(s)
    Lc = lengths(27.7)        # the original's stroke in px, for a drawing at a readable size
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "construction.svg").write_text(construction(Lc))
    (ROOT / "docs" / "cover.svg").write_text(cover.cover(Lc, dims, marker, lab))
    print("built:", ", ".join(list(files) + ["docs/construction.svg", "docs/cover.svg"]))


if __name__ == "__main__":
    main()

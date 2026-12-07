"""The cover print: a pop-art silkscreen of the E, laid out by its own equation.

The sheet is a golden rectangle (phi^6 x phi^5 units). It is cut into squares of
side phi^5, phi^4, ... phi^-1 units, spiralling inward, and each square is one
screen-printed panel of the mark at that scale: the same drawing, one step of
phi smaller each time. The largest panel carries the construction and the
equation. Each panel has a flat ground, a halftone screen, a colour layer printed
off-register, and the black key layer on top.
"""
from elogo import PHI, fit_in, stroke_path

SHEET_W = 1600
# (ground, off-register colour) per panel, largest first; last entry fills the leftover sliver.
INKS = [("#ffe11a", "#ff3e9a"),   # phi^5  yellow / pink   (construction panel)
        ("#ff3e9a", "#1fc8d6"),   # phi^4  pink / turquoise
        ("#1fc8d6", "#ff7a1a"),   # phi^3  turquoise / orange
        ("#ff7a1a", "#7b3fe4"),   # phi^2  orange / violet
        ("#9be22d", "#ff3e9a"),   # phi^1  lime / pink
        ("#7b3fe4", "#ffe11a"),   # phi^0  violet / yellow
        ("#ff2a2a", "#ffe11a"),   # phi^-1 red / yellow
        ("#1f4fff", None)]        # leftover sliver, cobalt
KEY = "#111"
GUT = 5


def squares():
    u = SHEET_W / PHI ** 6
    x, y, w, h = 0.0, 0.0, PHI ** 6 * u, PHI ** 5 * u
    out = []
    for i, n in enumerate(range(5, -2, -1)):
        s = PHI ** n * u
        side = ("left", "top", "right", "bottom")[i % 4]
        if side == "left":
            out.append((n, x, y, s)); x += s; w -= s
        elif side == "top":
            out.append((n, x, y, s)); y += s; h -= s
        elif side == "right":
            out.append((n, x + w - s, y, s)); w -= s
        else:
            out.append((n, x, y + h - s, s)); h -= s
    return out, (x, y, w, h), PHI ** 5 * u


def halftone(pid, s):
    p = max(s * .022, 4.0)
    return (f'<pattern id="{pid}" patternUnits="userSpaceOnUse" width="{p:.2f}" height="{p:.2f}" patternTransform="rotate(45)">'
            f'<circle cx="{p / 2:.2f}" cy="{p / 2:.2f}" r="{p * .2:.2f}" fill="#000" fill-opacity=".14"/></pattern>')


def panel(L, n, x, y, s, ground, off, defs, body, hero, dims, lab):
    pid = f"ht{n + 1}"
    defs.append(halftone(pid, s))
    xi, yi, si = x + GUT / 2, y + GUT / 2, s - GUT
    body.append(f'<rect x="{xi:.1f}" y="{yi:.1f}" width="{si:.1f}" height="{si:.1f}" fill="{ground}"/>'
                f'<rect x="{xi:.1f}" y="{yi:.1f}" width="{si:.1f}" height="{si:.1f}" fill="url(#{pid})"/>')
    if hero:
        k = 0.58 * si / L["H"]
        ox = xi + 0.52 * si - k * L["W"] / 2
        oy = yi + 0.14 * si
    else:
        k, ox, oy = fit_in(L, xi, yi, si, si, 0.78)
    d = si * 0.018
    body.append(stroke_path(L, ox + d, oy + d * .6, k, off, ' stroke-opacity=".92"'))
    body.append(stroke_path(L, ox - d * .25, oy - d * .2, k, KEY))
    if hero:
        size = si * 0.026
        body.append(dims(L, ox, oy, k, KEY, size, halo=ground, gap=1.15))
        body.append(lab("L = t·φ", "n", xi + si * .06, yi + si * .935, si * .075, "start", 800, KEY, halo=ground))
    elif si > 120:
        body.append(lab("φ", n, xi + si * .06, yi + si * .11, max(si * .07, 13), "start", 800, KEY))


def cover(L, dims, marker, lab):
    sq, rest, H = squares()
    defs, body = [marker(KEY, sq[0][3] * .026)], []
    for (n, x, y, s), (ground, off) in zip(sq, INKS):
        panel(L, n, x, y, s, ground, off, defs, body, n == 5, dims, lab)
    x, y, w, h = rest
    body.append(f'<rect x="{x + GUT / 2:.1f}" y="{y + GUT / 2:.1f}" width="{w - GUT:.1f}" height="{h - GUT:.1f}" fill="{INKS[-1][0]}"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SHEET_W} {H:.1f}" width="{SHEET_W}" height="{H:.0f}" '
            f'role="img" aria-label="The golden E, screen-printed in seven pop colours on squares of a golden rectangle, each one step of phi smaller; the largest shows the construction and L = t phi to the n">'
            f'<defs>{"".join(defs)}</defs><rect width="{SHEET_W}" height="{H:.1f}" fill="{KEY}"/>{"".join(body)}</svg>\n')

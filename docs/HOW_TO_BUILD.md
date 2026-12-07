# How to build the E

One equation sets every length:

    L = t · φⁿ        φ = (1 + √5) / 2 = 1.618…

t is the stroke thickness. n is a whole number from −1 to 5. Nothing else is free.

![construction](construction.svg)

## The ladder

| n | t · φⁿ (t = 1) | used for |
|--:|--:|---|
| 5 | 11.090 | height H |
| 4 | 6.854 | width W, bottom portion |
| 3 | 4.236 | top portion, vertex x, both apex x |
| 2 | 2.618 | lower-left turn, leg rise, 2 handles |
| 1 | 1.618 | upper-left turn, top hook drop, 5 handles |
| 0 | 1 | the stroke t, 4 handles |
| −1 | 0.618 | 1 handle (the tight upper-left turn) |

Each rung is φ times the one below it, and φⁿ + φⁿ⁺¹ = φⁿ⁺², so neighbouring rungs add up to the next one. That is why the top portion (φ³) and the bottom portion (φ⁴) make the height (φ⁵) exactly: the vertex sits at the golden section of the height.

## By hand (ruler and compass, or any drawing tool)

All lengths are measured on the **centerline** of the stroke. The ink reaches t/2 past it.

1. **Pick t.** Write down the ladder t·φ⁻¹ … t·φ⁵.
2. **Draw the box:** W = t·φ⁴ wide, H = t·φ⁵ tall. It is a golden rectangle (H ÷ W = φ). Put the origin at its top-left corner, y down.
3. **Draw three verticals:** x = 0, x = t·φ³ (that is W/φ), x = W.
4. **Draw five horizontals:** y = 0, y = t·φ, y = t·φ³ (that is H/φ²), y = H − t·φ², y = H.
5. **Mark the seven knots** where the lines cross. The pen travels K0 → K6:

   | knot | where | (x, y) | tangent there |
   |---|---|---|---|
   | K0 | top hook end | (W, t·φ) | vertical, heading up |
   | K1 | top apex | (t·φ³, 0) | horizontal, heading left |
   | K2 | upper-left turn | (0, t·φ) | vertical, heading down |
   | K3 | middle vertex | (t·φ³, t·φ³) | vertical, heading down |
   | K4 | lower-left turn | (0, H − t·φ²) | vertical, heading down |
   | K5 | bottom apex | (t·φ³, H) | horizontal, heading right |
   | K6 | leg end | (W, H − t·φ²) | vertical, heading up |

   Read off the grid: each hook ends level with its bowl's left turn; the top apex, the vertex and the bottom apex share one vertical; the bottom bowl is the top bowl stretched by φ.
6. **Join the knots with six cubic Bézier curves.** At each knot the two handles lie along its tangent. Handle lengths, each t·φⁿ:

   | segment | handle at the start | handle at the end |
   |---|---|---|
   | K0 → K1 | t (up) | t·φ (right of K1) |
   | K1 → K2 | t·φ² (left) | t·φ⁻¹ (above K2) |
   | K2 → K3 | t (down) | t (above K3) |
   | K3 → K4 | t (down) | t·φ (above K4) |
   | K4 → K5 | t·φ (down) | t·φ (left of K5) |
   | K5 → K6 | t·φ² (right) | t·φ (below K6) |

7. **Stroke the curve** with width t and round caps. Done.

The stroke stays t at every size: there is one drawing, scaled as a whole (owner, 2026-12-06).

## With the code

```sh
python3 build.py
```

`build.py` reads [`../elogo.json`](../elogo.json) and writes `dist/` (the mark, four colourways) and `docs/` (the construction drawing and the cover). Every number in the mark comes from `elogo.json`: change one exponent and that one length moves a full step of φ.

In Python:

```python
from elogo import lengths, svg
L = lengths(t=10)               # all 25 lengths for a 10-unit stroke
open("e.svg", "w").write(svg(L, size=512, color="#000"))
```

## Every length

| name | meaning | n | length (t = 1) |
|---|---|--:|--:|
| `t` | stroke thickness (the base, n = 0) | 0 | 1.000 |
| `H` | height of the centerline box | 5 | 11.090 |
| `W` | width of the centerline box, to the top hook | 4 | 6.854 |
| `Wb` | width to the leg | 4 | 6.854 |
| `xv` | middle vertex: x | 3 | 4.236 |
| `yv` | middle vertex: y (the top portion of the E) | 3 | 4.236 |
| `xa` | top apex: x | 3 | 4.236 |
| `xb` | bottom apex: x | 3 | 4.236 |
| `yul` | upper-left turn: down from the top | 1 | 1.618 |
| `yll` | lower-left turn: up from the bottom | 2 | 2.618 |
| `xll` | lower-left turn: inset from the left | – | 0 |
| `htop` | top hook: drop from the top to the hook end | 1 | 1.618 |
| `hleg` | leg: rise from the bottom to the leg end | 2 | 2.618 |
| `a1` | handle: top hook end, upward | 0 | 1.000 |
| `b1` | handle: top apex, to the right | 1 | 1.618 |
| `a2` | handle: top apex, to the left | 2 | 2.618 |
| `b2` | handle: upper-left turn, upward | −1 | 0.618 |
| `a3` | handle: upper-left turn, downward | 0 | 1.000 |
| `b3` | handle: middle vertex, upward | 0 | 1.000 |
| `a4` | handle: middle vertex, downward | 0 | 1.000 |
| `b4` | handle: lower-left turn, upward | 1 | 1.618 |
| `a5` | handle: lower-left turn, downward | 1 | 1.618 |
| `b5` | handle: bottom apex, to the left | 1 | 1.618 |
| `a6` | handle: bottom apex, to the right | 2 | 2.618 |
| `b6` | handle: leg end, downward | 1 | 1.618 |

Ink size for a given t: (W + t) wide by (H + t) tall = 7.854 t by 12.090 t.

# elogo

![The golden E, screen-printed on a golden rectangle cut into squares one step of φ apart](docs/cover.svg)

The owner's E mark, rebuilt so that every length comes from one equation:

    L = t · φⁿ        φ = (1 + √5) / 2

t is the stroke thickness, n a whole number. Height is t·φ⁵, width t·φ⁴, the top and bottom portions t·φ³ and t·φ⁴ (so the middle vertex sits at the golden section of the height), and every curve's knots and handles are steps on the same ladder.

## Use the mark

Ready-made SVGs in [`dist/`](dist/): [`elogo_white.svg`](dist/elogo_white.svg) and [`elogo_black.svg`](dist/elogo_black.svg) (transparent), [`elogo_dark.svg`](dist/elogo_dark.svg) (white on #1a1a19), [`elogo_light.svg`](dist/elogo_light.svg) (black on white).

## Build it

- **By hand or in any drawing tool:** [docs/HOW_TO_BUILD.md](docs/HOW_TO_BUILD.md), seven steps from one golden rectangle.
- **With the code:** `python3 build.py` regenerates `dist/` and the drawings in `docs/` from [`elogo.json`](elogo.json). Needs Python 3 and numpy.

## How it was derived

The mark was reverse-engineered from the logo the owner has used for years (the GitHub avatar, 402 px). The body of the original already sat on φ: height ÷ width 1.627, bottom ÷ top 1.596, stroke-based steps within 1 to 4%. The hooks, the left turns and the bottom apex did not. The clean version rounds every exponent to a whole number; it overlaps the original 81%. Measurements, method and the full error table: [docs/ANALYSIS.md](docs/ANALYSIS.md).

## Decisions

| | decision | date |
|---|---|---|
| Measure | on the stroke's centerline, everywhere | 2026-12-06 |
| Leg | rises t·φ², level with the lower-left turn | 2026-12-06 (owner) |
| Small sizes | no size rule: the stroke is t at every size | 2026-12-06 (owner) |

## Layout

| path | what |
|---|---|
| `elogo.json` | the spec: one exponent per length, and the decisions |
| `elogo.py` | the generator: exponents → lengths → Bézier path → SVG |
| `build.py` | writes `dist/` and `docs/construction.svg`, `docs/cover.svg` |
| `cover.py` | the cover print |
| `dist/` | the mark as SVG |
| `docs/` | how to build, the analysis, the drawings |
| `analysis/` | measurement and fit of the original: `sh analysis/run.sh` (needs numpy, scipy, Pillow) |

## The cover

A pop-art screen print laid out by the equation itself. The sheet is a golden rectangle, φ⁶ by φ⁵. It is cut into squares of side φ⁵, φ⁴, … φ⁻¹, spiralling inward, and each square is one panel of the mark at that scale: flat ground, halftone screen, a colour layer printed off-register and the black key on top. The largest panel carries the construction lines and the equation.

## License

Two parts ([LICENSE](LICENSE)): the code is MIT; the E mark itself (its design, `elogo.json`'s geometry, `dist/`, the drawings and images) is © 2026 stembl, all rights reserved. Read and learn from the method freely; don't use the mark as your own.

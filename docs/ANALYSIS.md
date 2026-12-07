# Analysis of the original

2026-12-06. Source: the GitHub avatar (largest copy served is 402 × 402 px), saved as [`analysis/data/original_402.png`](../analysis/data/original_402.png). Re-run everything with `sh analysis/run.sh` from the repo root.

## Method

1. **Mask:** the opaque white stroke (alpha ≥ 128).
2. **Centerline:** the ridge of the mask's distance transform (`measure.py`), with landmarks read off it (`landmarks.py`).
3. **Fit:** the generator in `elogo.py`, with every length free, fitted to the centerline by least squares (`fit.py`). The stroke t comes from ink area ÷ centerline length, allowing for the two round caps: **t = 27.75 px**. The fit retraces the original to **0.64 px RMS** (worst 2.4 px) and overlaps its filled shape at **IoU 0.957**.
4. **Exponents:** each fitted length divided by t, then log base φ. A whole number means the length is exactly on the ladder.
5. **Clean:** each exponent rounded to a whole number (`clean.py`). The clean mark overlaps the original at IoU 0.81 (leg φ², chosen) or 0.78 (leg φ³).

The uncertainty in t (±0.5 px) moves every exponent by about ±0.03. Ratios that don't involve t are unaffected.

![fit check: original grey, fit red, clean blue](fit_check.png)

## Lengths against t · φⁿ

Error is the length error against the nearest step: fits ≤ 3%, close ≤ 6%.

| Dimension | px | ÷ t | n (log φ) | nearest | error | verdict | clean |
|---|--:|--:|--:|--:|--:|---|--:|
| Stroke t | 27.7 | 1 | 0 | 1 | | base | 1 |
| Height | 310.8 | 11.20 | 5.02 | t·φ⁵ | +1.0% | fits | t·φ⁵ |
| Width (to top hook) | 191.1 | 6.89 | 4.01 | t·φ⁴ | +0.5% | fits | t·φ⁴ |
| Top portion (top to vertex) | 119.7 | 4.31 | 3.04 | t·φ³ | +1.9% | fits | t·φ³ |
| Bottom portion | 191.1 | 6.89 | 4.01 | t·φ⁴ | +0.5% | fits | t·φ⁴ |
| Middle vertex, x | 122.5 | 4.41 | 3.09 | t·φ³ | +4.2% | close | t·φ³ |
| Top apex, x | 120.9 | 4.36 | 3.06 | t·φ³ | +2.8% | fits | t·φ³ |
| Bottom apex, x | 129.8 | 4.68 | 3.21 | t·φ³ | +10.4% | doesn't fit | t·φ³ |
| Upper-left turn, from top | 48.9 | 1.76 | 1.18 | t·φ | +8.9% | doesn't fit | t·φ |
| Lower-left turn, from bottom | 82.6 | 2.98 | 2.27 | t·φ² | +13.7% | doesn't fit | t·φ² |
| Top hook drop | 53.9 | 1.94 | 1.38 | t·φ | +20.0% | doesn't fit | t·φ |
| Leg rise | 99.7 | 3.59 | 2.66 | t·φ³ | −15.2% | doesn't fit | t·φ² |
| Leg width | 193.6 | 6.98 | 4.04 | t·φ⁴ | +1.8% | fits | t·φ⁴ |

## Ratios that need no base

| Ratio | measured | nearest φ step | error | verdict |
|---|--:|--:|--:|---|
| Height ÷ width | 1.627 | φ = 1.618 | +0.5% | fits |
| Bottom ÷ top portion | 1.596 | φ = 1.618 | −1.4% | fits |
| Height ÷ top portion | 2.596 | φ² = 2.618 | −0.8% | fits |
| Vertex x ÷ width | 0.641 | φ⁻¹ = 0.618 | +3.7% | close |
| Bottom apex x ÷ width | 0.679 | φ⁻¹ = 0.618 | +9.9% | doesn't fit |
| Leg rise ÷ height | 0.321 | φ⁻² = 0.382 | −16.0% | doesn't fit |
| Leg rise ÷ top hook drop | 1.850 | φ = 1.618 | +14.3% | doesn't fit |
| Outer edges: height ÷ width | 1.489 | φ = 1.618 | −8.0% | doesn't fit |
| Outer edges: leg rise ÷ height | 0.379 | φ⁻² = 0.382 | −0.9% | fits |
| Outer edges: top hook drop ÷ height | 0.240 | φ⁻³ = 0.236 | +1.5% | fits |

## What the clean version changes

1. **One way of measuring.** The original's body is φ on the stroke's centerline; its hooks are φ on the outer edges. Both can't hold, because adding a stroke width to a φ length doesn't give a φ length. Clean: centerline everywhere, t the base.
2. **The leg** sat between two steps (t·φ^2.66). Clean: t·φ², so it ends level with the lower-left turn, the rule the top hook already nearly followed (5 px off).
3. **The bottom apex** drifted 10% right. Clean: top apex, vertex and bottom apex on one vertical, x = t·φ³ = W/φ.
4. **The top hook** dropped 20% past its step. Clean: t·φ, level with the upper-left turn.
5. **The left turns** were off-step (t·φ^1.18, t·φ^2.27). Clean: t·φ and t·φ², so the bottom bowl is the top bowl stretched by φ.
6. **Small misalignments:** the lower-left turn sat 1.8 px left of the upper, and the leg 2.6 px wider than the top hook. Clean: both turns on x = 0, both hooks on x = W.

## Small sizes

At 24 px and below the stroke renders under 2 px and greys out, in the original too. A thicker small-size cut (t·φ) was tried and not adopted: the stroke is t at every size.

![original, clean, clean with t·φ at 64, 32, 24 and 16 px](small_sizes.png)

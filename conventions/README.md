# Conventions

**Status: draft.** Settle these before adding geometry, because changing them later means changing every part. Items marked `TBD` need a decision.

## Units

| Quantity | Unit | Column suffix |
|---|---|---|
| Length | millimetre | `_mm` |
| Mass | gram | `_g` |
| Angle | degree | `_deg` |
| Force | newton | `_n` |
| Torque | newton-millimetre | `_nmm` |
| Temperature | degree Celsius | `_c` |

## Axes

Right-handed, viewed as if sitting in the aircraft:

- **X** points aft
- **Y** points to the right wing
- **Z** points up

## Datums

| Item | Origin |
|---|---|
| Whole aircraft | TBD |
| Wing | TBD |
| Control surface | TBD |
| Component | Its functional datum, such as a mating face or hole centre |

## Reference lines

| Term | Definition |
|---|---|
| Chord line | Straight line from the leading edge to the trailing edge |
| Hinge axis | The line the surface actually rotates about, not the hinge gap |
| Neutral | TBD |

## Clearances and tolerances

State clearance as **per side** or **total** every time.

| Fit | Clearance | Default basis |
|---|---|---|
| Press | TBD | TBD |
| Sliding | TBD | TBD |
| Free | TBD | TBD |

## Decisions needed

- Every `TBD` above
- Whether control horn position is measured from the chord line or the local skin

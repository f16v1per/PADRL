---
id: RULE-PRN-005
title: Skeletonize lightly loaded walls with a diamond lattice
type: rule
summary: Save weight in lightly loaded walls by cutting rounded diamond openings between the loaded areas, so the bars that remain brace the wall and print without supports.
tags: [skeletonize, lightening-holes, lattice, weight, supports, overhang]
status: draft
applies_when: FDM parts with walls that stand up from the bed and carry little load, such as servo boxes, trays, and equipment mounts. Not for wing skins, spars, wing boxes, motor mounts, or landing gear mounts
sources: ["experience: PADRL maintainer, for the idea of skeletonizing parts that are not heavily loaded", "reference: MakerVerse, Fused Deposition Modeling (FDM) Design Guide, 2024, hole shapes and fillets, https://www.makerverse.com/resources/the-fused-deposition-modeling-fdm-design-guide/", "reference: The General Thought Process of DfAM, section 4.1, manifold example, https://link.springer.com/chapter/10.1007/978-3-031-05863-9_4", "calculated: software strength estimates for five versions of COMP-SRV-001, inputs shown under Why"]
related: [COMP-SRV-001, RULE-PRN-001, RULE-PRN-004]                # IDs only
updated: 2026-12-28
evidence: []               # nothing printed yet
strength: consider
---
## Rule
Where a wall carries little load, consider cutting diamond-shaped openings in it to save weight:

- **Keep the loaded areas solid.** Leave the wall whole around screws, mounting plates, and glue joints, and cut only between them.
- **Point the diamonds up** as the part prints, with sides at 45°, so they need no supports.
- **Offset the rows** so the bars between the openings form an X that braces the wall.
- **Round the corners** by 1 mm to 3 mm, as in [RULE-PRN-001](fillet-stressed-corners.md).

![Three walls: large sharp windows, openings beside the mounts, and diamonds in the middle](diamond-lattice-in-light-walls-side-view.png)

*Illustration only. Shapes and sizes are not design recommendations.*

## Why
**Printing.** The top of a square or round opening in a standing wall is a flat ceiling, which can sag or need supports. A 45° roof holds itself up. The MakerVerse guide says a diamond can be almost any size, and advises rounding its corners. The design text listed under sources also cuts diamond or teardrop openings in walls to save weight without supports.

**Strength.** A wall between two mounts often works in shear, meaning one end tries to slide past the other. Diagonal bars carry that by pulling and pushing along their length. The upright bar between two rectangular windows has to bend instead, which is much weaker.

**Example, the servo box in COMP-SRV-001.** Software estimates of the safety factor:

| Version | Servo plates | Mass if solid | Safety factor | Where it would fail first |
|---|---|---|---|---|
| Sharp inside corners, no openings | 2.6 mm | 12.1 g | 2.1 | Edge of a servo plate |
| Rounded corners, no openings | 2.6 mm | 12.3 g | 2.3 | Servo screw hole |
| Two pointed slots per wall, 13 mm wide | 2.6 mm | 10.2 g | 1.7 | Corner of a slot |
| Diamonds, 12 mm with 3 mm bars | 2.6 mm | 11.2 g | 2.35 | Servo screw hole |
| Diamonds, 13 mm with 2.6 mm bars | 4 mm | 11.7 g | 3.0 | Edge of a servo plate |

- The slots became the weakest point. The diamonds did not.
- Putting 0.5 g back into the servo plates, where the load goes in, raised the estimate from 2.35 to 3.0.
- The final version is lighter and stronger than the first one, but it saves only about 0.4 g. On a small part the gain is small, so start with the largest lightly loaded walls.

**Inputs:** PETG-CF, 3 walls, 40% infill, 40 °C, and 1 hour of load. One servo pulls 20 N on its pushrod, and only the skin on the far side holds the box. These are estimates, not test results.

## Exceptions
**Heavily loaded parts.** Keep them solid unless a load test or a careful calculation says otherwise.

**Walls flat on the bed.** Any shape prints there, so diamonds are only one choice. Bars at 45° still brace the wall best in shear.

**A wall that bridges a gap.** Leave it whole, because openings interrupt the bridging lines.

**Skins in the airflow, and walls that seal or guide air.** Openings add drag or leaks.

**Small parts.** Each opening adds an outline that takes plastic and print time. If the slicer shows no real saving, leave the wall solid.

## How to check
1. Mark where loads enter and leave the part. No opening touches those areas.
2. View the part in its print orientation. Every opening in a standing wall has a roof of 45° or steeper, apart from its rounded tip.
3. Every opening has rounded corners.
4. Slice the part with and without the openings, and compare the filament used.
5. If the part's failure could cost the aircraft, compare a load test or strength estimate with and without the openings.

**Pass:** steps 1 to 3 are true, the slicer shows a real saving, and in step 5 the openings are not the weakest point.

## Open questions
- `TBD`: a recommended bar width and opening size, for example by wall thickness. The 13 mm openings and 2.6 mm bars are one example in a 1.5 mm wall.
- Do the rounded tips print cleanly? Each has a short, nearly flat section. Nothing here has been printed.
- Would a thinner solid wall save as much as a lattice, with less print time?

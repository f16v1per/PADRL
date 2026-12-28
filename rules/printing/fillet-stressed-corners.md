---
id: RULE-PRN-001
title: Fillet stressed internal corners
type: rule
summary: Round internal corners on loaded printed parts with a 1 mm to 3 mm fillet to help prevent cracks.
tags: [fillet, stress-concentration, crack, corner]
status: reviewed
applies_when: Loaded printed parts with internal corners, such as cradles, bulkhead edges, blocks, and brackets. Not for the corners between the web and flanges of an I-beam, which have their own guidance
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's twin-pusher canard design"]
related: [COMP-AIR-001, COMP-BAT-001, COMP-SRV-001, INTF-FUS-001, RULE-FUS-001, RULE-MM-001, RULE-PRN-004, RULE-PRN-005]
updated: 2026-12-28
strength: should
---
## Rule
Fillet internal corners on loaded printed parts with a small radius of 1 mm to 3 mm.

![A sharp internal corner and a filleted one, with the likely crack location marked](fillet-stressed-corners-corner-section.png)

*Illustration only. The sketch shows relative position, and its shapes and sizes are not design recommendations.*

## Why
A sharp internal corner concentrates stress, and in the maintainer's experience cracks start there. A small fillet spreads the stress over a larger area.

Examples from the maintainer's twin-pusher canard, all with a 2 mm radius: the edges of the cradles that hold the fuselage tubes, the edge where a bulkhead meets the skin, and the base of a screw block. Nothing here has been printed, load tested, or flown.

## Exceptions
**Mating corners.** A corner that another part must sit fully into may need to stay sharp, or the mating edge must be chamfered or rounded to clear the fillet.

**No room.** If 1 mm does not fit, use the largest radius that does.

**Unloaded corners.** Corners that carry no meaningful load may stay sharp.

## How to check
1. Find the internal corners on each part that carries load.
2. Measure the radius of each.
3. **Pass:** the radius is 1 mm to 3 mm, or the design documents which exception applies.

## Open questions
- The 1 mm to 3 mm range is from experience and has not been load tested.
- `TBD`: when to use 1 mm and when to use 3 mm, for example by wall thickness.

---
id: RULE-FUS-001
title: Keep bulkheads thin and thicken them only locally
type: rule
summary: Make bulkheads thin, and add a small block only where a screw or other point load needs material.
tags: [bulkhead, fuselage, weight, screw-block]
status: reviewed
applies_when: Printed fuselages, hatches, and fairings with internal walls
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's twin-pusher canard design"]
related: [RULE-PRN-001, RULE-SPAR-002]
updated: 2026-12-27
strength: should
---
## Rule
Keep bulkheads thin. Where a screw or insert needs more depth, add a small block at that point and leave the rest of the bulkhead thin.

![Side section of a thick bulkhead and a thin bulkhead with a local screw block](thin-bulkheads-local-blocks-side-section.png)

*Illustration only. The sketch shows relative position, and its shapes and sizes are not design recommendations.*

## Why
In the maintainer's experience, bulkheads help in some places but do not need to be thick. Extra thickness adds weight across the whole section when only one spot needs it.

Example: on the maintainer's twin-pusher canard, an 18 mm bulkhead was cut to 3 mm, with a 16 × 13 × 18 mm block where the hatch screw goes. The same approach was used on the matching hatch and to lighten a servo fairing. These sizes are an example, not a recommendation. Nothing here has been printed, load tested, or flown.

## Exceptions
**Loaded bulkheads.** A bulkhead that carries a large load, such as from a motor, landing gear, or wing, may need to be thicker. Document the load.

## How to check
1. View each bulkhead in side section.
2. Find where it is thickest, and what needs that thickness.
3. **Pass:** the extra thickness is limited to the area around a screw, insert, or other point load, or the design documents why the whole bulkhead is thick.

## Open questions
- `TBD`: a recommended bulkhead thickness, and whether it should depend on fuselage size or material.
- The strength of a local screw block on a 3 mm bulkhead has not been checked.

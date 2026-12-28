---
id: RULE-SRV-001
title: Size the servo bay for a class of servos
type: rule
summary: Leave spare room around the servo so builders can fit different servos of the same size class, route the wire from either side, and glue it in if they choose.
tags: [servo, servo-bay, mounting, wiring, glue, compatibility]
status: print-tested
applies_when: Printed servo bays in designs that other people will build, or where the exact servo may change
sources: ["experience: PADRL maintainer"]
related: [COMP-SRV-001, DATA-SRV-001, EXMP-SRV-001, RULE-AVI-002, RULE-CTRL-002, RULE-CTRL-007, RULE-GEAR-002]                # IDs only
updated: 2026-12-28
evidence: ["Established practice: general practice on RC aircraft, per the PADRL maintainer"]
strength: should
---
## Rule
Design the servo bay for a size class of servos, not for one model. Leave spare depth for a taller servo body, and spare width so the wire can leave from either side.

![Servo in an oversized bay, with the spare depth, side room, and wire marked](size-servo-bay-for-a-class-top-view.png)

*Illustration only. Simplified drawing, not to scale. Shapes and sizes are not design recommendations.*

## Why
Servos sold as the same size still differ in body height, wire position, and lug shape. A bay that fits one model exactly can force a builder to buy that model, or to cut the airframe.

The drawing is based on the servo bay of one printed aircraft. What that bay allows for:

| Feature | What it allows |
|---|---|
| Open space behind the servo body | Taller or shorter servo bodies |
| Open space on both sides of the body | The wire can leave from either side, and bend without being pinched |
| Room for adhesive around the body | The builder can glue the servo in instead of using screws |
| Lugs resting on two ledges | The ledges set the servo's position, so the body does not have to fit the bay |

The cost is a larger hole in the wing, which removes material and may need a stronger edge around the bay.

## Exceptions
**One fixed servo.** A design built around one specific servo can use a closer fit, for example where the wing is too thin for spare room. Name the servo in the design's documentation.

**Highly loaded structure.** Keep the bay small where a large opening would cut into a spar or another main load path.

## How to check
1. List at least two servos of the intended size class, with their body height, lug size, and wire position.
2. Place each one in the bay in CAD, with its lugs on the ledges.
3. **Pass:** every listed servo fits without changing the airframe, its wire can leave without a sharp bend, and its arm still lines up with the pushrod. Otherwise, the design names the one servo it needs.

## Open questions
- `TBD`: how much spare depth and width to leave for each servo size class. The example bay has not been measured.
- `TBD`: which screw hole spacings the ledges should allow for.
- Which adhesive holds the servo well but still lets it be removed?

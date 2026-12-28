---
id: EXMP-SRV-001
title: EMAX ES08MA II servo
type: example
summary: Reference geometry of the EMAX ES08MA II servo, for designing or checking a servo bay, mount, or linkage.
tags: [servo, emax, es08ma-ii, reference-geometry, mounting]
status: draft
applies_when: Designs that use the EMAX ES08MA II, or need a stand-in for a servo with the same body and screw spacing
sources: ["datasheet: EMAX, Mini Servo (ES08MAII) Series, ES08MA specifications drawing, supplied by the PADRL maintainer 2026-12-27", "measured: Claude (AI model), 2026-12-28, scaled from that drawing, for the sizes marked as scaled", "experience: PADRL maintainer, for choosing this servo"]
related: [COMP-SRV-001, DATA-SRV-001, RULE-SRV-001]                # IDs only
updated: 2026-12-28
evidence: []               # not checked against a real servo yet
---
## Requirements
Give the outside shape of the servo, accurately enough to design a bay, a mount, or a linkage around it.

## Entries used
DATA-SRV-001 holds the body size, mass, and torque. This entry adds the lugs, the shaft, and a CAD model.

## Design
![Dimensioned side and end views of the servo, and the CAD model](emax-es08ma-ii-servo-dimensions.png)

| File | Contents |
|---|---|
| [`model.sc`](model.sc) | SolidCraft model, with every size as a named parameter |
| [`model.script.json`](model.script.json) | Its build steps |
| [`emax-es08ma-ii-servo.step`](emax-es08ma-ii-servo.step) | For other CAD tools |
| [`emax-es08ma-ii-servo.stl`](emax-es08ma-ii-servo.stl) | Mesh, for test-fit prints |

**Datum:** the output shaft axis, at the underside of the lugs, which is the mounting face. X points from the shaft toward the far end of the body, Y points across the body, and Z points out along the shaft.

**Printed on the maker's drawing:**

| Parameter | Size | What it is |
|---|---|---|
| `body_length` | 23 mm | Body, along X |
| `body_width` | 11.5 mm | Body, along Y |
| `body_height` | 24 mm | Bottom of the body to the top of the gear housing |
| `lower_case_height` | 19.65 mm | Bottom of the body to the top of the case beside the gear housing |
| `lug_height` | 15 mm | Bottom of the body to the underside of the lugs |
| `screw_spacing` | 27.6 mm | Between the lug holes |

**Scaled from the drawing, so approximate:**

| Parameter | Size | What it is |
|---|---|---|
| `shaft_to_end` | 5.5 mm | Shaft axis to the near end of the body |
| `lug_length` | 31.5 mm | Overall, across both lugs |
| `lug_thickness` | 1.7 mm | Lugs |
| `lug_hole_diameter` | 2 mm | Lug holes |
| `housing_length` | 14.5 mm | Gear housing, along X |
| `shaft_diameter` | 4 mm | Output shaft |
| `shaft_height` | 27.5 mm | Bottom of the body to the end of the shaft |

**The drawing is not exactly to scale.** The printed sizes give scales that differ by up to about 8% between them. Allow about 0.5 mm of error on the scaled sizes, and about 1 mm on `shaft_height`.

**What the model leaves out:** the servo arm, the wire, the screws, and the rounded and slanted corners of the case. The gear housing is drawn as a plain block, so it is slightly larger than the real one. The lug holes are centered on the body.

**Servo arm:** the drawing shows a four-way arm. Two opposite arms have holes at about 6.5 mm and 10 mm from the shaft, scaled from the drawing.

## Results
`TBD`. The model has not been compared with a real servo.

## Lessons
- Take bay sizes from the printed dimensions. Use the scaled ones only to check that something clears.
- Leave room for the wire, which the drawing does not show.

## Open questions
- `TBD`: every scaled size, measured on a real servo. The shaft position and lug length matter most.
- `TBD`: where the wire leaves the case, and how much room it needs.
- `TBD`: shaft spline and arm screw size.

---
id: COMP-SPAR-001
title: Multimaterial I-beam
type: component
summary: Adjustable I-beam in one material with a skin strip in a second material on each flange, for use as example spar geometry.
tags: [i-beam, spar, fillet, multimaterial, parametric]
status: draft
applies_when: FDM multimaterial printing, I-beams at least 5 mm high and 5 mm wide, in any filament
sources: ["experience: PADRL maintainer, for the minimum sizes and fillet range", "measured: Claude (AI model), 2026-12-27, cross-sections of the mesh of the maintainer's existing wing spar design, for the default sizes", "calculated: fillet fit limit, inputs shown under Loads and limits"]
related: [RULE-MM-001, RULE-MM-002]     # IDs only
updated: 2026-12-27
parameters:
  height: {default: 13.5, min: 5, max: TBD, unit: mm, description: "Overall I-beam height, outer flange face to outer flange face, without the skin strips"}
  flange_width: {default: 10, min: 5, max: TBD, unit: mm, description: Width of both flanges and both skin strips}
  flange_thickness: {default: 0.9, min: TBD, max: TBD, unit: mm, description: Thickness of each flange}
  web_thickness: {default: 1.4, min: TBD, max: TBD, unit: mm, description: Thickness of the web}
  fillet_radius: {default: 1.5, min: "0.10 * min(height, flange_width)", max: "0.35 * min(height, flange_width), or the fit limit if smaller", unit: mm, description: Radius of the four web-to-flange fillets}
  length: {default: 95, min: TBD, max: TBD, unit: mm, description: Length along the span}
  skin_thickness: {default: 0.9, min: TBD, max: TBD, unit: mm, description: Thickness of each skin strip}
interfaces: []             # INTF IDs this entry uses
cad: {tool: SolidCraft, version: 0.75.0}   # version that last saved model.sc
print:
  process: FDM
  materials: []            # not specified, see Printing
  nozzle: {value: any, unit: mm}
  layer_height: {value: any, unit: mm}
  orientation: Not specified. Choose it for the printer and the aircraft part.
  supports: none           # none | required, with location
hardware: []               # DATA IDs and quantities
---
## Purpose
A starting point for an I-beam spar printed together with the skin it supports. It shows [RULE-MM-001](../../rules/multimaterial/i-beam-fillet.md) applied to real geometry.

It is an example, not a sized spar. Do not use the default sizes as a structural design. The skin strips are flat and stand in for a small area of wing skin. On a real wing, the flanges follow the skin.

## Geometry
![Dimensioned section and 3D view of the I-beam](preview.png)

| Parameter | Default (mm) | Basis for the default |
|---|---|---|
| `height` | 13.5 | Measured |
| `flange_width` | 10 | Measured |
| `flange_thickness` | 0.9 | Measured |
| `web_thickness` | 1.4 | Measured |
| `fillet_radius` | 1.5 | 15% of `flange_width`, within the RULE-MM-001 range |
| `length` | 95 | Measured |
| `skin_thickness` | 0.9 | Measured |

The measured values are rounded, and come from an existing swept wing spar. Its section was measured in the chordwise plane, and its length along the spar.

**Datum:** the center of the web at the inboard end, at half the I-beam height. X points aft across the flange, Y points along the beam to the right wing, and Z points up.

**Bodies:** `I-beam`, `Upper skin strip`, and `Lower skin strip`. All three share this coordinate system.

**Clearance:** none. The skin strips touch the flanges face to face, because the materials are printed together.

The section is the same above and below the X axis, and on both sides of the web. All four fillets use the same radius.

## Interfaces
Not applicable: the beam is example geometry with no standard interface. Each skin strip touches the full outer face of its flange. There is no mechanical lock between them, so they hold only by the bond between the two materials.

## Loads and limits
**Load direction:** the skin presses on the flanges along Z, and the web supports them.

**Allowable load:** `TBD`. **Temperature limit:** `TBD`. Both depend on the materials chosen.

**Known failure modes:** `TBD`. No part has been tested. RULE-MM-001 explains the stress concentration at the internal corners.

**Fillet fit limit:** `fillet_radius` cannot be larger than either of these:

- (`flange_width` − `web_thickness`) / 2, which is 4.3 mm at the default size
- (`height` − 2 × `flange_thickness`) / 2, which is 5.85 mm at the default size

If the radius is too large, SolidCraft reports an error on `Web-to-flange fillets` and leaves the corners **sharp**. The body is still a closed solid, so check the timeline before exporting.

## Printing
**Materials:** two, one for the I-beam and one for both skin strips. The filament types are not specified, because the geometry does not depend on them.

**Material boundary:** the flat outer face of each flange. The fillets are in the I-beam material.

**Files:** use `exports/multimaterial-i-beam.3mf` for multimaterial printing, because it keeps the bodies separate. The STL holds all three bodies without material information.

**Nozzle, layer height, walls, infill, and orientation:** not specified. Choose wall thicknesses and settings that suit your printer.

## Assembly
Not applicable: the three bodies are printed together as one part, with no hardware or adhesive.

## How to check
1. **Pass:** the SolidCraft timeline has no errors.
2. **Pass:** there are three closed bodies, and none of them overlap.
3. **Pass:** each skin strip touches its flange, with no gap.
4. **Pass:** `fillet_radius` meets RULE-MM-001 and the fillet fit limit.

The model was rebuilt at these sizes on 2026-12-27 in SolidCraft 0.75.0. All other parameters were at their defaults. This tests the geometry only, not strength or printing.

| Height × flange width (mm) | Fillet radius (mm) | Result |
|---|---|---|
| 13.5 × 10 (default) | 1, 1.5, 2, 3.5 | Pass |
| 5 × 5 (minimum) | 0.5, 0.75, 1 | Pass |
| 5 × 5 (minimum) | 1.75, 2 | **Fail:** larger than the 1.6 mm fit limit |
| 27 × 20 (twice the default) | 1, 2, 3, 7 | Pass |

This table tests whether the shape builds. Some of these radii are outside the RULE-MM-001 range for their size.

## Open questions
- `TBD`: maximum `height` and `flange_width`.
- `TBD`: minimum and maximum `flange_thickness`, `web_thickness`, `length`, and `skin_thickness`.
- `TBD`: allowable load, temperature limit, and known failure modes.
- The strength of the bond between the skin strips and flanges is untested.
- The spar used for the default sizes has fillets of about 1.1 mm at three corners, which is within the RULE-MM-001 range. The fourth is 0.5 mm to 0.6 mm, which is below it. Both were measured in the chordwise plane. It is not known whether the smaller fillet is intentional.
- Nothing has been printed or load tested.

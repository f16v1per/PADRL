---
id: COMP-CTRL-001
title: TPU sheet hinge
type: component
summary: Flat eight-sided TPU hinge that is glued into matching pockets in a wing and its control surface.
tags: [hinge, tpu, control-surface, aileron, ca-glue]
status: draft
applies_when: FDM printed wings and control surfaces thick enough for a 1.2 mm pocket on the hinge line. The example values come from a small flying wing.
sources: ["reference: Oliver C, Rifter, Sabre, Scimitar mini-sized FPV cruisers, RC Groups thread 4223695, https://www.rcgroups.com/forums/showthread.php?4223695-Rifter-Sabre-Scimitar-mini-sized-FPV-cruisers", "experience: PADRL maintainer, who built the aircraft, for the TPU material, the CA glue, the gluing order, and the fits working well", "measured: Claude (AI model), 2026-12-27, from the 3MF files of Oliver C's Scimitar v3 flying wing: Hinges TPU, Wing L 2, and Wing Ailerons", "reference: Oliver C, Scimitar 3 parts sheet, supplied with the design files, for print settings", "calculated: clearances, inputs shown under Geometry"]
related: [RULE-CTRL-009, INTF-CTRL-002, RULE-CTRL-010]                # IDs only
updated: 2026-12-27
parameters:
  hinge_chord: {default: 16, min: TBD, max: TBD, unit: mm, description: "Hinge size across the hinge line, along X"}
  hinge_span: {default: 19, min: TBD, max: TBD, unit: mm, description: "Hinge size along the hinge line, along Y"}
  hinge_thickness: {default: 0.8, min: TBD, max: TBD, unit: mm, description: "Hinge sheet thickness"}
  hinge_corner: {default: 6.5, min: TBD, max: TBD, unit: mm, description: "45 degree corner cut on the hinge"}
  pocket_depth: {default: 8.8, min: TBD, max: TBD, unit: mm, description: "Pocket depth from the hinge line, each side"}
  pocket_span: {default: 20.6, min: TBD, max: TBD, unit: mm, description: "Pocket size along the hinge line"}
  pocket_thickness: {default: 1.2, min: TBD, max: TBD, unit: mm, description: "Pocket height"}
  pocket_corner: {default: 6.7, min: TBD, max: TBD, unit: mm, description: "45 degree corner cut on the pocket"}
interfaces: []             # INTF IDs this entry uses
cad: {tool: SolidCraft, version: 0.75.0}   # version that last saved model.sc
print:
  process: FDM
  materials: []            # TPU, grade not recorded, no DATA row yet
  nozzle: {value: TBD, unit: mm}
  layer_height: {value: 0.2, unit: mm}
  orientation: Flat on the bed, so the layers bend together instead of peeling apart
  supports: none           # none | required, with location
hardware: []               # none
---
## Purpose
Joins a control surface to a wing with one flexible part and no pins. Several hinges along the hinge line share the load. The maintainer printed and built the Scimitar around October 2026 but has not flown it. They report that many others have.

Do not use it where the surface is too thin for the pocket, or where the surface has to come off without cutting the hinges.

## Geometry
**Credit:** the reference geometry comes from the Scimitar, designed by Oliver C and [published on RC Groups](https://www.rcgroups.com/forums/showthread.php?4223695-Rifter-Sabre-Scimitar-mini-sized-FPV-cruisers).

![Hinge in its pockets, the hinge as printed, and a section through the joint](preview.png)

*A and B show `model.sc`. C is drawn from the Scimitar. The gap between wing and aileron is assumed.*

**Datum:** the center of the hinge, on the hinge axis. X points aft, Y points to the right wing, and Z points up.

The corners are cut at 45 degrees. The pocket has the same shape, so the hinge centers itself as it slides in.

**Recommended fits.** The maintainer reports that these work well:

| Direction | Hinge | Pocket | Total clearance |
|---|---|---|---|
| Thickness | 0.8 mm | 1.2 mm | 0.4 mm |
| Along the hinge line | 19 mm | 20.6 mm | 1.6 mm |
| Across the hinge line | 16 mm, half in each side | 8.8 mm deep on each side | 1.6 mm |

The Scimitar's pockets vary slightly in depth: 8.3 mm to 8.8 mm in the wing, and 8.0 mm to 8.3 mm in the aileron. The model uses the deepest.

These differ from the 0.2 mm default in [`conventions/`](../../conventions/README.md). The larger gap leaves room for glue and lets a soft part slide in.

**CAD model:** `Hinge` is the part to print. `Pocket cutter` is the shape to cut from the wing and the surface.

## Interfaces
- **Wing:** half the hinge sits in a pocket in the trailing edge, glued through the hole described in RULE-CTRL-009.
- **Control surface:** the other half sits in a matching pocket in the leading edge.
- **Hinge line:** both edges are sloped on the top and bottom, so the surface can move both ways without hitting the wing.

## Loads and limits
The hinge carries the air load on the surface, and pull from the pushrod. Likely failures are the glue letting go, the TPU tearing at the hinge line, and stiffening if glue reaches the part that bends.

Allowable load, travel, number of bending cycles, and temperature limit: `TBD`.

## Printing
Print flat on the bed, without supports. The Scimitar prints nine at once, joined by thin strips that are cut away afterwards.

`exports/tpu-hinge.stl` holds one hinge. The STEP file also holds the pocket cutter. The designer's settings are 0.2 mm layers, 2 walls, 4 top and bottom layers, and 100% infill. TPU grade and nozzle size are `TBD`.

## Assembly
1. Cut the hinges apart and check that each one slides fully into its pockets.
2. Glue the hinges into the control surface with CA, one at a time. They do not have to line up with anything yet, so this side needs no glue holes. Keep glue off the part that bends.
3. Slide all the hinges into the wing pockets together. Set an even gap and check that the surface moves freely.
4. Put a few drops of CA into each glue hole in the wing. Let it set before moving the surface.

## How to check
1. Each hinge is centered on the hinge line, with about 8 mm in each side.
2. The surface reaches full travel both ways without the edges touching.
3. The TPU at the hinge line is still soft, with no hard glue on it.
4. A firm pull on the surface by hand does not move any hinge in its pocket.

**Pass:** all four are true.

## Open questions
- How many hinges does a surface need? The Scimitar uses three on an aileron about 225 mm long.
- `TBD`: gap between the wing and the control surface.
- `TBD`: minimum and maximum for every parameter.
- `TBD`: TPU grade and nozzle size.
- `TBD`: allowable load, travel, number of bending cycles, and temperature limit.

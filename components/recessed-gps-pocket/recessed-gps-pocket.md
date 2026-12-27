---
id: COMP-AVI-001
title: Recessed GPS pocket with a flush blank
type: component
summary: Round pocket that sets a puck-shaped GPS into the top skin, with a matching blank that fills the pocket when no GPS is fitted.
tags: [gps, avionics, pocket, blank, fuselage, optional-equipment]
status: draft
applies_when: FDM printed fuselages with a round, puck-shaped GPS on top. Both example designs are sized for a Here 3.
sources: ["experience: PADRL maintainer, for the 68 mm GPS diameter, the recessed fit, and the blank", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's twin-pusher canard design", "calculated: clearances and how far the GPS stands above the skin, inputs shown under Geometry", "measured: Claude (AI model), 2026-12-27, scaled from preview.png at 5.64 px/mm, for the screw, boss, and cable hole corner sizes", "calculated: skin_radius, inputs shown under Geometry"]
related: [RULE-AVI-001, RULE-AVI-002]                # IDs only
updated: 2026-12-27
parameters:
  gps_diameter: {default: 68, min: TBD, max: TBD, unit: mm, description: "Diameter of the GPS. 68 mm is the Here 3"}
  pocket_clearance: {default: 1.0, min: TBD, max: TBD, unit: mm, description: "Total clearance between GPS and pocket"}
  blank_clearance: {default: 0.5, min: TBD, max: TBD, unit: mm, description: "Total clearance between blank and pocket"}
  wall_thickness: {default: 1.4, min: TBD, max: TBD, unit: mm, description: "Pocket wall"}
  floor_thickness: {default: 1.2, min: TBD, max: TBD, unit: mm, description: "Pocket floor"}
  pocket_depth: {default: 19.7, min: TBD, max: TBD, unit: mm, description: "Skin to pocket floor, at the center"}
  skin_radius: {default: 120.4, min: TBD, max: TBD, unit: mm, description: "Radius of the outer skin across the fuselage, at the pocket"}
  screw_spacing: {default: 54, min: TBD, max: TBD, unit: mm, description: "Distance between the two blank screws, along Y"}
  screw_hole_diameter: {default: 3.4, min: TBD, max: TBD, unit: mm, description: "Screw hole through the blank"}
  screw_seat_height: {default: 14.3, min: TBD, max: TBD, unit: mm, description: "Pocket floor to the underside of the screw head"}
  head_recess_diameter: {default: 6.4, min: TBD, max: TBD, unit: mm, description: "Recess for the screw head in the blank"}
  insert_hole_diameter: {default: 4, min: TBD, max: TBD, unit: mm, description: "Hole for the heat-set insert"}
  insert_hole_depth: {default: 5.8, min: TBD, max: TBD, unit: mm, description: "Insert hole depth, from the top of the floor"}
  boss_diameter: {default: 9, min: TBD, max: TBD, unit: mm, description: "Boss around each insert"}
  boss_depth: {default: 6.2, min: TBD, max: TBD, unit: mm, description: "Top of the floor to the bottom of the boss"}
  cable_hole_x: {default: 27, min: TBD, max: TBD, unit: mm, description: "Cable hole center, aft of the pocket center"}
  cable_hole_length: {default: 14, min: TBD, max: TBD, unit: mm, description: "Cable hole size along Y"}
  cable_hole_width: {default: 10, min: TBD, max: TBD, unit: mm, description: "Cable hole size along X"}
  cable_hole_corner_radius: {default: 2, min: TBD, max: TBD, unit: mm, description: "Corner radius of the cable hole"}
interfaces: []             # INTF IDs this entry uses
cad: {tool: SolidCraft, version: 0.75.0}   # version that last saved model.sc
print:
  process: FDM
  materials: []            # not specified, see Printing
  nozzle: {value: TBD, unit: mm}
  layer_height: {value: TBD, unit: mm}
  orientation: Blank prints flat face down. The pocket follows the fuselage it is part of.
  supports: TBD            # none | required, with location
hardware: []               # no DATA rows yet, see Assembly
---
## Purpose
Sets a round GPS into the top skin so it sits mostly flush, and lets the same aircraft fly without one. The blank fills the pocket and follows the skin.

The maintainer wanted the GPS close to flush, and the blank for flying without it. Do not use the pocket where the fuselage top is too narrow or too tightly curved for the GPS (see the canard below).

The maintainer confirmed that the Here 3 is 68 mm across, and both designs use that. For any other GPS, measure the unit and change `gps_diameter`.

## Geometry
![Sections and plan views of the pocket on both aircraft](preview.png)

*Drawn to scale from the CAD models of the two aircraft, not from `model.sc`. Skin thickness is schematic.*

**Datum:** the center of the pocket floor, on its top face. X points aft, Y points to the right wing, and Z points up.

Header defaults are the EDF jet's values. Except for the GPS diameter, these were chosen by an AI model while drawing each design. They are **examples, not recommendations**.

| Parameter | 80 mm EDF jet | Twin-pusher canard |
|---|---|---|
| `gps_diameter` | 68 mm | 68 mm |
| `pocket_clearance` | 1.0 mm (Ø69.0 pocket) | 1.4 mm (Ø69.4 pocket) |
| `blank_clearance` | 0.5 mm (Ø68.5 blank) | 0.5 mm (Ø68.9 blank) |
| `wall_thickness` | 1.4 mm | 1.8 mm |
| `floor_thickness` | 1.2 mm | 2.0 mm |
| `pocket_depth` | 19.7 mm | 18.0 mm |
| `screw_spacing` | 54 mm | Not used, the blank is taped |
| `cable_hole_x` | 27 mm | 26 mm |
| `cable_hole_length` × `cable_hole_width` | 14 × 10 mm | 19 × 9 mm slot |

**CAD model:** `model.sc` has two bodies in one coordinate system, `Pocket` and `Blank`, at the EDF jet's sizes. It leaves out the fuselage skin and the GPS. To use it, cut an opening in the fuselage and join `Pocket` to the skin and the internal structure.

These parameters are only in the CAD model:

| Parameter | Default | Basis |
|---|---|---|
| `skin_radius` | 120.4 mm | Calculated, see below |
| `screw_hole_diameter` | 3.4 mm | Scaled from the preview |
| `screw_seat_height` | 14.3 mm | Scaled from the preview |
| `head_recess_diameter` | 6.4 mm | Scaled from the preview |
| `insert_hole_diameter` | 4 mm | EDF jet, see Assembly |
| `insert_hole_depth` | 5.8 mm | EDF jet, see Assembly |
| `boss_diameter` | 9 mm | EDF jet, see Assembly |
| `boss_depth` | 6.2 mm | Scaled from the preview |
| `cable_hole_corner_radius` | 2 mm | Scaled from the preview |

Values scaled from the preview are good to about 0.2 mm.

**Skin shape:** the tops of both bodies follow one circular arc across the fuselage, and are straight along X. The jet's real skin is not an exact arc. The radius comes from the flushness table below: 34 mm out, the skin is 1.4 + 16 − 2.6 = 14.8 mm above the floor, which is 4.9 mm lower than at the center. The radius is (34² + 4.9²) / (2 × 4.9) = 120.4 mm. The same method gives 52.8 mm for the canard. For a skin that curves along X or is not an arc, trim both bodies to the real skin instead.

The clearances differ from the 0.2 mm default in [`conventions/`](../../conventions/README.md). They are the designs' own choices.

**How flush the GPS sits** depends on how curved the skin is:

| | 80 mm EDF jet | Twin-pusher canard |
|---|---|---|
| GPS height used | 16 mm | 16.6 mm |
| Bottom of the GPS above the floor | 1.4 mm | 0.5 mm |
| At the center | 2.3 mm below the skin | 0.9 mm below the skin |
| At the left and right edges, 34 mm out | 2.6 mm above the skin | 11.5 mm above the skin |

The edge values ignore the GPS's rounded top edge, so the real step is smaller. The canard's fuselage is only 96 mm wide with a round top, so its GPS stands well above the skin at the sides. A flatter or wider top gives a more flush result.

GPS heights are listed values, not measurements.

## Interfaces
- **GPS:** sits in the pocket, held by adhesive tape or foam. The GPS cable leaves through the hole behind the center.
- **Blank:** drops into the same pocket, in place of the GPS. Its top follows the skin.
- **Fuselage:** the pocket wall meets the skin around its whole edge, and the floor ties into the structure.

## Loads and limits
Nothing here has been printed, load tested, or flown.

Loads are expected to be small, but none has been calculated. The pocket removes a large circle from the top skin, so the wall and floor have to replace that strength.

Allowable load and temperature limit: `TBD`. Magnetic interference with the GPS's compass has not been tested on either aircraft.

## Printing
Print the blank flat face down. The pocket is printed as part of the fuselage, in the same orientation.

| | 80 mm EDF jet | Twin-pusher canard |
|---|---|---|
| Blank | Foaming ASA, 2 walls, 10% infill | LW-PLA, 2 walls, 8% infill |
| Pocket wall | Foaming ASA | LW-PLA |
| Pocket floor | PETG-CF, part of the internal frame | LW-PLA |

`exports/recessed-gps-pocket.stl` is the pocket, and [`exports/recessed-gps-pocket-blank.stl`](exports/recessed-gps-pocket-blank.stl) is the blank, so each can be printed on its own. The STEP file holds both.

These are the designs' settings, not tested recommendations. Nozzle, layer height, and support needs are `TBD`.

## Assembly
**With the GPS:** feed the cable through the hole, point the GPS's arrow at the nose, and tape it to the floor.

**With the blank:**

- **EDF jet:** two M3 × 20 screws into heat-set M3 inserts in the floor. The insert holes are Ø4 mm and 5.8 mm deep, in Ø9 mm bosses.
- **Canard:** thin double-sided tape.

Store the cable end inside the fuselage when the blank is fitted.

## How to check
1. The pocket is larger than the measured GPS by the stated clearance.
2. The blank fits the same pocket, and its top follows the skin.
3. The GPS top is at or below the skin at the center, and the step at the edges is stated.
4. The cable has a way out that does not pass under the GPS.
5. The floor and wall connect to the structure around the opening.

**Pass:** all five are true.

## Open questions
- How tall is the GPS? The two designs use 16 mm and 16.6 mm, both listed values. Measure the unit.
- The screw hole, screw seat, head recess, boss depth, and cable hole corner sizes were scaled from the preview. Check them against the jet's CAD model.
- The insert holes leave only 0.4 mm of material at the bottom of each boss (6.2 − 5.8 mm). Is that enough?
- The blank in `model.sc` rests directly on the pocket floor. The preview shows a gap of about 0.3 mm. Which is intended?
- The canard's blank has no screws, but `model.sc` always includes the screw holes and bosses. For a taped blank, suppress those features.
- `TBD`: minimum and maximum for every parameter.
- `TBD`: nozzle, layer height, and supports.
- `TBD`: allowable load and temperature limit.
- Is an 11.5 mm step at the canard's edges acceptable, or should it have a fairing?
- How far should the GPS be from battery and motor wires?

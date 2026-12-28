---
id: COMP-SRV-001
title: Servo tube across the fuselage
type: component
summary: Rectangular tube that runs across a thin-skinned fuselage and holds two servos back to back, so their loads go into a stiff part instead of the skin.
tags: [servo, tail, elevator, rudder, fuselage, mounting, thin-skin, load-path]
status: draft
applies_when: FDM printed fuselages with a thin skin, where two servos sit across from each other with their arms outside. The example values fit two EMAX ES08MA II servos in a fuselage about 59 mm wide.
sources: ["experience: PADRL maintainer, for the choice of servo and for asking to add this part to the library", "measured: Claude (AI model), 2026-12-28, from the CAD model of the maintainer's 1.6 m B-17 design", "calculated: clearances and the space between the servos, inputs shown under Geometry", "calculated: software strength estimate, inputs shown under Known limits"]
related: [DATA-SRV-001, EXMP-SRV-001, RULE-CTRL-002, RULE-CTRL-008, RULE-PRN-001, RULE-PRN-004, RULE-PRN-005, RULE-SRV-001]                # IDs only
updated: 2026-12-28
evidence: []               # not printed yet
parameters:
  tube_span: {default: 59, unit: mm, description: "Tube length across the fuselage, along Y. Cut its ends to the skin"}
  tube_chord: {default: 37, unit: mm, description: "Outside size along X"}
  tube_height: {default: 17, unit: mm, description: "Outside size along Z"}
  wall_thickness: {default: 1.5, unit: mm, description: "Tube walls"}
  corner_radius: {default: 1.5, unit: mm, description: "Outside corners of the tube"}
  front_corner_radius: {default: 1.5, unit: mm, description: "Inside corners of the tube at the front wall, which is on the bed"}
  aft_corner_chamfer: {default: 1, unit: mm, description: "45 degree slope in the inside corners at the aft wall, which prints last"}
  plate_spacing: {default: 42, unit: mm, description: "Between the outer faces of the two servo plates, where the lugs sit"}
  plate_thickness: {default: 4, unit: mm, description: "Servo plates"}
  plate_fillet_inner: {default: 1, unit: mm, description: "Where the plates meet the walls, on the side facing the center"}
  plate_fillet_lug: {default: 0.8, unit: mm, description: "Where the plates meet the walls, on the side the lugs sit on"}
  window_length: {default: 23.5, unit: mm, description: "Opening for the servo body, along X"}
  window_height: {default: 12.5, unit: mm, description: "Opening for the servo body, along Z"}
  window_corner_radius: {default: 1, unit: mm, description: "Corners of the servo openings"}
  screw_spacing: {default: 27.6, unit: mm, description: "Between the servo screws"}
  pilot_diameter: {default: 1.6, unit: mm, description: "Pilot holes for M2 screws"}
  wire_opening_width: {default: 16, unit: mm, description: "Wire opening in the front wall, along Y"}
  wire_opening_height: {default: 8, unit: mm, description: "Wire opening in the front wall, along Z"}
  wire_corner_radius: {default: 2, unit: mm, description: "Corners of the wire opening"}
  lattice_opening: {default: 13, unit: mm, description: "Diamond openings, tip to tip"}
  lattice_bar: {default: 2.6, unit: mm, description: "Bars between the diamonds"}
  lattice_corner_radius: {default: 2, unit: mm, description: "Corners of the diamonds"}
  lattice_offset: {default: 8.34, unit: mm, description: "From the center of the tube to the center of each diamond, worked out from the opening and bar"}
interfaces: []             # INTF IDs this entry uses
cad: {tool: SolidCraft, version: 0.75.0}   # version that last saved model.sc
print:
  process: FDM
  materials: []            # PETG-CF in the example, no DATA row yet
  nozzle: {value: TBD, unit: mm}
  layer_height: {value: TBD, unit: mm}
  orientation: Front wall on the bed, so the walls and servo plates stand up and the aft wall bridges only 14 mm
  supports: TBD            # expected to be none in this orientation, not yet sliced
hardware: [DATA-SRV-001]   # two servos, and four M2 screws with no DATA row yet
---
## Purpose
Mounts two servos, such as elevator and rudder servos, in a fuselage whose skin is too thin to hold them. One tube goes right through from side to side and carries both. The skin only has to hold the tube.

Do not use it where something else has to pass through the same part of the fuselage, such as a duct. The tube blocks most of that space.

Sizes come from one design and are **examples, not recommendations**. An AI model chose them while drawing it.

## Geometry
![Dimensioned views of the servo tube, its lattice, and its servos](preview.png)

*A, C, and D show `model.sc`. B and E add the servo from EXMP-SRV-001.*

**Datum:** the center of the tube, on the aircraft's center plane. X points aft, Y points to the pilot's right, and Z points up.

**Why a tube:** a push or pull on a servo arm tries to twist its mount. A servo screwed to one skin bends that skin. The tube ties both mounts and both skins together, and a closed section resists twist well.

**Fits.** All are the design's own choices. None has been printed.

| Fit | Servo | Tube | Total clearance |
|---|---|---|---|
| Body in the window, along X | 23 mm | 23.5 mm | 0.5 mm |
| Body in the window, along Z | 11.5 mm | 12.5 mm | 1 mm |
| Lugs inside the tube, along X | About 31.5 mm, scaled from a drawing | 34 mm | About 2.5 mm |
| Lugs inside the tube, along Z | 11.5 mm | 14 mm | 2.5 mm |

These are looser than the 0.2 mm default in [`conventions/`](../../conventions/README.md).

The window is 1 mm taller than the servo so the servo's square corners clear the 1 mm rounds.

**Inside corners.** They follow RULE-PRN-001 and RULE-PRN-004:

| Corner | Treatment | Why |
|---|---|---|
| Walls to front wall | 1.5 mm round | The wide front wall steps to thin walls just above the bed |
| Walls to aft wall | 1 mm slope at 45° | The walls widen into the aft wall, and a 45° slope prints more cleanly there than a round |
| Plates to walls, center side | 1 mm round | Loaded corner with room for it |
| Plates to walls, lug side | 0.8 mm round | Below the 1 mm in RULE-PRN-001, under its "no room" exception |
| Servo windows | 1 mm round | Loaded corner |
| Wire opening | 2 mm round | Room for it |

**Room for the lugs.** With the 0.8 mm rounds, the flat part of each plate is 34 − 2 × 0.8 = 32.4 mm long and 14 − 2 × 0.8 = 12.4 mm high. A lug of 31.5 mm × 11.5 mm sits flat on it. The slopes at the aft corners also clear the lug. The 31.5 mm is scaled from a drawing, so measure the servo first.

**Lattice.** Four diamonds go through the top wall and four through the bottom, as in RULE-PRN-005. They sit between the servo plates. The ends stay solid for the servos and the glue joints.

**Space for the wires:** each servo body reaches 15 mm inward from its plate. The plates' outer faces are 42 mm apart, so 42 − 2 × 15 = 12 mm is left between the servos. The wires leave through the opening in the front wall.

**Thin spots:** each pilot hole is 1.25 mm from the edge of the servo window (27.6 / 2 − 1.6 / 2 − 23.5 / 2). Above and below each window, 0.75 mm of plate is left inside the wall ((14 − 12.5) / 2).

## Interfaces
- **Servos:** slide in from each side, with their lugs against the outer faces of the plates and two M2 screws each. Servo sizes are in DATA-SRV-001 and EXMP-SRV-001.
- **Fuselage:** the tube passes through a matching opening in each side and is glued to both skins. Trim its ends to follow the skin. The opening in the skin is not modeled.
- **Wires:** leave through the front wall, on the center plane.

**Which way the arms swing.** Both servo shafts point sideways, along Y. That suits an elevator, whose hinge also runs sideways, as RULE-CTRL-002 asks. It does **not** suit a rudder, whose hinge is upright. If a rudder is driven from this tube, use ball links as in RULE-CTRL-008, or mount that servo another way.

**One servo size.** The windows are cut for one servo. RULE-SRV-001 recommends a bay that takes a whole class of servos. This is its "one fixed servo" exception.

## Known limits
**How it is loaded:** each pushrod pulls and pushes its servo arm fore and aft. That twists the tube about Y and pushes it fore and aft against the skins.

**Strength estimate:** software gives a safety factor of 3.0 with a 20 N pull on one servo's pushrod. It assumes PETG-CF with 3 walls and 40% infill, 40 °C, 1 hour of load, and only the far skin holding the tube. The weakest point is the edge of a servo plate, where the layers would pull apart. It leaves out the glue, the screws, vibration, and crashes. RULE-PRN-005 compares this with earlier versions.

Nothing here has been printed, load tested, or flown. Likely failures are the glue joint to the skin, and the plate splitting between a pilot hole and the window.

## Printing
Print with the front wall on the bed. The tube is then 37 mm tall, the servo plates stand upright, and the aft wall bridges the 14 mm gap. The diamonds point up, so they should need no supports. The tops of the servo windows bridge 12.5 mm. It has not been sliced.

The source design uses PETG-CF with 3 walls and 40% infill.

## Assembly
1. Glue the tube into the fuselage, square to the center plane, and let it set.
2. Feed each servo wire in from the side and out through the front opening.
3. Slide each servo in until its lugs sit flat on the plate, and fit its two screws.
4. Center both servos with a transmitter, then fit the arms.

## How to check
1. Both servos slide in and out from outside the fuselage, with the tube glued in.
2. The lugs sit flat on the plates, and the servo bodies do not touch each other or the wires.
3. The tube is joined to both skins, all the way around.
4. Hold each surface still and move its servo. The skin around the tube does not visibly flex.
5. Each arm swings in the same plane as its horn, or its linkage uses ball links.

**Pass:** all five are true.

## Open questions
- `TBD`: nozzle size and layer height.
- `TBD`: whether it needs supports. It has not been sliced.
- Is 1.25 mm between the pilot hole and the window enough, or should the window be smaller?
- How should the tube be joined to the skin? A printed flange or collar may be stronger than glue on a thin edge.
- Would a version with one servo turned 90° suit an elevator and a rudder without ball links?

---
id: COMP-AIR-001
title: Parametric pitot mount
type: component
summary: Two-piece mast that holds a 3DR pitot tube, with adjustable height, sweep, tilt, and skin curvature around a fixed barb pocket.
tags: [pitot, airspeed, air-data, 3dr, mast, standoff, parametric]
status: draft
applies_when: FDM printed aircraft that carry the 3DR pitot tube on an outside surface. For a nose or wing leading edge, use only the pocket
sources: ["measured: Claude (AI model), 2026-12-27, from the standoff and probe models in EXMP-AIR-001", "calculated: probe clearance, wall thickness, and rebuild range, method under Geometry", "experience: PADRL maintainer, for the probe model matching a real probe, the screw sizes, and CA glue to hold the probe"]
related: [EXMP-AIR-001, DATA-AIR-001, RULE-PRN-001]                # IDs only
updated: 2026-12-27
parameters:
  bore_diameter: {default: 4.1, min: 4.1, max: 4.3, unit: mm, description: "Pocket: bore for the 4.0 mm probe body"}
  bore_length: {default: 17.2, min: TBD, max: TBD, unit: mm, description: "Pocket: length of the bore"}
  chamber_diameter: {default: 6.6, min: TBD, max: TBD, unit: mm, description: "Pocket: barb chamber"}
  chamber_taper_start: {default: 20.8, min: TBD, max: TBD, unit: mm, description: "Pocket: datum to the start of the end taper"}
  chamber_length: {default: 30.3, min: TBD, max: TBD, unit: mm, description: "Pocket: datum to the end of the chamber"}
  chamber_end_diameter: {default: 4.6, min: TBD, max: TBD, unit: mm, description: "Pocket: chamber diameter at its aft end"}
  stop_start: {default: 1.4, min: TBD, max: TBD, unit: mm, description: "Pocket: datum to the front of the stop rib"}
  stop_thickness: {default: 1.2, min: TBD, max: TBD, unit: mm, description: "Pocket: stop rib, along X"}
  stop_height: {default: 1.3, min: TBD, max: TBD, unit: mm, description: "Pocket: probe axis up to the stop rib"}
  exit_top: {default: 2, min: TBD, max: TBD, unit: mm, description: "Pocket: probe axis down to the top of the tube exit"}
  exit_depth: {default: 8.5, min: TBD, max: TBD, unit: mm, description: "Pocket: probe axis down to the bottom of the tube exit"}
  exit_front_top: {default: 2.5, min: TBD, max: TBD, unit: mm, description: "Pocket: front of the tube exit at its top"}
  exit_front_bottom: {default: 10.8, min: TBD, max: TBD, unit: mm, description: "Pocket: front of the tube exit at its bottom"}
  exit_aft_top: {default: 25, min: TBD, max: TBD, unit: mm, description: "Pocket: aft end of the tube exit at its top"}
  exit_aft_bottom: {default: 30, min: TBD, max: TBD, unit: mm, description: "Pocket: aft end of the tube exit at its bottom"}
  duct_width: {default: 5.2, min: TBD, max: TBD, unit: mm, description: "Tube duct along Y, in the pocket, mast, and spigot"}
  mast_height: {default: 38, min: 14, max: 80, unit: mm, description: "Probe axis to the skin, at the duct center"}
  mast_offset: {default: 32.5, min: 0, max: 60, unit: mm, description: "Datum to the duct center at the skin, aft is positive. Sets the sweep"}
  base_pitch: {default: 0, min: -10, max: 20, unit: deg, description: "Skin tilt from the probe axis. Positive when the skin drops toward the tail"}
  skin_radius: {default: 5000, min: 20, max: 5000, unit: mm, description: "Skin radius across the base. 5000 is effectively flat"}
  wall_thickness: {default: 1, min: 0.8, max: 1.6, unit: mm, description: "Wall around the pocket and duct"}
  head_length: {default: 46, min: TBD, max: TBD, unit: mm, description: "Datum to the tail tip of the head"}
  mast_tail: {default: 16, min: TBD, max: TBD, unit: mm, description: "Length of the tapered tail behind the duct"}
  trailing_edge_width: {default: 1.6, min: TBD, max: TBD, unit: mm, description: "Thickness of the mast trailing edge"}
  root_chamfer: {default: 2, min: TBD, max: TBD, unit: mm, description: "Chamfer where the mast meets the flange"}
  flange_length: {default: 44, min: TBD, max: TBD, unit: mm, description: "Flange along X"}
  flange_width: {default: 22, min: TBD, max: TBD, unit: mm, description: "Flange along Y"}
  flange_thickness: {default: 2, min: TBD, max: TBD, unit: mm, description: "Flange thickness"}
  flange_corner_radius: {default: 4, min: TBD, max: TBD, unit: mm, description: "Flange corners"}
  screw_spacing_x: {default: 32, min: TBD, max: TBD, unit: mm, description: "Screw spacing along X"}
  screw_spacing_y: {default: 14, min: TBD, max: TBD, unit: mm, description: "Screw spacing along Y"}
  screw_hole_diameter: {default: 3.4, min: TBD, max: TBD, unit: mm, description: "Four screw holes"}
  duct_length: {default: 8.8, min: 8.8, max: 14, unit: mm, description: "Duct along X, where it passes through the skin"}
  spigot_length: {default: 20, min: 3, max: 20, unit: mm, description: "Depth of the spigot below the skin"}
  spigot_wall: {default: 0.9, min: TBD, max: TBD, unit: mm, description: "Wall of the spigot"}
  pin_hole_diameter: {default: 1.9, min: TBD, max: TBD, unit: mm, description: "Holes for the 1.75 mm locating pins"}
  pin_hole_depth: {default: 1.35, min: TBD, max: TBD, unit: mm, description: "Pin hole depth in each half"}
  head_pin_x: {default: 36.3, min: TBD, max: TBD, unit: mm, description: "Datum to the pin in the head"}
  mast_pin_offset: {default: 6, min: TBD, max: TBD, unit: mm, description: "Center of the duct's round aft end to the pin in the mast"}
  mast_pin_height: {default: 6, min: TBD, max: TBD, unit: mm, description: "Approximate height of the mast pin above the skin"}
interfaces: []             # INTF IDs this entry uses
cad: {tool: SolidCraft, version: 0.75.0}   # version that last saved model.sc
print:
  process: FDM
  materials: []            # not specified, see Printing
  nozzle: {value: TBD, unit: mm}
  layer_height: {value: TBD, unit: mm}
  orientation: Each half prints with its split face on the bed, so the bore and duct face down as open channels
  supports: TBD            # none | required, with location
hardware: [DATA-AIR-001 x1]   # screws and pins have no DATA rows yet, see Assembly
---
## Purpose
Holds a 3DR pitot tube on an aircraft. The mast, base, and spigot change to suit the airframe. The pocket around the probe and its barbs stays the same.

For a nose, a wing leading edge, or a mast of your own shape, do not use this mast. Subtract the pocket, [`exports/pitot-mount-pocket.step`](exports/pitot-mount-pocket.step), from your part instead.

## Geometry
![Dimensioned section, barb pocket, assembled view, and three other settings](preview.png)

**Datum:** the probe axis, at the step where the bore opens into the barb chamber. X points aft, Y points to the right wing, and Z points up. The pocket never moves when the mast changes.

**Set these for each aircraft:**

| To change | Use |
|---|---|
| Distance from the skin | `mast_height` |
| Sweep, or where the tubes enter the aircraft | `mast_offset` |
| A skin that is not parallel to the airflow | `base_pitch` |
| A skin that is round from side to side | `skin_radius` |
| Hole through the skin | `duct_length`, `spigot_length`, `spigot_wall` |
| Attachment | `flange_*` and `screw_*` |

**Leave the pocket alone.** Its parameters say "Pocket" in the header. `duct_width` also sets the width of the tube exit. Only `bore_diameter` should need changing, to suit your printer. The 4.1 mm bore gives 0.1 mm total clearance, copied from the standoff in EXMP-AIR-001. That is tighter than the 0.2 mm default in [`conventions/`](../../conventions/README.md). For the default, use 4.2 mm.

| Pocket feature | Standoff in EXMP-AIR-001 | This model |
|---|---|---|
| Bore | Ø4.1 × 17.2 mm | Same |
| Chamber | Ø6.6 mm, narrowing to Ø6.4 mm before the end taper | Ø6.6 mm up to the end taper |
| Stop rib | 1.2 mm thick, 1.3 mm above the axis | Same |
| Tube exit, front and aft walls | Curved | Straight, within 0.6 mm of the original |
| Tube exit, width | About 3.8 to 5.2 mm | 5.2 mm |

**Where the other defaults come from:** `mast_height`, `mast_offset`, `duct_length`, the spigot, the pin holes, and `head_pin_x` match the standoff. The 1 mm wall is its measured wall. The 3.4 mm screw hole is the size used in COMP-AVI-001. An AI model chose the flange size and screw spacing, and the maintainer accepted the screw sizes. An AI model also chose the chamfer, mast tail, head length, and mast pin position. Those are **examples, not recommendations**.

`model.sc` also has parameters marked "Derived". They follow from the ones above, so do not edit them.

**Checked in CAD:** 18 settings rebuilt without errors. In each, the probe model touched nothing, and the barbs had about 0.8 mm of space or more. The header's minimum and maximum are the extremes tried, mostly one at a time. They are not strength limits, and combinations of extremes were not all tried.

**Walls:** at the defaults, walls are about 0.8 mm or more, except at the pointed tail of the head. Strong sweep thins the front of the mast: at `mast_offset` 60 and `mast_height` 38 it is about 0.7 mm. Increase `wall_thickness` to compensate.

## Interfaces
- **Probe:** DATA-AIR-001 slides in from the front until its domed end meets the stop rib. The rib stops it moving aft. Friction in the bore holds it from sliding forward, and a little CA glue can be added.
- **Tubes:** both leave the barbs, turn down through the tube exit, and pass through the spigot.
- **Airframe:** the flange sits on the skin and the spigot passes through it. At the defaults the spigot is 10.6 × 7 mm, so with the 0.2 mm default clearance the skin needs a 10.8 × 7.2 mm slot with round ends.
- **Halves:** two pins locate them on the Y = 0 plane.

## Loads and limits
Nothing here has been printed, load tested, or flown.

Allowable load, airspeed, and temperature: `TBD`. A longer mast puts more bending load on its base.

The airspeed error caused by the mount and the nearby airframe has not been measured. Keep the probe out of propeller wash, and calibrate airspeed after fitting it.

## Printing
Print each half with its split face on the bed. `exports/pitot-mount.stl` is the right half and [`exports/pitot-mount-left-half.stl`](exports/pitot-mount-left-half.stl) is the left half, both already turned this way.

The barb chamber prints as an arch 6.6 mm wide. Material, nozzle, layer height, walls, infill, and supports are `TBD`.

## Assembly
1. Push a short piece of 1.75 mm filament into both pin holes of one half.
2. Fit the tubes to the barbs, and mark which is total and which is static.
3. Lay the probe in one half with its domed end against the stop rib. Turn it so the angled barb points down the mast.
4. If you want the probe fixed permanently, put a little CA glue between its body and the bore.
5. Run both tubes down the duct without kinks.
6. Close and glue the halves. Keep glue away from the barbs and the probe's openings.
7. Pass the tubes and spigot through the skin, and fasten the flange with four screws. Each half gets two. The holes suit M3 screws.

Adhesive and screw length: `TBD`.

**Deviation from RULE-PRN-001:** the mast root has a 2 mm chamfer instead of a fillet, because a fillet did not build reliably in CAD. The two inside corners of the chamfer are still sharp.

## How to check
1. The probe slides into a printed test piece of the bore without force.
2. The domed end touches the stop rib, and the barbs touch nothing.
3. Air passes freely through each tube after the halves are closed.
4. The flange sits on the skin without a gap, and the probe points into the airflow.
5. The probe cannot be pulled forward by hand.
6. `model.sc` shows no errors after changing parameters.

**Pass:** all six are true.

## Open questions
- What size tubing is used, and does it fit beside the barbs and through the 5.2 mm wide duct?
- Should the mast root have a fillet?
- `TBD`: minimum and maximum for most parameters.
- `TBD`: material, nozzle, layer height, walls, infill, and supports.
- `TBD`: adhesive and screw length.
- `TBD`: allowable load, airspeed, and temperature.
- `TBD`: airspeed error caused by the mount.

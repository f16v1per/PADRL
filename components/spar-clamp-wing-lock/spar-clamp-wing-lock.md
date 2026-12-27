---
id: COMP-WING-001
title: Spar clamp wing lock
type: component
summary: Split clamp in the wing root that grips the spar with one M3 screw, so the wing stays on and can still be removed.
tags: [wing, wing-joint, spar, clamp, removable, split-clamp]
status: draft
applies_when: FDM printed wings that slide onto a round tube spar. The example values come from a small flying wing with an 8 mm spar.
sources: ["reference: Oliver C, Rifter, Sabre, Scimitar mini-sized FPV cruisers, RC Groups thread 4223695, https://www.rcgroups.com/forums/showthread.php?4223695-Rifter-Sabre-Scimitar-mini-sized-FPV-cruisers", "experience: PADRL maintainer, who built the aircraft, for the clamp and fits working well, the 8 mm spar, the glued lock, the M3 hardware, and the loose nut pocket", "measured: Claude (AI model), 2026-12-27, from the 3MF files of Oliver C's Scimitar v3 flying wing: Wing Locks and Wing L 2", "reference: Oliver C, Scimitar 3 parts sheet, supplied with the design files, for print settings and carbon tube sizes", "calculated: clearances and grip length, inputs shown under Geometry"]
related: [INTF-WING-001, INTF-WING-002, RULE-HDW-001, RULE-SPAR-001]                # IDs only
updated: 2026-12-27
parameters:
  spar_bore: {default: 8.0, min: TBD, max: TBD, unit: mm, description: "Clamping bore. Set to the measured spar diameter"}
  slit_width: {default: 2.0, min: TBD, max: TBD, unit: mm, description: "Slit through the jaws, how far they can close"}
  slit_reach: {default: 11.2, min: TBD, max: TBD, unit: mm, description: "Spar axis to the closed front end of the slit"}
  front_length: {default: 23, min: TBD, max: TBD, unit: mm, description: "Spar axis to the front of the block"}
  tail_length: {default: 12, min: TBD, max: TBD, unit: mm, description: "Spar axis to the free end of the jaws"}
  height_above: {default: 6.6, min: TBD, max: TBD, unit: mm, description: "Spar axis to the top of the block"}
  height_below: {default: 5.7, min: TBD, max: TBD, unit: mm, description: "Spar axis to the bottom of the block"}
  lock_width: {default: 13, min: TBD, max: TBD, unit: mm, description: "Block size along the spar"}
  screw_offset: {default: 7.2, min: TBD, max: TBD, unit: mm, description: "Spar axis to the screw, aft"}
  screw_inset: {default: 5.0, min: TBD, max: TBD, unit: mm, description: "Inboard face to the screw"}
  screw_hole: {default: 3.2, min: TBD, max: TBD, unit: mm, description: "Hole for the M3 clamp screw"}
  head_recess: {default: 6.0, min: TBD, max: TBD, unit: mm, description: "Recess for the screw head"}
  head_seat: {default: 3.2, min: TBD, max: TBD, unit: mm, description: "Slit plane up to the seat under the screw head"}
  nut_flats: {default: 5.8, min: TBD, max: TBD, unit: mm, description: "Nut pocket, across the flats"}
  nut_seat: {default: 3.4, min: TBD, max: TBD, unit: mm, description: "Slit plane down to the seat of the nut"}
  lead_in_width: {default: 0.6, min: TBD, max: TBD, unit: mm, description: "Radial size of the lead-in on the inboard end of the bore"}
  lead_in_depth: {default: 1.2, min: TBD, max: TBD, unit: mm, description: "Depth of the lead-in along the bore"}
interfaces: []             # INTF IDs this entry uses
cad: {tool: SolidCraft, version: 0.75.0}   # version that last saved model.sc
print:
  process: FDM
  materials: []            # PLA+ or PLA+CF, no DATA row yet
  nozzle: {value: TBD, unit: mm}
  layer_height: {value: 0.2, unit: mm}
  orientation: Outboard face on the bed, so the bore stands upright and each layer wraps around the spar
  supports: none           # none listed for this part on the designer's sheet
hardware: []               # one M3 screw and one M3 hex nut, no DATA rows yet
---
## Purpose
Holds a removable wing on its spar. The spar passes through a C-shaped clamp in the wing root. Tightening one screw closes the C onto the spar, and loosening it lets the wing slide off.

The maintainer reports that it clamps the spar very well and keeps the wing attached. The maintainer printed and built the Scimitar around October 2026 but has not flown it. They report that many others have.

Do not use it on a spar that is not round, or on a thin-walled tube that the clamp could crush.

## Geometry
**Credit:** the reference geometry comes from the Scimitar, designed by Oliver C and [published on RC Groups](https://www.rcgroups.com/forums/showthread.php?4223695-Rifter-Sabre-Scimitar-mini-sized-FPV-cruisers).

![Dimensioned views of the clamp, and the lock in its wing root](preview.png)

*A, B, and D show `model.sc`. C is drawn from the Scimitar's wing and lock.*

**Datum:** the spar axis, at the inboard face of the lock. X points aft, Y points toward the wing tip, and Z points up.

**How it works:** a slit runs from the free end of the jaws, through the bore, and 11.2 mm ahead of the spar axis. The slit lets the jaws flex. The screw crosses the slit behind the spar and pulls the jaws together.

**Recommended fits.** The maintainer reports that these work well, except the nut pocket:

| Fit | Size | Total clearance |
|---|---|---|
| Spar in the clamping bore | Ø8.0 mm bore | 0 mm on the 8 mm spar, then clamped. Make the bore the measured spar diameter |
| Spar in the wing, past the lock | Ø8.5 mm bore | 0.5 mm |
| M3 screw in its hole | Ø3.2 mm hole | 0.2 mm |
| M3 hex nut in its pocket | 5.8 mm across the flats | **Slightly too loose.** See below |
| Lock in the wing notch, along X | 81.0 mm lock, 81.3 mm notch | 0.3 mm |
| Lock in the wing notch, along Y | 13.0 mm lock, 13.15 mm notch | 0.15 mm |

**Nut pocket:** at 5.8 mm, an M3 nut can turn a little in the pocket. The extra room may be there to suit nuts from different makers. For a closer fit, measure the nut and set `nut_flats` to that size plus the 0.2 mm default in [`conventions/`](../../conventions/README.md). The model keeps the Scimitar's 5.8 mm.

**Grip length:** the screw clamps 3.2 mm above the slit plane and 3.4 mm below it, so 6.6 mm between the head and the nut, including the 2.0 mm slit.

**What `model.sc` leaves out:** the Scimitar's lock is 81 mm long. Its top and bottom follow the airfoil, and its front part is a frame that also holds the aileron servo. The model is only the clamp end, cut off where the servo opening starts, with flat faces. Extend it forward and trim it to the airfoil to suit the wing.

## Interfaces
- **Spar:** an 8 mm carbon tube, 750 mm long on the Scimitar. It enters from the inboard face. A lead-in at the mouth of the bore, 0.6 mm wide and 1.2 mm deep, guides it in.
- **Wing:** the lock sits in a notch in the root face, flush with the skins.
- **Screw and nut:** the head sits in a recess on top and the nut in a hex pocket below, as RULE-HDW-001 recommends.

**The clamp only holds the lock to the spar.** The notch is open at the root, so the lock also has to be fixed to the wing. On the Scimitar it is glued in, and that glue joint is all that keeps the wing on the lock.

**Possible improvement:** the maintainer would prefer a mechanical connection here, such as a dovetail between the lock and the wing, so the joint does not depend on glue alone. This has not been designed or tested.

## Loads and limits
- **Pulling the wing off:** resisted only by friction between the clamp and the spar.
- **Twist:** friction resists some. Do not rely on it alone. The Scimitar also has a 6 mm carbon tube, 150 mm long, in a Ø6.3 mm bore 97 mm ahead of the spar in each wing. Two tubes set apart stop the wing twisting.
- **Bending:** carried by the spar, not the lock.

Likely failures are the glue between lock and wing letting go, slipping if the screw loosens, cracking at the closed end of the slit, and crushing the spar if the screw is too tight. Creep in warm plastic could also reduce the grip.

Allowable load, screw torque, and temperature limit: `TBD`.

## Printing
Print with the outboard face on the bed. The bore then stands upright, and the layers run around the C instead of splitting it. This follows the layout in the Scimitar's 3MF file.

The designer's settings for this part:

| Setting | Value |
|---|---|
| Material | PLA+ or PLA+CF |
| Layer height | 0.2 mm |
| Walls | 5 |
| Infill | 100% |
| Top and bottom layers | 5 |

The part is solid, unlike the wing around it, because it carries the clamping load. The screw hole and its recesses are horizontal in this orientation. The sheet lists no supports for this part. Nozzle size is `TBD`.

## Assembly
1. Fit the servo first if the lock also holds it.
2. Glue the lock into the wing notch, with its bore in line with the wing's spar bore. Keep glue out of the bore and slit.
3. Put the nut in its pocket and start the screw from the top.
4. Slide the wing onto the spar until the root is seated.
5. Tighten the screw until the wing does not slide or turn by hand. Stop if the slit closes completely.

Screw length depends on the nut and head height: `TBD`.

## How to check
1. The bore matches the measured spar diameter.
2. The slit is still open when the screw is tight. A closed slit means the clamp is not gripping fully.
3. The lock is glued or otherwise fixed to the wing, not only to the spar.
4. The wing does not slide or turn on the spar when pulled and twisted by hand.
5. The screw can be reached with the wing in place.

**Pass:** all five are true.

## Open questions
- What shape of dovetail or other mechanical lock would hold the clamp in the wing?
- Which nut pocket size stops an M3 nut turning but still accepts nuts from different makers?
- Which printer, material, and settings did the maintainer use? No print or flight test record is written up yet.
- `TBD`: minimum and maximum for every parameter.
- `TBD`: nozzle size.
- `TBD`: screw length, screw torque, allowable load, and temperature limit.

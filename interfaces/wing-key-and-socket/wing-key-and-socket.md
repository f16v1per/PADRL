---
id: INTF-WING-001
title: Wing key and socket joint
type: interface
summary: Removable wing joint with one wing tube and two rectangular keys that slide into fuselage sockets, each held by one vertical bolt.
tags: [wing, wing-joint, key, socket, wing-tube, removable]
status: draft
applies_when: FDM printed aircraft with removable wing halves that slide on spanwise. The example values come from an aircraft with an 80 mm EDF and an estimated mass of about 4 kg.
sources: ["experience: PADRL maintainer, for the bolt positions and the chamfers", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design", "calculated: clearances and spacings, inputs shown under Mating geometry"]
related: [COMP-WING-001, INTF-WING-002, RULE-GEAR-002, RULE-HDW-001, RULE-PRN-002, RULE-SPAR-002, RULE-WING-001]                # IDs only
updated: 2026-12-27
parameters:
  key_width: {default: 22.8, min: TBD, max: TBD, unit: mm, description: "Key size along X"}
  key_height: {default: 10.6, min: TBD, max: TBD, unit: mm, description: "Key size along Z"}
  key_length: {default: 32.5, min: TBD, max: TBD, unit: mm, description: "Key projection past the seam"}
  key_clearance: {default: 0.4, min: TBD, max: TBD, unit: mm, description: "Total clearance between key and socket, in width and in height"}
  socket_depth: {default: 35, min: TBD, max: TBD, unit: mm, description: "Socket depth from the seam"}
  front_key_x: {default: -98, min: TBD, max: TBD, unit: mm, description: "Front key center, from the wing tube axis"}
  rear_key_x: {default: 39.5, min: TBD, max: TBD, unit: mm, description: "Rear key center, from the wing tube axis"}
  tube_diameter: {default: 12, min: TBD, max: TBD, unit: mm, description: "Outside diameter of the wing tube"}
  tube_clearance: {default: 0.3, min: TBD, max: TBD, unit: mm, description: "Total clearance between wing tube and bore"}
  bolt_hole: {default: 3.4, min: TBD, max: TBD, unit: mm, description: "Bolt hole diameter, for M3"}
  bolt_offset: {default: 12, min: TBD, max: TBD, unit: mm, description: "Bolt axis, inboard of the seam"}
  edge_chamfer: {default: 0.5, min: TBD, max: TBD, unit: mm, description: "Chamfer on the key edges and socket mouths"}
interfaces: []             # INTF IDs this entry uses
cad: {tool: SolidCraft, version: TBD}   # version that last saved model.sc
---
## Purpose
Holds a removable wing half on the fuselage. The wing tube carries bending, the two keys set the wing's angle and resist twist, and the bolts stop the wing from sliding off.

Do not use it where the wing is glued on for good, or where the root is too thin to hold the keys.

All values are from one design and are **examples, not recommendations**. The key sizes and clearances were chosen by an AI model while drawing that design. The maintainer set two things: one bolt near the front and one near the rear, and a 0.5 mm chamfer on the sliding edges.

## Mating geometry
![Dimensioned views of the wing key and socket joint](preview.png)

*Drawn to scale from the CAD model. The fuselage and wing outlines are simplified.*

**Datum:** the wing tube axis, at the seam between wing and fuselage. X points aft, Y points to the right wing, and Z points up. The left side is a mirror image.

| Feature | Wing side | Fuselage side | Total clearance |
|---|---|---|---|
| Key and socket, width × height | 22.8 × 10.6 mm | 23.2 × 11.0 mm | 0.4 mm |
| Key and socket, length along Y | 32.5 mm | 35 mm deep | 2.5 mm at the tip |
| Key root and socket mouth, width × height | 26.2 × 13.66 mm | 26.8 × 14.2 mm, 3.8 mm deep | 0.6 mm and 0.54 mm |
| Wing tube Ø12 × 10 mm | Ø12.3 mm bore | Ø12.3 mm bore | 0.3 mm |
| Bolt hole for M3 | Ø3.4 mm through the key | Ø3.4 mm through the socket | 0.4 mm on a 3 mm bolt |

- **Key centers:** X = -98 mm and X = +39.5 mm, both at Z = 0. They are 137.5 mm apart, one on each side of the wing tube.
- **Bolts:** vertical, through the center of each key, 12 mm inboard of the seam. M3 × 20, with the head on top in a Ø6.4 mm well. A lock nut sits below in a hex pocket 5.7 mm across the flats.
- **Chamfers:** 0.5 mm on the four long edges and the leading end of each key, and on the socket mouths.
- **Wing tube:** 610 mm long and continuous through the fuselage, so it reaches 210 mm into each wing (305 mm half length, less 95 mm from the centerline to the seam).

These clearances differ from the 0.2 mm default in [`conventions/`](../../conventions/README.md). They are the design's own choices, and none has been checked on a print.

**Why the chamfers:** in the maintainer's experience, sharp corners on sliding parts cause fit problems.

**Why the bolts are apart:** to spread tension and compression, to stop the wing rotating, and for redundancy if one bolt fails.

## Keep-out zones
- The sockets, 35 mm deep on each side, and the full path of the wing tube through the fuselage.
- Room above each bolt for the head and a driver, and below each nut pocket to fit the nut.
- Clear space of at least the key length outboard of the fuselage, so the wing can slide straight off.
- In the example design, the wing's electrical plug sits between the wing tube and the rear key, centered at X = +19.5 mm and Z = +4.2 mm.

## Loads and limits
Nothing here has been printed, load tested, or flown.

An AI model's software estimates for the example fuselage frame, not verified by any test:

- **5 g with one side loaded:** about 2.5 times the needed strength, after the sockets were tied into the internal frame.
- **3 g landing on one wheel:** about 0.5 times the needed strength, so **the estimate fails**. This is unresolved in the example design.

The socket walls alone are 1.5 mm thick above and below. Tie the sockets into the fuselage structure, not only to the skin.

Allowable load and temperature limit: `TBD`.

## Compatibility
Both sides must use the same key centers, tube diameter, and bolt offset. One design uses this joint so far. No other part has been checked against it.

## How to check
1. The two keys are on opposite sides of the wing tube, fore and aft.
2. Each key has one vertical bolt, and its hole lines up on both sides at the same distance from the seam.
3. The socket is larger than the key by the stated total clearance, in width and in height.
4. The socket is deeper than the key, so the seam closes before the key bottoms out.
5. All sliding edges and socket mouths are chamfered.

**Pass:** all five are true.

## Open questions
- `TBD`: the SolidCraft version and these CAD files, which could not be made because SolidCraft was not available: `model.sc`, `model.script.json`, and `exports/wing-key-and-socket.step`.
- `TBD`: minimum and maximum for every parameter.
- `TBD`: allowable load and temperature limit.
- Should the key clearance be the 0.2 mm default, or is 0.4 mm needed for a key this long? A test print would settle it.
- Does the joint need a different socket design to survive a one-wheel landing?

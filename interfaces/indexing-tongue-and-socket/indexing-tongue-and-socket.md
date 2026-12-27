---
id: INTF-CTRL-001
title: Indexing tongue and socket for split control surfaces
type: interface
summary: Small tapered tongue and socket that line up two halves of a control surface and help carry load across the glued joint.
tags: [control-surface, aileron, joint, tongue, socket, alignment, ca-glue]
status: draft
applies_when: FDM printed control surfaces made in two or more pieces and glued end to end. The example values fit an aileron about 6 mm thick at the joint.
sources: ["reference: Oliver C, Rifter, Sabre, Scimitar mini-sized FPV cruisers, RC Groups thread 4223695, https://www.rcgroups.com/forums/showthread.php?4223695-Rifter-Sabre-Scimitar-mini-sized-FPV-cruisers", "experience: PADRL maintainer, who built the aircraft, for the purpose of the joint and the fit working well", "measured: Claude (AI model), 2026-12-27, from the 3MF files of Oliver C's Scimitar v3 flying wing: Wing Ailerons", "reference: Oliver C, Scimitar 3 parts sheet, supplied with the design files, for print settings", "calculated: clearances and tongue root area, inputs shown under Mating geometry and Loads and limits"]
related: [RULE-PRN-002]                # IDs only
updated: 2026-12-27
parameters:
  tongue_length: {default: 12.6, min: TBD, max: TBD, unit: mm, description: "Tongue size along X, at its root"}
  tongue_width: {default: 2.8, min: TBD, max: TBD, unit: mm, description: "Widest tongue size along Z, at its root"}
  tongue_nose_width: {default: 0.9, min: TBD, max: TBD, unit: mm, description: "Tongue size along Z at the front end, at its root"}
  tongue_nose_length: {default: 1.1, min: TBD, max: TBD, unit: mm, description: "Front end to the widest point"}
  tongue_tail_width: {default: 0.95, min: TBD, max: TBD, unit: mm, description: "Tongue size along Z at the aft end, at its root"}
  tongue_height: {default: 2.0, min: TBD, max: TBD, unit: mm, description: "Tongue projection past the joint face"}
  socket_depth: {default: 2.5, min: TBD, max: TBD, unit: mm, description: "Socket depth from the joint face"}
  fit_clearance: {default: 0.2, min: TBD, max: TBD, unit: mm, description: "Total clearance between tongue and socket"}
  side_taper: {default: 10, min: TBD, max: TBD, unit: deg, description: "Taper of every tongue and socket side"}
interfaces: []             # INTF IDs this entry uses
cad: {tool: SolidCraft, version: 0.75.0}   # version that last saved model.sc
---
## Purpose
Joins the two halves of a control surface that is too long to print in one piece. The tongue lines the halves up while the glue sets. It also adds a mechanical connection, so the joint does not depend only on the shear strength of the CA glue. The maintainer printed and built the Scimitar around October 2026 but has not flown it. They report that many others have.

Do not use it where the halves must come apart again, or where the surface is too thin to leave walls around the socket.

## Mating geometry
**Credit:** the reference geometry comes from the Scimitar, designed by Oliver C and [published on RC Groups](https://www.rcgroups.com/forums/showthread.php?4223695-Rifter-Sabre-Scimitar-mini-sized-FPV-cruisers).

![Dimensioned views of the tongue and socket, and both aileron halves](preview.png)

*A and B show `model.sc` in the Scimitar aileron's outline. C is drawn from the Scimitar ailerons.*

**Datum:** the front end of the tongue, on its center plane, at the joint face. X points aft, Y points to the right wing, and Z points up. This is the right wing. Mirror it for the left.

| Feature, at the joint face | Tongue, inboard half | Socket, outboard half | Total clearance |
|---|---|---|---|
| Length along X | 12.6 mm | 12.8 mm | 0.2 mm |
| Widest point along Z | 2.8 mm | 3.0 mm | 0.2 mm |
| Aft end along Z | 0.95 mm | 1.15 mm | 0.2 mm |
| Height or depth along Y | 2.0 mm | 2.5 mm | 0.5 mm |

**Recommended fit:** 0.2 mm total on the sides and 0.5 mm at the tip. The maintainer reports that it works well. The side clearance equals the default in [`conventions/`](../../conventions/README.md). The space at the tip lets the joint faces close fully and gives extra glue somewhere to go.

**Taper:** every side slopes 10 degrees, so the tongue finds the socket easily and wedges into line. The shape is wide at the front and narrow at the back, like the airfoil, so it cannot be fitted back to front. It is the same above and below its center plane, so it does not stop a half being fitted upside down.

**Print settings:** the designer prints the ailerons standing on end in PLA+ or PLA+CF, with 0.2 mm layers, 1 wall, 6% gyroid infill, and 12 bottom layers. Those layers make the first 2.4 mm solid (12 × 0.2 mm), which surrounds almost all of the 2.5 mm deep socket.

**CAD model:** join `Tongue` to one half and cut `Socket cutter` from the other. The cutter already includes the clearance.

## Keep-out zones
- Keep hinge pockets, horn screws, and wires out of the socket and the walls around it.
- Leave solid material around the socket. In the example, the tongue starts about 1.5 mm behind the front face of the aileron.

## Loads and limits
The joint carries bending and twist between the control horn on one half and the air load on the other. The tongue resists the halves sliding past each other. The glue holds them together along the span.

**Size of the effect:** the tongue's root area is about 24 mm², from (0.9 + 2.8) / 2 × 1.1 + (2.8 + 0.95) / 2 × 11.5. Because the parts are printed standing on end, the layers cross the tongue at its root, which is its weakest direction. The tongue supports the glue and does not replace it.

Allowable load and temperature limit: `TBD`.

## Compatibility
Any two halves that use the same parameter values fit each other. Resize the tongue to suit the thickness at the joint. Only the Scimitar's ailerons use it so far.

## How to check
1. Without glue, the halves push together until the joint faces touch all round.
2. The outer surfaces are level across the joint, with no step or twist.
3. The halves cannot slide or turn against each other while held together.
4. The socket does not break through the skin.

**Pass:** all four are true before gluing.

## Open questions
- How much stronger is the joint with the tongue than with glue alone? No comparison test is recorded.
- Would a longer tongue be stronger, or is 2 mm enough because the glue carries most of the load?
- `TBD`: minimum and maximum for every parameter.
- `TBD`: allowable load and temperature limit.

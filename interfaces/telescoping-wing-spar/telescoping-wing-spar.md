---
id: INTF-WING-002
title: Telescoping wing spar joint
type: interface
summary: Removable outer wing joint where a smaller spar slides inside the center spar, two pins stop twist, and one screw stops the wing sliding off.
tags: [wing, wing-joint, spar, carbon-tube, removable, transport]
status: draft
applies_when: FDM printed aircraft with tube spars and outer wings that come off for transport. The example values come from a twin-pusher canard with an estimated mass of 3.1 kg.
sources: ["experience: PADRL maintainer, for removable outer wings with their own spar, a center spar that ends at the joint, and the lock screw head on top", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's twin-pusher canard design", "calculated: overlap, clearances, and the turned-over lock screw, inputs shown under Mating geometry"]
related: [COMP-WING-001, INTF-WING-001, RULE-GEAR-002, RULE-HDW-001, RULE-SPAR-001, RULE-SPAR-002]                # IDs only
updated: 2026-12-27
parameters:
  center_spar_od: {default: 14, min: TBD, max: TBD, unit: mm, description: "Center spar outside diameter"}
  center_spar_id: {default: 12, min: TBD, max: TBD, unit: mm, description: "Center spar inside diameter"}
  outer_spar_od: {default: 12, min: TBD, max: TBD, unit: mm, description: "Outer spar outside diameter"}
  spar_overlap: {default: 120, min: TBD, max: TBD, unit: mm, description: "Length of outer spar inside the center spar"}
  pin_diameter: {default: 4, min: TBD, max: TBD, unit: mm, description: "Anti-twist pin diameter"}
  pin_clearance: {default: 0.25, min: TBD, max: TBD, unit: mm, description: "Total clearance of the pins in the sliding holes"}
  pin_engagement: {default: 11, min: TBD, max: TBD, unit: mm, description: "Pin length past the break"}
  front_pin_x: {default: -56, min: TBD, max: TBD, unit: mm, description: "Front pin, from the spar axis"}
  rear_pin_x: {default: 59, min: TBD, max: TBD, unit: mm, description: "Rear pin, from the spar axis"}
  tongue_width: {default: 14, min: TBD, max: TBD, unit: mm, description: "Lock tongue size along X"}
  tongue_height: {default: 9, min: TBD, max: TBD, unit: mm, description: "Lock tongue size along Z"}
  tongue_length: {default: 15, min: TBD, max: TBD, unit: mm, description: "Lock tongue projection past the break"}
  tongue_clearance: {default: 0.6, min: TBD, max: TBD, unit: mm, description: "Total clearance between tongue and socket"}
interfaces: []             # INTF IDs this entry uses
cad: {tool: SolidCraft, version: TBD}   # version that last saved model.sc
---
## Purpose
Lets the outer wing come off for transport without a separate joiner. Each part has one job: the spar overlap carries bending, the two pins stop the wing twisting, and the screw only stops it sliding off.

Do not use it for a wing that never comes off, or where the two tubes do not slide into each other.

The maintainer asked for outer wings that come off easily for transport, each with its own spar, and for the center spar to end at the joint. The sizes and clearances were chosen by an AI model while drawing one design. They are **examples, not recommendations**.

## Mating geometry
![Dimensioned views of the telescoping wing spar joint](preview.png)

*Drawn to scale from the CAD model, except that the lock screw is turned over so its head is on top. The wing outlines are simplified.*

**Datum:** the spar axis, at the wing break. X points aft, Y points to the right wing, and Z points up. The left side is a mirror image. In the example, the break is 271 mm from the aircraft centerline.

| Feature | Center side | Outer wing side | Total clearance |
|---|---|---|---|
| Spar | 14 × 12 mm tube, ends at the break | 12 × 10 mm tube, 120 mm inside | **0 mm (nominal)** |
| Spar in its printed fitting, glued | Ø14.35 mm bore | Ø12.3 mm bore | 0.35 mm and 0.3 mm |
| Anti-twist pins, Ø4 × 38 mm | Ø4.25 mm holes, 12.5 mm deep, sliding | Ø4.2 mm holes, glued | 0.25 mm sliding, 0.2 mm glued |
| Lock tongue and socket, X × Z | Tongue 14 × 9 mm, 15 mm long | Socket 14.6 × 9.6 mm, 15.5 mm deep | 0.6 mm |
| Lock screw | Ø3.4 mm hole, lock nut glued in a pocket 5.7 mm across the flats and 4.1 mm deep, in the bottom of the tongue | Ø3.4 mm hole, Ø6.6 mm head recess in the top of the wing | 0.4 mm on a 3 mm screw |

| Position from the datum | X | Z |
|---|---|---|
| Front pin | -56 mm | -2.5 mm |
| Rear pin | +59 mm | +0.5 mm |
| Lock tongue center | -41 mm | -1.7 mm |
| Lock screw, 8.5 mm outboard of the break | -41 mm | vertical, from above |
| Seat under the screw head | -41 mm | +5.6 mm |

- **Overlap:** 120 mm is 10 times the 12 mm outer spar diameter.
- **Lock screw:** M3 × 12 cap screw, with its head on top and its nut below, following RULE-HDW-001. If the thread lets go, gravity helps keep the screw in place. The floor of the socket covers the nut while the wing is fitted.
- **Turned over from the source design:** the twin-pusher canard's CAD model has this screw going in from below. Here the hole, head recess, and nut pocket are mirrored about the middle of the tongue. The wing has the same thickness above and below the socket there, about 6.4 mm, so the same screw fits. The head sits about 0.9 mm below the top skin. The mirrored version has not been modeled in CAD or built.
- **Fitting gap:** the outer wing's root fitting starts 0.1 mm outboard of the break.

> **Fit warning.** The outer spar and the center spar bore are both 12 mm, so there is no nominal clearance. Real tubes may jam or rattle. Measure both tubes before building. This differs from the 0.2 mm default in [`conventions/`](../../conventions/README.md), and so do the other clearances. All are the design's own choices.

## Keep-out zones
- The inside of the center spar must be empty for the full overlap. No wires, glue, or plugs.
- The path of the screw and driver, from above the wing. A 12 mm cap screw is about 15 mm long with its head, so it needs more room than that above the skin.
- At least 120 mm of free space outboard to slide the wing off.
- In the example, the aileron lead crosses the joint through a Ø9 mm hole 36 mm aft of the spar axis, and is unplugged by hand.

## Loads and limits
Nothing here has been printed, load tested, or flown.

An AI model's hand calculation gave a center spar stress of about 210 MPa in a one-wheel landing and 150 MPa at 4 g. **It has not been checked**, and it does not cover the glue joints, pins, or printed fittings.

The screw is not meant to carry bending or twist. If the pins or their holes wear, the wing can twist.

Allowable load and temperature limit: `TBD`.

## Compatibility
Both sides must use the same tube sizes, pin positions, and tongue. One design uses this joint so far, with its lock screw still turned the other way. No other part has been checked against it.

**The twin-pusher canard cannot use the screw from above as drawn.** Its motor pod hangs over the screw, about 8 to 15 mm above the wing skin, so the screw and driver do not fit. It needs the screw moved clear of the pod. Otherwise it can keep the screw from below under the "No access from above" exception in RULE-HDW-001.

## How to check
1. The outer spar slides inside the center spar, and the center spar ends at the break.
2. One pin is ahead of the spar and one is behind it.
3. A screw stops the wing sliding off, and removing it is enough to release the wing.
4. The clearance between the two tubes is stated, and is based on measured tubes.
5. The lock screw's head is on top, with room above it for the screw and driver, or the design documents an exception to RULE-HDW-001.

**Pass:** all five are true. The example design does not pass the fourth and fifth checks yet.

## Open questions
- **What clearance do the real tubes have?** The nominal value is 0 mm. Is sanding or taping the outer spar to fit acceptable, or should the sizes change?
- `TBD`: the SolidCraft version and these CAD files, which could not be made because SolidCraft was not available: `model.sc`, `model.script.json`, and `exports/telescoping-wing-spar.step`.
- `TBD`: minimum and maximum for every parameter, including the shortest safe overlap.
- `TBD`: allowable load and temperature limit.
- Where should the lock screw go on the twin-pusher canard, so that it is clear of the motor pod?
- The maintainer has not yet accepted this joint in the example design.

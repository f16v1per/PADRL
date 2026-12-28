---
id: INTF-FUS-001
title: Sliding canopy rails
type: interface
summary: Removable canopy that slides aft onto two undercut rails on the fuselage, stops against a sloped face, and is held by a tight fit, with optional magnets at the front.
tags: [canopy, hatch, fuselage, rail, slide, undercut, magnet, access, removable]
status: print-tested
applies_when: FDM printed fuselages with a straight, flat seating plane and room to slide the canopy forward. The example values come from a 1 m flying wing with a fuselage about 100 mm wide.
sources: ["reference: Stunt Double, Interceptor V2 Instruction Manual, January 6th 2026, pages 2, 3, 6, 10, 11, 12, 17 and 18", "measured: Claude (AI model), 2026-12-27, from the STL files of Stunt Double's Interceptor V2, February 2025 release: Canopy Front, Canopy Rear, Nose, Fuselage Mid, Hatch", "measured: Claude (AI model), 2026-12-27, from the same canopy, nose and fuselage parts in the January 2026 release, for comparison", "experience: PADRL maintainer, who printed and test fitted the canopy, nose and fuselage, for the parts fitting well in PETG", "test: interfaces/sliding-canopy-rail/tests.md, test 1", "calculated: clearances, positions and travel, inputs shown under Mating geometry"]
related: [RULE-AVI-001, RULE-PRN-001, RULE-PRN-002]                # IDs only
updated: 2026-12-27
parameters:
  rail_inner_width: {default: 66, min: TBD, max: TBD, unit: mm, description: "Between the inner faces of the two rails, across both sides"}
  rail_stem_width: {default: 71.4, min: TBD, max: TBD, unit: mm, description: "Across the outer faces of the two rail stems"}
  rail_lip_width: {default: 76.8, min: TBD, max: TBD, unit: mm, description: "Across the outer edges of the two rail lips"}
  rail_undercut: {default: 2.7, min: TBD, max: TBD, unit: mm, description: "Seating plane up to the underside of the rail lip"}
  rail_height: {default: 5.4, min: TBD, max: TBD, unit: mm, description: "Seating plane up to the top of the rail"}
  side_clearance: {default: 0.16, min: TBD, max: TBD, unit: mm, description: "Total clearance across the canopy, at the stems and at the lips"}
  lift_clearance: {default: 0.08, min: TBD, max: TBD, unit: mm, description: "Total clearance between the canopy hook and the rail lip above it, along Z"}
  top_clearance: {default: 0.08, min: TBD, max: TBD, unit: mm, description: "Gap above the rail when the canopy is seated"}
  rail_length: {default: 122, min: TBD, max: TBD, unit: mm, description: "Front end of the rail to the datum"}
  slot_end_gap: {default: 3, min: TBD, max: TBD, unit: mm, description: "Front end of the rail to the closed end of the slot"}
  stop_angle: {default: 35, min: TBD, max: TBD, unit: deg, description: "Slope of the end stop to the seating plane"}
  magnet_position: {default: 175, min: TBD, max: TBD, unit: mm, description: "Datum forward to the magnet centers"}
  magnet_spacing: {default: 40, min: TBD, max: TBD, unit: mm, description: "Between the left and right magnet centers"}
  magnet_pocket_diameter: {default: 6.4, min: TBD, max: TBD, unit: mm, description: "Pocket for a 6 mm magnet"}
  magnet_pocket_depth: {default: 3.2, min: TBD, max: TBD, unit: mm, description: "Pocket for a 3 mm thick magnet"}
  sample_width: {default: 100, min: TBD, max: TBD, unit: mm, description: "Width of the modeled sample"}
  sample_front: {default: 190, min: TBD, max: TBD, unit: mm, description: "Modeled length ahead of the datum"}
  sample_aft: {default: 30, min: TBD, max: TBD, unit: mm, description: "Modeled fuselage behind the datum"}
  sample_height: {default: 14, min: TBD, max: TBD, unit: mm, description: "Modeled canopy height"}
  sample_base: {default: 12, min: TBD, max: TBD, unit: mm, description: "Modeled fuselage depth below the seating plane"}
interfaces: []             # INTF IDs this entry uses
cad: {tool: SolidCraft, version: 0.75.0}   # version that last saved model.sc
---
## Purpose
Gives quick access to a large opening in the top of the fuselage without screws. The canopy slides aft onto two rails, which stop it lifting. The original design uses magnets at the front to stop it sliding off. This is one way to meet RULE-AVI-001.

The maintainer printed the canopy, nose, and fuselage of the Interceptor V2 and test fitted them. They report that the parts fit well in PETG without sanding ([test 1](tests.md)). The fit was tight enough that they left the magnets out. The aircraft has not been flown by the maintainer.

Do not use it where the seating plane is curved, or where something ahead of the canopy, such as a nose propeller, blocks it from sliding forward.

## Mating geometry
**Credit:** the reference geometry comes from the Interceptor V2, designed by Stunt Double and [published on Thingiverse](https://www.thingiverse.com/thing:6946673).

![Section across the rail, front end of the rail, and the canopy seated and released](preview.png)

*All four views are drawn to scale from `model.sc`. The outer shapes are simplified.*

**Datum:** the point on the centerline where the sloped end stop meets the seating plane. X points aft, Y points to the right wing, and Z points up. On the Interceptor V2, the datum is 210 mm behind the nose tip.

### Rail and slot
Each rail stands on the fuselage and has a lip that points outward. The canopy has a matching slot, with a hook that sits under the lip. Widths are measured across both sides of the aircraft.

| Feature | Fuselage | Canopy | Total clearance |
|---|---|---|---|
| Width across the stems | 71.4 mm | 71.56 mm slot | 0.16 mm |
| Width across the lips | 76.8 mm | 76.96 mm slot | 0.16 mm |
| Space under the lip, and the hook in it | 2.7 mm | 2.62 mm hook | 0.08 mm |
| Rail height, and the slot above it | 5.4 mm | 5.48 mm slot | 0.08 mm |
| Inner faces | 66 mm | 66 mm | Flush |

- **Lip:** 2.7 mm thick, and it overhangs the stem by 2.7 mm on each side.
- **Play:** a seated canopy can move 0.08 mm to either side and lift 0.08 mm.
- These clearances are tighter than the 0.2 mm default in [`conventions/`](../../conventions/README.md). They are the original designer's choice.

### Along the slide
| Feature | Position or size |
|---|---|
| Front end of the rail | 122 mm ahead of the datum |
| Front corner of the lip, seen from above | 2.7 mm radius, which guides the canopy on |
| Closed front end of the slot | 125 mm ahead of the datum, so 3 mm clear of the rail |
| End stop | Slopes up and aft at 35°, 0 mm nominal gap |
| Forward travel to release the canopy | 126 mm |

The canopy stops against the sloped face, not against the end of the slot. The 3 mm gap makes sure of that. The slot runs out through the sloped back face of the canopy, so the canopy slides on from the front.

### Magnets
| Feature | Value |
|---|---|
| Magnet | Round, 6 mm diameter × 3 mm thick |
| Pocket, in both parts | 6.4 mm diameter × 3.2 mm deep, open at the seating plane |
| Position | 175 mm ahead of the datum, 20 mm to each side of the centerline |

The original design uses two facing pairs, so four magnets. The maintainer's build has the pockets but no magnets. With each magnet at the bottom of its pocket, the two in a pair are 0.4 mm apart.

### Joints in the printed parts
On the Interceptor V2, both the canopy and the rails are split into two printed parts. The canopy joint is 70 mm ahead of the datum and the nose joint is 30 mm ahead of it, so a step at one joint does not meet a step at the other when the canopy is seated. Two pieces of filament align the canopy joint.

**CAD model:** `Fuselage` and `Canopy` are simplified samples of the two sides at full length. Copy the rails, slot, stop, and magnet pockets into the real parts. The `sample_` parameters only set how much is modeled.

## Keep-out zones
- **Ahead of the canopy:** 126 mm of free space to slide it off.
- **Rails and slot:** keep wires, straps, glue, and support remains out of them.
- **Between the rails:** equipment that stands above the seating plane must clear the inside of the canopy along the whole slide, not only when it is seated.

## Loads and limits
| Movement | What stops it |
|---|---|
| Up | The rail lips, and the magnets at the front if fitted |
| Sideways | The rails |
| Aft | The sloped end stop |
| Forward | Friction, and the magnets if fitted |

- **Front of the canopy:** the rails start 88 mm behind the nose tip. Ahead of them, only the stiffness of the canopy and any magnets hold it down.
- **End stop:** because it slopes, pushing the canopy aft also pushes it up against the rail lips.
- **Without magnets:** only friction stops the canopy sliding forward. Friction can drop as the rails wear, and it depends on the printer and material. Holding the canopy this way has not been tested in flight.
- **Likely failures:** a lip or hook cracking at its sharp inner corner, a magnet pulling out of its glue, and the slot binding if a joint is glued out of line.

Allowable lift, magnet holding force, and temperature limit: `TBD`.

## Compatibility
- **Releases:** the rail, slot, and end stop are the same size in the February 2025 and January 2026 releases of the Interceptor V2.
- **Rear hatch:** the Interceptor V2 uses the same rail section for its rear hatch, but there the rails are on the hatch and the slot is in the fuselage.
- **Other aircraft:** the manual says the same canopy also fits Stunt Double's Raider.

**Print settings:** the maintainer's test fit used Elegoo Rapid PETG on a Rat Rig V-Core 3.1, with the designer's Slicer Profile #1, a light-weight profile: 0.2 mm layers, a 0.42 mm line width, 1 wall, 3 top and bottom layers, 4% cubic infill, and supports and brim on. The designer recommends PLA+ for the aircraft, and says PETG is less rigid and best kept to the canopy parts. The STL files stand on end, so each layer contains the full rail or slot section. The closed end of the slot then prints as a small overhang.

**Difference from RULE-PRN-002:** the long edges of the rail and slot are sharp, not chamfered. Only the front corner of the lip is rounded. The maintainer's parts fit well without the chamfers.

## How to check
1. Let the glue in the canopy joint set fully before the first fit, as the manual warns.
2. The canopy slides on by hand along the full travel without binding, including across both printed joints.
3. The back of the canopy touches the end stop along both sides, and the outer skins line up.
4. The seated canopy cannot be lifted off the rails.
5. If magnets are fitted, each pair attracts. With or without them, the canopy stays seated when the nose is pointed straight down.

**Pass:** all five are true.

## Open questions
- Is a PETG nose and fuselage stiff enough in flight? Only the fit has been tested.
- Does the tight fit hold the canopy in flight without magnets, and does it loosen with use? The maintainer has not flown it.
- Do the magnets fit their pockets and hold the canopy? The maintainer has not installed them.
- Do these clearances work in other materials and on other printers, or is the 0.2 mm default safer? No other value has been compared.
- Would a small fillet at the inner corners of the lip and hook help prevent cracks, as in RULE-PRN-001?
- `TBD`: minimum and maximum for every parameter.
- `TBD`: allowable lift, magnet holding force, and temperature limit.

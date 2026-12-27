---
id: INTF-CTRL-002
title: Carbon rod hinge for control surfaces
type: interface
summary: Full-length hinge where a 3 mm carbon rod runs through the round nose of a control surface and three supports in the wing.
tags: [hinge, carbon-rod, control-surface, elevon, aileron, cove, removable]
status: draft
applies_when: FDM printed wings and control surfaces with a straight hinge axis and enough thickness for a 3.3 mm bore. The example values come from a 1 m flying wing with a 230 mm elevon.
sources: ["reference: Stunt Double, Interceptor V2 Instruction Manual, January 6th 2026, pages 3, 5, 6, 15 and 19", "measured: Claude (AI model), 2026-12-27, from the STL files of Stunt Double's Interceptor V2, February 2025 release: Wing Servo L, Wing Inner L, Wing Outer L, Elevon Inner L, Elevon Outer L", "measured: Claude (AI model), 2026-12-27, from the same parts in the January 2026 release, for comparison", "experience: PADRL maintainer, who built the aircraft around May 2025, for the hinge spacing working well and the hinges working with minimal cleanup and no sanding", "calculated: rod length, clearances and distances along the rod, inputs shown under Mating geometry"]
related: [RULE-CTRL-010, COMP-CTRL-001]                # IDs only
updated: 2026-12-27
parameters:
  rod_diameter: {default: 3, min: TBD, max: TBD, unit: mm, description: "Carbon rod, nominal diameter"}
  bore_clearance: {default: 0.3, min: TBD, max: TBD, unit: mm, description: "Total clearance between rod and bore, same in the wing and the surface"}
  nose_radius: {default: 3.6, min: TBD, max: TBD, unit: mm, description: "Rounded front of the control surface, from the hinge axis"}
  skin_gap: {default: 0.55, min: TBD, max: TBD, unit: mm, description: "Gap between the nose and the cove, on one side, not a total"}
  lug_length: {default: 5, min: TBD, max: TBD, unit: mm, description: "Center support size along the hinge axis"}
  lug_overhang: {default: 0.4, min: TBD, max: TBD, unit: mm, description: "How much larger the rounded end of the center support is than nose_radius"}
  lug_side_clearance: {default: 1, min: TBD, max: TBD, unit: mm, description: "Total clearance between the center support and its notch, along the hinge axis"}
  notch_gap: {default: 0.55, min: TBD, max: TBD, unit: mm, description: "Gap between the aft end of the center support and the notch floor"}
  skin_slope: {default: 4.5, min: TBD, max: TBD, unit: deg, description: "Slope of the upper and lower skins to the chord line"}
  sample_span: {default: 30, min: TBD, max: TBD, unit: mm, description: "Length of the modeled sample along the hinge axis"}
  sample_wing_chord: {default: 16, min: TBD, max: TBD, unit: mm, description: "Modeled wing ahead of the hinge axis"}
  sample_surface_chord: {default: 22, min: TBD, max: TBD, unit: mm, description: "Modeled control surface behind the hinge axis"}
interfaces: []             # INTF IDs this entry uses
cad: {tool: SolidCraft, version: 0.75.0}   # version that last saved model.sc
---
## Purpose
Hinges a control surface on one carbon rod along its whole length. The rod also stiffens the hinge line. The surface comes off again when the rod is pulled out.

The maintainer printed and built the Interceptor V2 around May 2025 but has not flown it. They report that the hinges worked with minimal cleanup after printing and no sanding, and that the finished hinge has very little play.

Do not use it on a curved hinge line, or where the surface is too thin to leave walls around the bore. For a hinge without a rod, see COMP-CTRL-001.

## Mating geometry
**Credit:** the reference geometry comes from the Interceptor V2, designed by Stunt Double and [published on Thingiverse](https://www.thingiverse.com/thing:6946673).

![Section between supports, cut through the center support, and hinge spacing along the wing](preview.png)

*A and B show `model.sc`. C shows the support positions on the Interceptor V2.*

**Datum:** the hinge axis, at the middle of the center support. X points aft, Y points to the right wing along the hinge axis, and Z points up.

### Rod and bores
| Feature | Wing | Control surface | Rod | Total clearance |
|---|---|---|---|---|
| Diameter | 3.3 mm bore | 3.3 mm bore | 3.0 mm | 0.3 mm in each part |

- The bore size is the same in all three supports and through the whole elevon. The rod is a loose fit in both parts and is not glued.
- **Play:** the surface can shift up to 0.3 mm sideways from its centered position, 0.15 mm at each of the two fits. RULE-CTRL-010 uses this to check the skin gap.
- This is looser than the 0.2 mm default in [`conventions/`](../../conventions/README.md). The designer still calls the tolerances very tight, and advises printing one wing panel and one elevon piece first to test the rod.

### Nose and cove
The front of the surface is round and centered on the rod. The wing's trailing edge is a hollow curve, or cove, around the same axis. RULE-CTRL-010 gives the gap between them and how it changes along the span.

`model.sc` uses the sizes next to the center support, with one constant section. On the Interceptor V2 the nose tapers with the wing, from about 4.1 mm radius near the root to 3.1 mm near the tip. There the bore has about 1.4 mm of material ahead of it.

### Hinge spacing
The maintainer reports that this spacing works well. Distances are along the wing span. The hinge axis is swept 14.6°, so divide by cos 14.6° for distances along the rod.

| Part of the hinge line, root to tip | Along the span | Along the rod |
|---|---|---|
| Root support | 34.5 mm | 35.7 mm |
| Clear length, inboard | 110.5 mm | 114.2 mm |
| Center support | 5.0 mm | 5.2 mm |
| Clear length, outboard | 115.5 mm | 119.4 mm |
| Tip support | 34.5 mm | 35.7 mm |
| **Total** | **300 mm** | **310 mm** |

- The total matches the 310 mm rod in the manual.
- The center support sits close to the middle, where the two elevon pieces join.
- The January 2026 release is slightly longer, with clear lengths of 115.5 mm and 120.5 mm along the span. Its bores add up to about 318 mm along the rod, but its manual still lists a 310 mm rod.

### End clearances
| Place | Clearance |
|---|---|
| Elevon in its bay, along the span | 1.0 mm total (231 mm bay, 230 mm elevon) |
| Center support in its notch, along the span | 1.0 mm total (6.0 mm notch, 5.0 mm support) |
| Center support to the notch floor | 0.55 mm |

The end of the center support is round and centered on the rod, so the notch floor stays clear as the surface turns.

The January 2026 release keeps the same bores and end clearances, but has only 0.37 mm to the notch floor. The maintainer expects its fits to work too, based on the 2025 build. They have not built it.

**CAD model:** `Wing`, `Control surface`, and `Rod` are a short sample of the joint at the center support. Copy the shapes into the real parts. The `sample_` parameters only set how much is modeled. The slope of 4.5° is the average of the Interceptor's upper and lower skins, 5.5° and 3.5°.

## Keep-out zones
- **Rod path:** leave a straight path to push the rod in from the wing root and to pull it out again. On the Interceptor V2, the wing comes off the fuselage first.
- **Bores:** keep horn screws, glue, and wires out of them.
- **Cove:** keep hinge tape, glue, and brim remains out of the gap.

## Loads and limits
The rod carries the air load on the surface into the three supports, and bends between them. The horn also pushes and pulls on the hinge line, so place it near a support where possible. On the Interceptor V2 it is at the root end of the elevon, next to the root support.

Likely failures are the center support breaking off along its print layers, the rod wearing the bores, and the surface binding if the wing bends.

**Travel:** with the manual's largest roll, pitch, and reflex added together, the elevon moves about 25 mm (14 + 8 + 3). At the root, where the trailing edge is 49 mm behind the axis, that is about 31°. The skin gap changes by less than 0.1 mm up to 35° each way.

Allowable load, longest safe clear length, and temperature limit: `TBD`.

## Compatibility
A wing and surface fit each other when they use the same hinge axis, nose radius, gap, and support positions. Parts from the February 2025 and January 2026 releases of the Interceptor V2 do not mix, because the sweep and lengths differ.

**Print settings:** the designer prints these parts in PLA+, with 0.2 mm layers, 1 wall, and 4% cubic infill. The STL files stand on end, so the nose, cove, and bores are printed as smooth curves in each layer.

## How to check
1. The rod slides through each part by hand before assembly.
2. With the rod in place, the surface drops under its own weight and does not bind anywhere in its travel.
3. The surface has a little free movement along the span and does not rub at either end or at the center support.
4. The rod cannot slide out in flight. On the Interceptor V2, the fuselage closes the root end and the winglet closes the tip end.

**Pass:** all four are true.

## Open questions
- How does the hinge hold up in flight? The maintainer has built it but not flown it.
- How far apart can supports be before the rod bends too much? Only this spacing is recorded.
- Do the tighter gaps of the January 2026 release work without sanding? Nobody has reported a build here.
- Is 0.3 mm of bore clearance the best value? No other value has been compared.
- `TBD`: minimum and maximum for every parameter.
- `TBD`: allowable load, longest safe clear length, and temperature limit.

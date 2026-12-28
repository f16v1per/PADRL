---
id: CONC-WING-001
title: Vase-mode wings
type: concept
summary: How a wing's skin, ribs, and spar tubes can be printed as one unbroken line per layer, and what that gains and costs.
tags: [wing, vase-mode, spiral, single-wall, lw-pla, rib, slit, slicer, weight]
status: draft
applies_when: FDM printed wing panels standing on end, with the span along the print direction, in one material and one wall
sources: ["reference: Danie Conradie, A Guide To 3D Printing Model Aircraft Wings, Hackaday, 2022-08-26, https://hackaday.com/2022/08/26/a-guide-to-3d-printing-model-aircraft-wings/", "reference: Danie Conradie, Optimising An RC Tilt-Rotor VTOL, Hackaday, 2022-08-22, https://hackaday.com/2022/08/22/optimising-a-rc-tilt-rotor-vtol/", "reference: video How I Designed a 3D Printed Wing, linked from the Hackaday guide, https://www.youtube.com/watch?v=QJjhMan6T_E", "reference: Vase mode wing with double wing spars (NACA 4412), Printables model 519332, https://www.printables.com/model/519332-vase-mode-wing-with-double-wing-spars-naca-4412", "measured: Claude (AI model), 2026-12-27, from the VTOL wing STL and the 180 mm NACA 4412 STEP file supplied by the PADRL maintainer", "calculated: test slices in OrcaSlicer, settings shown under How it works"]
related: [PROC-WING-001, RULE-PRN-003, RULE-PRN-004, RULE-SPAR-001, RULE-WING-002]                # IDs only
updated: 2026-12-27
---
## Summary
Vase mode, also called spiral mode, prints a part as one line that climbs without stopping. It normally makes a hollow shell with nothing inside. A vase-mode wing gets around this with very thin slits cut into a solid model: the outline follows each slit in and back out, which draws the ribs and spar tubes without ever breaking the line.

## How it works
**The model is solid, and the slits are the structure.** The slicer prints only the outline of each layer and leaves the inside empty. A plain solid airfoil would give a bare skin. Each slit is an extra piece of outline, so it becomes a wall.

![One layer drawn as a single line, two enlarged details, and the rib pattern from above](vase-mode-wings-single-line-layer.png)

*Illustration only. Toolpath from the 180 mm NACA 4412 example. The airfoil, spar positions, and rib spacing are not design recommendations.*

- **Ribs:** a slit opens through the skin and runs inward. The line goes in along one side and returns along the other, so each rib is two lines side by side.
- **Split ribs:** upper and lower ribs stop just short of each other. If a slit ran from skin to skin, it would cut the wing into separate pieces.
- **Spar tubes:** a hole alone would be a second loop. A slit from the hole through one skin joins it to the outline. A second slit runs toward the other skin but stops short, which supports the tube on that side.
- **Lightening holes:** where a rib is left out, there is no slit and so no plastic. The examples keep a strip about 2 mm deep along the skin, which acts as a small stiffener.
- **Diagonal ribs:** the wing prints standing on end, so a rib straight across the chord would be a flat ceiling in mid-air. Ribs that lean and cross each other move only a little on each layer.

**Why it is used.** Lightweight foaming PLA (LW-PLA) keeps oozing when the extruder stops. Printing without stops avoids the problem. Tom Stanton developed this wing method for that reason, and Hackaday reports that it took about three weeks of experiments.

**What two example files show**

| Feature | VTOL wing | NACA 4412 wing |
|---|---|---|
| Chord × panel span | 200 × 160 mm | About 175 × 180 mm |
| Spar tube holes | 14.3 mm | 16 mm and 10 mm, 65 mm apart |
| Rib slit width | 0.1 mm | 0.1 mm |
| Spar slit width | 0.01 mm | 0.1 mm |
| Rib lean from vertical | About 56° | 45° |
| Gap between upper and lower ribs | 1.0 mm | 0.6 mm |

The NACA file closely resembles the Printables remix of Tom Stanton's wing, but its spar sizes and spacing differ from that listing.

**What the slicer makes of them.** Test slices in OrcaSlicer, using a 0.4 mm nozzle, 0.45 mm line, 0.2 mm layers, and ordinary PLA at 1.24 g/cm³. The plain wing has the same outline and spar holes, with 1 wall and 5% gyroid infill.

| Wing | Vase mode | Plain wing with infill | Difference |
|---|---|---|---|
| VTOL, 160 mm span | 47.7 g, 2 h 4 min | 75.8 g, 2 h 19 min | 37% lighter |
| NACA 4412, 180 mm span | 55.6 g, 2 h 18 min | 76.2 g, 2 h 35 min | 27% lighter |

With suitable slicer settings, both vase-mode wings had no travel moves in any layer checked. These are slicer estimates, not weighed prints, and they do not compare strength.

## Trade-offs
| Choice | What improves | What gets worse |
|---|---|---|
| Vase mode instead of walls and infill | No stops, so less oozing; lighter in the slices above | One line of skin; the structure has to be drawn in CAD |
| Wider slits | The slicer is less likely to seal them | The two lines of a rib sit farther apart and may not fuse |
| Narrower slits | The two lines sit closer and fuse more easily | The slicer may seal them and break the single line |
| Closer ribs | The skin has shorter unsupported areas | More plastic, and more rib marks on the skin |
| Ribs leaning farther from vertical | Fewer ribs are needed to cover the chord | Each layer overhangs the last by more |
| Larger lightening holes | Less weight | Less rib to carry load between the skins |

- **The skin is only as good as its seams.** Every rib slit opens through the skin. The skin becomes a closed tube again only if the lines on each side fuse, and a closed tube is what resists twist. In the examples, the lines are nominally about 0.14 mm to 0.18 mm apart, so fusing depends on flow or foaming.
- **Loads along the span pull layers apart.** The wing prints standing on end, and FDM parts are usually weakest between layers. Tom Stanton's aircraft uses carbon tubes as its wing spars.
- **Rib marks show.** A faint diagonal grid is visible on the skin in the supplied photo of a printed wing.
- **Some other PADRL methods do not carry over directly.** The bores in RULE-PRN-003 and the channel in RULE-WING-002 are separate loops, so each would need its own slit to work here.

## Related rules
RULE-SPAR-001 covers the center spar. RULE-PRN-004 explains why joints between layers are weak. RULE-PRN-003 and RULE-WING-002 add walls to wings that are not printed in vase mode. PROC-WING-001 gives the design steps.

## Open questions
- How strong and stiff are these wings compared with a wing of the same weight that has infill? No bending or twist test is recorded.
- How well do the two lines of a rib fuse, in ordinary PLA and in LW-PLA? No cut sections or test prints are recorded.
- How much lighter is a wing in LW-PLA? The masses above use ordinary PLA.
- How do taper, sweep, and control surfaces change the method? Hackaday describes it as mainly for straight wings, but expects it to adapt to taper and sweep.
- The Printables page could not be opened by the AI model. Its details come from a search listing and need a person to check them.

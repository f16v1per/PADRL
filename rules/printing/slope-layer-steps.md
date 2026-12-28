---
id: RULE-PRN-004
title: Slope the corner where a wide layer steps to a narrow one
type: rule
summary: Add a chamfer or fillet where the printed shape jumps from a wide layer to a narrow one, to strengthen the bond between layers.
tags: [layer-adhesion, z-strength, chamfer, fillet, print-orientation, control-horn, wing-box]
status: print-tested
applies_when: Loaded FDM parts where the cross-section changes abruptly from one layer to the next, in any filament that is weaker between layers
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design", "calculated: joint size at the step, and software strength estimates for the control horns, inputs shown under Why"]
related: [COMP-SRV-001, CONC-WING-001, RULE-CTRL-005, RULE-PRN-001, RULE-PRN-005, RULE-SPAR-002]                # IDs only
updated: 2026-12-28
evidence: ["Established practice: a common 3D printing consideration for decades, per the PADRL maintainer"]
strength: should
---
## Rule
Where a part steps from a wide layer to a much narrower one at a 90° angle, add a chamfer or fillet so the change is spread over several layers. Even a small one of a few millimeters or less helps.

If there is no room for a chamfer or fillet, consider a filament whose strength is closer to equal in all directions, such as TPU or PCTG.

![Side view of printed layers at a sharp step and at a sloped step](slope-layer-steps-side-view.png)

*Illustration only. Layers are drawn thicker than normal. Shapes and sizes are not design recommendations.*

## Why
FDM parts are usually weakest between layers. Seen from the side, a sudden step makes the layers form an L shape. All of the load has to cross from the wide part to the narrow part through a single layer bond, right where the sharp corner concentrates stress. A slope widens that bond and moves the change in shape across several layers.

**How much wider:** for a wall 3 mm thick with a 1 mm chamfer on both sides:

- The bond at the step is 5 mm wide instead of 3 mm, or about 1.7 times the area
- Its resistance to bending is (5 ÷ 3)² = about 2.8 times as high

Above the slope, the wall is still 3 mm thick, so the whole wall does not get that much stronger.

**Example, control horns.** The maintainer's 80 mm EDF jet prints each horn flat on its blade. Slopes of 1 mm at 45° were added where the rib steps up from the blade and where the foot meets the rib. Software estimates of the safety factor under a full servo pull:

| Horn | Sharp corners | 1 mm slopes |
|---|---|---|
| Flap | 8.0 | 11.7 |
| Tail | 4.0 | 5.6 |

The weakest point was still the bond between layers. These are estimates, not test results.

**Example, fuselage wing box.** On the same jet, the fuselage section prints standing on its aft end. At the front faces of the wing boxes, the layers change suddenly from the full box and its decks to a thin keel. These steps are still sharp in the model, so this is a place to apply the rule. The box already has 1.5 mm fillets, but they run along the print direction and do not soften these steps.

The design has not been printed, load tested, or flown.

[RULE-PRN-001](fillet-stressed-corners.md) covers stressed internal corners in general. One chamfer or fillet can meet both rules.

## Exceptions
**A part has to seat there.** Leave the corner sharp if a slope would stop another part from fitting, or add a matching chamfer to that part. The horn's corners inside its slot were left sharp for this reason.

**Unloaded steps.** Steps that carry no meaningful load can stay sharp.

**A different print orientation.** If the part can be turned so the load runs along the layers instead of across them, the step matters less.

## How to check
1. Set the part in its print orientation and look at it from the side.
2. Find every place where a wide layer meets a much narrower one at about 90°, going up or down.
3. **Pass:** each loaded step has a chamfer or fillet, the design explains which exception applies, or the part uses a filament chosen for its strength between layers.

## Open questions
- `TBD`: a recommended size, for example by wall thickness. The 1 mm slopes on the horns are one example.
- Is a chamfer better than a fillet where the shape gets wider going up? The top of a fillet there is close to a flat overhang, while a 45° chamfer is not.
- How strong are TPU and PCTG between layers? No datasheet or test has been recorded here. TPU is also flexible, so it may not suit parts that must stay stiff.

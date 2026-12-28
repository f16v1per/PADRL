---
id: RULE-CTRL-007
title: Keep pushrods clear through their full travel
type: rule
summary: Make sure a pushrod and its clevises cannot touch the airframe anywhere in their travel, by removing skin under them if needed.
tags: [pushrod, clevis, servo, binding, clearance, skin, linkage]
status: flight-tested
applies_when: Control linkages with a pushrod that runs close to the skin, especially with a recessed servo or a short servo arm
sources: ["experience: PADRL maintainer", "calculated: drop of the servo arm's end, inputs shown under Why"]
related: [RULE-CTRL-002, RULE-CTRL-003, RULE-CTRL-008, RULE-SRV-001]                # IDs only
updated: 2026-12-27
evidence: ["Geometry: a part that touches the airframe during its travel can bind"]
strength: must
---
## Rule
Keep the pushrod, clevises, and servo arm clear of the airframe through their full travel in both directions. If they come too close, cut a channel in the skin under the pushrod, deepest at the servo and tapering out toward the trailing edge.

![Side view of a clevis hitting flat skin at full travel, and clearing a tapered channel](pushrod-clearance-side-view.png)

*Illustration only. The proportions are invented. Shapes, depths, and angles are not design recommendations.*

![Pushrod running over a tapered channel in the skin, seen from above](pushrod-clearance-top-view.png)

*Illustration only. Simplified drawing, not to scale. Shapes and sizes are not design recommendations.*

## Why
If a pushrod or clevis touches the skin, it can bind. The surface may then stop short, move unevenly, or stick, and the servo works harder and draws more current.

A linkage that is clear at neutral can still hit. The end of the servo arm moves in an arc, so it drops toward the skin as it swings. A recessed servo with a short arm starts close to the skin, so it has little room to spare.

`drop = arm length × (1 − cos(angle from upright))`

For a 12 mm arm that points straight out from the skin at neutral:

| Arm angle from neutral | Drop toward the skin |
|---|---|
| 30° | 1.6 mm |
| 45° | 3.5 mm |
| 60° | 6.0 mm |

The 12 mm arm is only an example. The clevis is also wider than the rod, so it usually touches first.

The channel drawing is based on one printed aircraft. On it, the servo sits well below the surface and has a short arm. Several millimeters of skin were removed under the pushrod. The channel tapers out toward the trailing edge, so skin is removed only where the linkage needs the room.

## Exceptions
**Pushrod guides.** A guide or sleeve may touch the pushrod on purpose if it lets the rod slide freely.

**Other ways to get clearance.** Raising the servo or using a longer arm can replace the channel. A longer arm also changes how far the surface moves and how much load the servo sees.

## How to check
1. In CAD, move the linkage to full travel in both directions, including trim and any mixed functions. Look for contact at several positions in between.
2. Include the clevises, their pins and retaining clips, and the servo arm screw.
3. On the finished aircraft, move the surface slowly through its full travel by servo. Repeat while pressing on the surface to flex the linkage.
4. **Pass:** nothing touches at any position, and the surface moves smoothly without the servo straining or buzzing.

## Open questions
- `TBD`: the smallest gap to leave at full travel, allowing for flex and print variation.
- `TBD`: the depth and length of the example channel. "Several millimeters" is the maintainer's description, not a measurement.
- How thin can the skin under the channel be before it needs reinforcement?

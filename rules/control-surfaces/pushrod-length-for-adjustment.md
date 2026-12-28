---
id: RULE-CTRL-003
title: Leave room for an adjustable pushrod
type: rule
summary: Place the servo so the arm and horn holes are at least 50 mm apart when the pushrod is a threaded rod with a clevis at each end.
tags: [servo, pushrod, clevis, linkage, control-surface]
status: flight-tested
applies_when: Pushrods made from a threaded rod with a clevis at each end, about M2 size
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design", "calculated: exposed rod length, inputs shown under Why"]
related: [RULE-CTRL-002, RULE-CTRL-004, RULE-CTRL-007, RULE-CTRL-008]                # IDs only
updated: 2026-12-27
evidence: ["Established practice: many RC aircraft already leave this room, per the PADRL maintainer"]
strength: should
---
## Rule
Leave at least 50 mm between the servo arm hole and the control horn hole when the pushrod is a threaded rod with a clevis at each end.

If there is not enough room, turn the servo around so its arm is at the end farther from the hinge, or move the servo away from the hinge.

![Side view of a pushrod that is too short and one with enough room](pushrod-length-for-adjustment-side-view.png)

*Illustration only. The clevis size is assumed, and the shapes are not design recommendations.*

## Why
Both clevises have to fit between the two holes, with threaded rod left between them so the length can be adjusted.

Exposed rod = hole-to-hole distance − 2 × clevis length, measured from the clevis pin to its threaded end. For example:

| Hole to hole | Clevis length (assumed) | Exposed rod |
|---|---|---|
| 40 mm | 20 mm | 0 mm |
| 50 mm | 20 mm | 10 mm |

The maintainer's 80 mm EDF jet uses 50 mm. Its servos were turned around to get it, and the flap servo was moved outboard. That design has not been printed, load tested, or flown.

## Exceptions
**Other pushrod types.** A bent wire or fixed-length pushrod does not need this length. Longer or shorter clevises change the minimum: use the formula above with the real clevis length.

## How to check
1. Set the control surface and the servo arm to neutral.
2. Measure from the center of the servo arm hole to the center of the horn hole.
3. **Pass:** the distance is at least 50 mm, or the design shows that its own clevises fit with rod exposed between them.

## Open questions
- The 20 mm clevis length is assumed. The real clevises have not been chosen or measured.
- How much exposed rod is needed for a useful adjustment range? `TBD`

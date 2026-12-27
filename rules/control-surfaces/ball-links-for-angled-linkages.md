---
id: RULE-CTRL-008
title: Use a ball link when the linkage is not square to the hinge
type: rule
summary: Connect the pushrod with a ball link instead of a clevis when the control horn or pushrod is not perpendicular to the hinge axis.
tags: [ball-link, clevis, pushrod, control-horn, hinge, swept-hinge, linkage]
status: draft
applies_when: Control linkages where the horn or pushrod is not perpendicular to the hinge axis, such as a fore-and-aft pushrod on a swept hinge
sources: ["experience: PADRL maintainer", "calculated: rotation of the horn about a swept hinge, inputs shown under Why", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design"]
related: [RULE-CTRL-001, RULE-CTRL-002, RULE-CTRL-003, RULE-CTRL-007]                # IDs only
updated: 2026-12-27
strength: should
---
## Rule
If the control horn or the pushrod is not perpendicular to the hinge axis, connect the pushrod to the horn with a ball link, not a clevis.

If you can, avoid the problem: set the horn, pushrod, and servo square to the hinge, as in RULE-CTRL-002.

![A horn on a swept hinge moving sideways, a clevis forced apart, and a ball link that swivels](ball-links-for-angled-linkages-top-view.png)

*Illustration only. Sweep, tilt, and spreading are exaggerated. Shapes and sizes are not design recommendations.*

## Why
A horn always swings square to its hinge. On a swept hinge with a fore-and-aft pushrod, the horn therefore moves inboard and outboard as well as fore and aft. A horn that lines up with the pushrod also leans to one side as it swings.

A clevis turns only around its pin. It cannot follow the sideways movement or the lean, so the horn pushes the two sides of the clevis apart. The clevis can then wear, break, or come off the horn, and the surface is no longer controlled.

A ball link swivels in every direction within its limit, so it follows both movements.

- `sideways movement = horn height × sin(surface angle) × sin(hinge angle)`
- `lean = arcsin(sin(surface angle) × sin(hinge angle))`

The hinge angle is how far the linkage is from square to the hinge. For a horn hole 12 mm from the hinge axis, with the surface moved 30°:

| Hinge angle | Sideways movement, each way | Lean of the horn |
|---|---|---|
| 0° | 0 mm | 0° |
| 15° | 1.6 mm | 7° |
| 30° | 3.0 mm | 14° |

The 12 mm and 30° are example inputs, not recommendations.

**Two ways to handle a swept hinge:**
- One printed aircraft has a horn printed as part of the surface, lined up with the pushrod instead of square to the hinge. It uses clevises, and this rule recommends ball links for it.
- The maintainer's 80 mm EDF jet has hinges swept 24° on its wing. Its horns and servos are turned to stay square to the hinge, so clevises suit it. That design has not been printed, load tested, or flown.

## Exceptions
**Square linkages.** A clevis is suitable when the horn, pushrod, and servo arm all move in one plane, square to the hinge.

**Other joints that allow the movement.** Another connector is acceptable if it is shown to follow the full sideways movement and lean without being forced.

## How to check
1. Look straight along the hinge axis. Check whether the horn and pushrod lie flat in the view through the full travel.
2. If they do not, calculate the sideways movement and lean at full travel, or measure them in CAD.
3. **Pass:** the linkage is square to the hinge, or it uses a ball link whose swivel limit is greater than the lean at full travel.
4. On the finished aircraft, move the surface to full travel both ways. Nothing should spread, twist, or bind.

## Open questions
- `TBD`: the largest hinge angle at which a clevis is still acceptable.
- Is a ball link also needed at the servo end? The pushrod changes angle slightly there too.
- `TBD`: the swivel limit of the ball links to be used. Take it from their datasheet.
- The ball sits to one side of the horn, which adds a bending load. How stiff must a printed horn be to carry it?

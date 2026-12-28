---
id: RULE-SPAR-001
title: Run the center spar through the fuselage
type: rule
summary: Use one unbroken spar across the fuselage instead of two spars that stop at a center block.
tags: [spar, wing-box, center-section, carbon-tube]
status: reviewed
applies_when: Aircraft whose wing bending is carried by a tube or rod spar
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's twin-pusher canard design"]
related: [COMP-WING-001, CONC-WING-001, INTF-WING-002, PROC-WING-001, RULE-AVI-003, RULE-GEAR-003, RULE-SPAR-002]
updated: 2026-12-28
strength: should
---
## Rule
Run one unbroken main spar through the fuselage, from one side of the center section to the other. Do not end the left and right spars at a block in the middle.

Put any wing break outboard of the fuselage, where outer panels can connect with their own spars.

![Front view of a spar interrupted at a center block and a spar that runs through](continuous-center-spar-front-view.png)

*Illustration only. The sketch shows relative position, and its shapes and sizes are not design recommendations.*

## Why
The maintainer's experience is that a spar interrupted at the wing box is not enough on its own. With a break there, the printed block has to carry the wing bending from one spar to the other. With a continuous spar, the spar carries it.

Example: the maintainer's twin-pusher canard first had two tubes ending at a printed center block. It now has one 14 mm outside, 12 mm inside carbon tube, 542 mm long, passing through the wing box and ending 271 mm from the centerline on each side. These sizes are an example, not a recommendation. Nothing here has been printed, load tested, or flown.

## Exceptions
**No room for a through spar.** Something else may occupy the space, such as a duct. Document how the bending load crosses the fuselage instead.

## How to check
1. View the center section from the front.
2. Follow the main spar from the left side of the fuselage to the right.
3. **Pass:** the spar is one piece across the full fuselage width, or the design documents the alternative load path.

## Open questions
- How large a printed center block would need to be to match a continuous spar has not been calculated or tested.

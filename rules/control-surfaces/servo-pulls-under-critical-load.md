---
id: RULE-CTRL-004
title: Place the servo so the critical load pulls the pushrod
type: rule
summary: When one direction of control matters most, place the servo so moving the surface that way pulls on the pushrod.
tags: [servo, pushrod, tension, canard, control-surface]
status: flight-tested
applies_when: Surfaces driven by a single pushrod where one direction of travel is clearly more critical
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's twin-pusher canard design", "calculated: buckling load of an example pushrod, inputs shown under Why"]
related: [RULE-CTRL-001, RULE-CTRL-002, RULE-CTRL-003]                # IDs only
updated: 2026-12-27
evidence: ["Established practice: used on RC aircraft for decades, per the PADRL maintainer"]
strength: should
---
## Rule
Decide which direction of control is most critical for the aircraft. Place the servo and horn so that moving the surface in that direction pulls the pushrod instead of pushing it.

![Side view of a servo that pulls and a servo that pushes](servo-pulls-under-critical-load-side-view.png)

*Illustration only. It shows relative position. Shapes and sizes are not design recommendations, and the bow is exaggerated.*

## Why
A pushrod is stronger in pull than in push. A thin rod that is pushed can bow sideways and buckle. A rod that is pulled cannot.

Example, the force that would buckle a straight steel wire 1.5 mm in diameter and 108.6 mm long between its holes, free to pivot at both ends:

- Buckling load = π² × E × I ÷ length²
- E = 200,000 N/mm² (assumed for steel), and I = π × diameter⁴ ÷ 64 = 0.249 mm⁴
- Result: about 42 N. Halving the length would raise it four times.

This wire is the size used on the maintainer's twin-pusher canard. Its critical direction is canard trailing edge down, because that lifts the nose and keeps the aircraft up. The servo sits ahead of the canard with the horn underneath, so that movement pulls the pushrod. The design has not been printed, load tested, or flown.

## Exceptions
**No critical direction.** If both directions matter equally, the rule does not decide the servo position. Size the pushrod for its push load instead.

**Pull-pull linkages.** These use two cables that only ever pull.

## How to check
1. Name the critical direction of the control surface in the design notes.
2. Move the surface in that direction and follow the force along the pushrod.
3. **Pass:** the servo pulls the horn toward itself. Otherwise, the design gives the reason and shows that the pushrod can take the push load.

## Open questions
- The steel stiffness in the example is an assumed textbook value and needs a reference.
- What is the critical direction for conventional elevators, ailerons, and flaps? Only the canard case has been confirmed.

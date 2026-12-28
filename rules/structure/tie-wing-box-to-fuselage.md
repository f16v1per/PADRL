---
id: RULE-SPAR-002
title: Tie the wing box into the fuselage structure
type: rule
summary: Connect the wing attachment box directly to the fuselage's main internal members, not only to its skin.
tags: [wing-box, longeron, keel, load-path, fuselage]
status: reviewed
applies_when: Printed fuselages with a thin skin and separate internal members such as longerons, keels, or frames
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's twin-pusher canard design"]
related: [INTF-WING-001, INTF-WING-002, RULE-FUS-001, RULE-GEAR-003, RULE-PRN-004, RULE-SPAR-001, RULE-WING-001]
updated: 2026-12-27
strength: should
---
## Rule
Connect the wing attachment box directly to the main internal members of the fuselage, such as longerons, keels, or frames. Do not rely on the skin alone to carry the wing loads.

![Front view of a wing box held only by the skin and one joined to the longerons](tie-wing-box-to-fuselage-front-view.png)

*Illustration only. The sketch shows relative position, and its shapes and sizes are not design recommendations.*

## Why
A direct connection spreads the wing loads through the internal structure. A printed skin is often a single, delicate layer. If the wing box is held only by the skin, the loads can rip it out through that layer.

The maintainer asked for this on two separate aircraft:

| Example | How the wing box is tied in |
|---|---|
| Twin-pusher canard | A printed frame across the fuselage holds the spar and has a foot on each side, glued to a 6 mm carbon tube that runs along the fuselage |
| 80 mm EDF jet | The wing sockets are printed as part of the internal frame, joined by webs, decks, and a floor to the two keels |

These are examples, not recommended layouts. Nothing here has been printed, load tested, or flown.

## Exceptions
**Load-bearing skin.** If the skin is designed and checked to carry the wing loads, a separate connection may not be needed. Document the check.

## How to check
1. Find the wing box, or the sockets that hold the wing.
2. Trace the connection from it to the main internal members without passing through the skin.
3. **Pass:** there is a direct connection on both sides of the fuselage, or the design documents which exception applies.

## Open questions
- On the 80 mm EDF jet, a rough software estimate for the frame passed in flight but failed for a hard landing on one wheel. How much connection a landing load needs is not settled.

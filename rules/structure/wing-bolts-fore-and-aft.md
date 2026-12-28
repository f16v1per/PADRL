---
id: RULE-WING-001
title: Spread wing bolts fore and aft
type: rule
summary: Hold each removable wing with one bolt near the front spar and one near the rear, not side by side.
tags: [wing, bolt, removable-wing, wing-root]
status: reviewed
applies_when: Removable wing panels held on by two or more bolts per side
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design"]
related: [INTF-WING-001, RULE-HDW-001, RULE-PRN-002, RULE-SPAR-002]
updated: 2026-12-27
strength: should
---
## Rule
When two bolts hold a wing panel, place one near the front spar and one near the rear spar. Do not place them next to each other.

![Top view of a wing root with bolts side by side and with bolts spread fore and aft](wing-bolts-fore-and-aft-top-view.png)

*Illustration only. The sketch shows relative position, and its shapes and sizes are not design recommendations.*

## Why
Spreading the bolts apart does three things:

- **Shares the load.** The tension or compression at the wing root is spread over a wider area.
- **Stops rotation.** Two bolts far apart resist the wing twisting about its spar better than two close together.
- **Adds redundancy.** If one bolt fails or loosens, the other still holds the wing.

Example: on the maintainer's 80 mm EDF jet, the two bolts on each wing are 137.5 mm apart along the chord, one ahead of the wing tube and one behind it. That wing has no rear spar at the root, so the rear bolt goes into the internal frame. The spacing is an example, not a recommendation. Nothing here has been printed, load tested, or flown.

## Exceptions
**Another feature stops the twist.** If separate pins or keys hold the wing's angle and the bolt only keeps the wing from sliding off, one bolt may be enough. State what each part does.

## How to check
1. View the wing root from above.
2. Find the bolts that hold one wing panel, and the front and rear spars or the structure in their place.
3. **Pass:** one bolt is near the front spar and one is near the rear, or the design documents which exception applies.

## Open questions
- `TBD`: a minimum spacing, for example as a share of the root chord.

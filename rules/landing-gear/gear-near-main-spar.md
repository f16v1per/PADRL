---
id: RULE-GEAR-003
title: Mount the main gear close to the main spar
type: rule
summary: Place wing-mounted main gear as close to the main spar as balance allows, and tie its mount directly to the spar with ribs.
tags: [landing-gear, retract, main-spar, rib, load-path, wing]
status: draft
applies_when: Main landing gear mounted in or under a wing that has a main spar
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design", "calculated: twist from a landing load, inputs shown under Why"]
related: [RULE-GEAR-001, RULE-GEAR-002]                # IDs only
updated: 2026-12-27
strength: should
---
## Rule
Place wing-mounted main gear as close to the main spar as the aircraft's balance allows. Connect the gear mount directly to the spar with ribs or webs, so that landing loads do not have to pass through the wing skin.

![Plan view of an inner wing with the gear mount tied to the main spar by ribs](gear-near-main-spar-plan-view.png)

*Illustration only. Drawn from the CAD model of one design, simplified. Shapes, sizes, and rib positions are not design recommendations.*

## Why
A landing pushes the wheel up. The farther the wheel is from the spar, the more that push twists the wing. A direct connection carries the load straight into the strongest part of the wing.

**How distance matters:** twist = load on one wheel × distance from the spar. For a 3 g landing of a 3.6 kg aircraft shared by two wheels, each wheel carries 3 × 3.6 × 9.81 ÷ 2 = 53 N.

| Wheel's distance aft of the spar | Twist on the wing |
|---|---|
| 58 mm (the example below) | 3.1 N·m |
| 116 mm (twice as far) | 6.1 N·m |

Example, from the inner wing of the maintainer's 80 mm EDF jet. These are values from one design, not recommendations:

| Feature | Value |
|---|---|
| Main spar | 12 mm carbon tube |
| Center of the gear plate | About 46 mm aft of the spar's center |
| Front edge of the mount | About 3 mm behind the spar tube |
| Wheel load point, gear down | About 58 mm aft of the spar's center |
| Mount | 3.8 mm thick plate, printed as part of the wing's internal frame |
| Ribs between the spar and the rear web | 4 main ribs across the mount, 2.4 mm to 4.1 mm thick |
| Walls beside the retract | 2.2 mm thick, from the mount to the top skin |

The wing prints standing on end, so the ribs lie along the print layers. Landing loads run along the layers instead of pulling them apart.

This design has not been printed, load tested, or flown. A software estimate puts this wing frame above its target strength in the landing above. A separate estimate for the fuselage's wing box **fails** a landing on one wheel, so check the whole path from the wheel to the fuselage, not only the mount.

## Exceptions
**Balance.** On a tricycle gear, the main wheels must sit far enough behind the balance point that the aircraft does not tip onto its tail. If that moves the gear away from the spar, strengthen the connection between them.

**Fuselage-mounted gear.** This rule covers wing-mounted gear. Gear on the fuselage needs its own direct path into the main structure.

**A second spar.** Gear between two spars can be tied to both.

## How to check
1. View the wing from above, with the skin hidden.
2. Measure the distance from the main spar to the gear mount and to the wheel.
3. Follow the structure from each mounting screw to the spar.
4. **Pass:** ribs or webs connect the mount directly to the spar without relying on the skin, and the gear is as close to the spar as balance allows, or the design documents which exception applies.

## Open questions
- `TBD`: a recommended largest distance between the gear and the spar, for example as a share of the chord.
- What landing load should the mount be designed for? The example uses 3 g, which has not been confirmed.
- Should the mount or the gear break first in a hard landing?

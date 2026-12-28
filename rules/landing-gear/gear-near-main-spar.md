---
id: RULE-GEAR-003
title: Mount the main gear close to the main spar
type: rule
summary: Place wing-mounted main gear as close to the main spar as balance allows, and tie its mount directly to the spar with ribs.
tags: [landing-gear, retract, main-spar, rib, load-path, center-of-gravity, rotation]
status: reviewed
applies_when: Main landing gear mounted in or under a wing that has a main spar
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design", "calculated: tail force and wing twist, inputs shown under Why"]
related: [RULE-GEAR-001, RULE-GEAR-002, RULE-SPAR-001, RULE-SPAR-002]                # IDs only
updated: 2026-12-27
strength: should
---
## Rule
Place wing-mounted main gear as close to the main spar as the aircraft's balance allows. On tricycle gear, this is usually just behind the spar and just behind the center of gravity (CG). Connect the gear mount directly to the spar with ribs or webs.

![Plan view of an inner wing with the gear mount tied to the main spar by ribs](gear-near-main-spar-plan-view.png)

*Illustration only. Drawn from the CAD model of one design, simplified. Shapes, sizes, and rib positions are not design recommendations.*

## Why
**Takeoff rotation.** To take off, the tail pushes down and the aircraft pivots around its main wheels until the nose rises. Wheels close behind the CG make this easy. The farther back they are, the harder the tail must push. If they are too far back, the aircraft needs a very high speed to rotate, or cannot rotate at all.

The CG is usually near the main spar, so tricycle main gear usually sits just behind the spar.

**Hard landings.** A hard landing pushes the gear box up into the wing. If only the skin or a light mount holds it, the gear box can punch through the top skin. Ribs tied to the spar carry that load instead.

**Short, simple load path.** Send high loads through the strongest parts, by the shortest and least complex path. For wheel loads, that means from the gear box to the ribs and straight into the spar.

**How distance matters:**
- Tail force needed to lift the nose = weight × distance from the CG to the wheels ÷ distance from the wheels to the tail. This leaves out thrust and wing lift. Doubling the distance to the CG doubles the tail force. Tail force grows with the square of speed, so that takes about 1.4 times the speed.
- Twist on the wing = load on one wheel × distance from the spar. For a 3 g landing of a 3.6 kg aircraft shared by two wheels, each wheel carries 3 × 3.6 × 9.81 ÷ 2 = 53 N.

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
| Planned CG | About 20 mm aft of the spar's center |
| Wheel load point behind the planned CG | About 38 mm |
| Mount | 3.8 mm thick plate, printed as part of the wing's internal frame |
| Ribs between the spar and the rear web | 4 main ribs across the mount, 2.4 mm to 4.1 mm thick |
| Walls beside the retract | 2.2 mm thick, from the mount to the top skin |

The wing prints standing on end, so the ribs lie along the print layers. Landing loads run along the layers instead of pulling them apart.

This design has not been printed, load tested, or flown. A software estimate puts this wing frame above its target strength in the landing above. A separate estimate for the fuselage's wing box **fails** a landing on one wheel, so check the whole path from the wheel to the fuselage, not only the mount.

## Exceptions
**Not too close to the CG.** On tricycle gear, the wheels must stay far enough behind the CG that the aircraft does not tip onto its tail. If that moves the gear away from the spar, strengthen the connection between them.

**Tailwheel aircraft.** Their main wheels go ahead of the CG, so the takeoff reason does not apply. The direct connection to the spar still does.

**Fuselage-mounted gear.** This rule covers wing-mounted gear. Gear on the fuselage needs its own direct path into the main structure.

**A second spar.** Gear between two spars can be tied to both.

## How to check
1. View the wing from above, with the skin hidden.
2. Measure the distance from the main spar to the gear mount and to the wheel, and from the CG to the wheel with the gear down.
3. Follow the structure from each mounting screw to the spar.
4. **Pass:** ribs or webs connect the mount directly to the spar without relying on the skin, and the gear is as close to the spar as balance allows, and tricycle main wheels are behind the CG but close to it, or the design documents which exception applies.

## Open questions
- `TBD`: a recommended range for the distance between the CG and the main wheels.
- `TBD`: a recommended largest distance between the gear and the spar, for example as a share of the chord.
- What landing load should the mount be designed for? The example uses 3 g, which has not been confirmed.
- Should the mount or the gear break first in a hard landing?

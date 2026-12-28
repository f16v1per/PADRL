---
id: RULE-PROP-002
title: Mount the ESC near the motor when its phase wires are short
type: rule
summary: Put the speed controller next to the motor when the motor and ESC have short phase wires and the battery wires are long.
tags: [esc, 4-in-1-esc, motor, wiring, phase-wires, cooling, pod]
status: reviewed
applies_when: Electric aircraft whose motor and ESC phase wires are short and whose battery wires are long
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's twin-pusher canard design", "experience: PADRL maintainer, for using a 4-in-1 ESC in the fuselage of a four-motor aircraft", "measured: Claude (AI model), 2026-12-28, from the CAD model of the maintainer's 1.6 m B-17 design"]
related: [RULE-AVI-003, RULE-GEAR-002, RULE-PROP-003]                # IDs only
updated: 2026-12-28
strength: should
---
## Rule
When the three phase wires are short and the battery wires are long, mount the ESC close enough to the motor for the phase wires to reach without being extended. Run the longer battery wires through the airframe instead.

If the ESC is enclosed, cool it as described in [RULE-PROP-003](cooling-air-exit.md).

![Top view of an ESC beside its motor, with short phase wires and long battery wires](esc-near-motor-short-phase-wires-top-view.png)

*Illustration only. Shapes, spacing, and wire routes are not design recommendations.*

## Why
The position follows the wires on the hardware. With short phase wires and long battery wires, an ESC beside the motor needs no phase wire extensions.

Example, from a twin-pusher canard: each ESC sits in the motor pod, with its center about 105 mm ahead of the motor's mounting face. A flush inlet in the pod door feeds cooling air, which leaves through slots in the pod. This design has not been printed, load tested, or flown.

**Trade-off:** moving an ESC moves its weight. In this design, moving both ESCs aft to the motors made the aircraft tail heavy, and it needed a heavier battery or added nose weight to balance.

## Exceptions
**Long phase wires.** If the phase wires already reach another location, the ESC can go wherever balance, cooling, or access is best.

**Balance.** If the aircraft cannot be balanced with the ESC near the motor, the designer may mount it elsewhere.

**One ESC that drives several motors.** A 4-in-1 ESC, as used on quadcopters, cannot be close to every motor on a wing. Put it in the fuselage where balance, cooling, and access are best, and run long phase wires to the motors. The battery wires can then be short.

- Cool the board as described in [RULE-PROP-003](cooling-air-exit.md). It handles the current of every motor in one place.
- Keep the phase wires away from carbon spars, as described in [RULE-AVI-003](../avionics/wall-off-motor-wires-from-carbon.md).
- If the wings come off, give each motor its own three-pole plug at the wing root, and mark the plugs so two motors cannot be swapped.
- Remember that one failed board can stop every motor.

![Top view of a 4-in-1 ESC in the fuselage, with long phase wires to four wing motors](esc-near-motor-short-phase-wires-4-in-1-top-view.png)

*Illustration only. Shapes, spacing, and wire routes are not design recommendations.*

Example, from the maintainer's 1.6 m four-motor B-17 design: the board sits on the back of the battery tray. Its phase wires run about 0.44 m to each inner motor and 0.58 m to each outer motor, measured along the center of the route in CAD. This design has not been printed, load tested, or flown.

## How to check
1. Measure the free length of the phase wires on the motor and ESC you will use.
2. Compare it with the routed distance between them in the design.
3. **Pass:** the phase wires reach without extensions, and the balance was checked with the ESC in its final position. Otherwise, the design documents which exception applies.

## Open questions
- How long can the battery wires be before the ESC needs extra protection? Adding a low-ESR capacitor at the ESC is a common suggestion, but no source has been recorded here.
- How far can phase wires be extended before the motor or ESC runs poorly? No limit has been recorded.

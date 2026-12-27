---
id: RULE-PROP-002
title: Mount the ESC near the motor when its phase wires are short
type: rule
summary: Put the speed controller next to the motor when the motor and ESC have short phase wires and the battery wires are long.
tags: [esc, motor, wiring, phase-wires, cooling, pod]
status: draft
applies_when: Electric aircraft whose motor and ESC phase wires are short and whose battery wires are long
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's twin-pusher canard design"]
related: [RULE-GEAR-002]                # IDs only
updated: 2026-12-27
strength: should
---
## Rule
When the three phase wires are short and the battery wires are long, mount the ESC close enough to the motor for the phase wires to reach without being extended. Run the longer battery wires through the airframe instead.

Give an enclosed ESC its own cooling air inlet and outlet.

![Top view of an ESC beside its motor, with short phase wires and long battery wires](esc-near-motor-short-phase-wires-top-view.png)

*Illustration only. Shapes, spacing, and wire routes are not design recommendations.*

## Why
The position follows the wires on the hardware. With short phase wires and long battery wires, an ESC beside the motor needs no phase wire extensions.

Example, from a twin-pusher canard: each ESC sits in the motor pod, with its center about 105 mm ahead of the motor's mounting face. A flush inlet in the pod door feeds cooling air, which leaves through slots in the pod. This design has not been printed, load tested, or flown.

**Trade-off:** moving an ESC moves its weight. In this design, moving both ESCs aft to the motors made the aircraft tail heavy, and it needed a heavier battery or added nose weight to balance.

## Exceptions
**Long phase wires.** If the phase wires already reach another location, the ESC can go wherever balance, cooling, or access is best.

**Balance.** If the aircraft cannot be balanced with the ESC near the motor, the designer may mount it elsewhere.

## How to check
1. Measure the free length of the phase wires on the motor and ESC you will use.
2. Compare it with the routed distance between them in the design.
3. **Pass:** the phase wires reach without extensions, the ESC has a cooling inlet and outlet, and the balance was checked with the ESC in its final position. Otherwise, the design documents which exception applies.

## Open questions
- How long can the battery wires be before the ESC needs extra protection? Adding a low-ESR capacitor at the ESC is a common suggestion, but no source has been recorded here.
- How large should the cooling inlet and outlet be? The airflow in the example has not been tested or simulated.

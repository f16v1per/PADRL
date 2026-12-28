---
id: RULE-PROP-003
title: Give cooling air an exit larger than its inlet
type: rule
summary: Cool the ESC with its own air inlet, and give that air an exit larger than the inlet so pressure cannot build up inside the aircraft.
tags: [esc, cooling, naca-duct, inlet, exit, pressure, hatch]
status: flight-tested
applies_when: Aircraft that take in outside air to cool an ESC or other equipment inside a closed bay
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's twin-pusher canard design", "calculated: inlet and exit areas, and force on a hatch, inputs shown under Why"]
related: [RULE-PROP-002]                # IDs only
updated: 2026-12-27
evidence: ["Physics: air that cannot leave builds up pressure and stops flowing"]
strength: must
---
## Rule
Give the ESC a supply of cooling air, and give that air a way out. Make the smallest part of the exit path larger in area than the smallest part of the inlet path.

Place the inlet and the exit so that the air has to pass over the ESC to get from one to the other.

![Side sections of an ESC bay with a large exit and with no exit](cooling-air-exit-side-section.png)

*Illustration only. Shapes, sizes, and duct angles are not design recommendations.*

## Why
**Cooling.** An ESC in a closed bay heats up. Air only flows over it if the air can also leave.

**Pressure.** Air that enters and cannot escape builds up pressure inside the aircraft. In the maintainer's experience, an exit that is too small or missing can blow off access panels in flight, or burst the skin along the seams of the fuselage.

Both of the maintainer's designs use a flush NACA-style inlet and a larger exit:

| | 80 mm EDF jet | Twin-pusher canard, each motor pod |
|---|---|---|
| Inlet, smallest area | 46 × 7.4 mm = 340 mm² | 20 × 7 mm = 140 mm² |
| Exit, smallest area | About 625 mm², one flush opening behind the ESC | About 300 mm², three slots on each side |
| Exit compared with inlet | About 1.8 times | About 2.1 times |

The canard's motor cowl has more vents, which are not counted here. These ratios come from two designs. They are examples, not tested targets.

**How much force pressure can make:** at most, trapped air reaches about the full pressure of the oncoming air, ½ × air density × speed². With an air density of 1.225 kg/m³ and the jet's 47.5 × 86.5 mm ESC hatch:

| Airspeed | Pressure | Force on the hatch |
|---|---|---|
| 20 m/s | 245 Pa | 1 N |
| 40 m/s | 980 Pa | 4 N |
| 60 m/s | 2,205 Pa | 9 N |

Doubling the speed makes the force four times larger. The same pressure acts on every panel and seam it can reach, so a larger panel sees more force. A flush inlet would normally give less than this.

Neither design has been printed, load tested, or flown.

## Exceptions
None confirmed.

## How to check
1. Find every opening that lets outside air into the aircraft.
2. For each one, follow the air to where it leaves.
3. Measure the smallest area along the inlet path and along the exit path, including any openings in bulkheads. Subtract anything that blocks the path, such as wires.
4. **Pass:** the air has an exit, the exit path is larger than the inlet path, and the air passes over the ESC on the way.

## Open questions
- `TBD`: how much larger the exit should be. The two examples use about 1.8 and 2.1 times.
- `TBD`: how large the inlet must be for a given ESC and current. The airflow has not been simulated or tested in either design.
- The inlet shapes are NACA-style, but have not been compared with a published NACA duct profile.
- Where should the exit be? A low-pressure area of the skin would help draw the air out, but no location has been tested.

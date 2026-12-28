---
id: RULE-AVI-001
title: Provide access to the flight controller
type: rule
summary: Design a way to install, reach, and remove the flight controller without taking the airframe apart.
tags: [flight-controller, autopilot, hatch, tray, access]
status: draft
applies_when: Aircraft that carry a flight controller
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's twin-pusher canard design"]
related: [COMP-AVI-001, COMP-BAT-001, INTF-FUS-001, RULE-AVI-002]                # IDs only
updated: 2026-12-28
strength: should
---
## Rule
Provide an opening that lets the flight controller be installed, reached, and removed without cutting or separating glued parts. Use a hatch above it, a removable tray, or both.

![Side views of a flight controller under its own hatch and on a removable tray](access-to-flight-controller-side-view.png)

*Illustration only. Shapes, sizes, and positions are not design recommendations.*

## Why
The maintainer wants to be able to install the flight controller and get to it later. Two of the maintainer's designs do this in different ways, both for a Cube Orange:

| Aircraft | Method | Details |
|---|---|---|
| 80 mm EDF jet | Its own hatch, smaller than the battery hatch | 63.5 × 53.5 mm panel held by four M2.5 screws |
| Twin-pusher canard | Removable tray, reached through the battery hatch | 71 × 112 mm tray. The back edge slips under two hooks, and two M3 screws hold the front |

The dimensions are choices made for those designs, not recommendations. Neither design has been printed, load tested, or flown.

In the jet, the flight controller's carrier board is about 94 mm long, which is longer than the hatch opening. It has to be tipped in at an angle, so a dry fit is worth doing before the hatch is final.

## Exceptions
None confirmed.

## How to check
1. Start with the design fully assembled, including glued joints.
2. List the steps to remove the flight controller, unplug it, and put it back.
3. Check that the unit, with its carrier board and connectors, passes through the opening at some angle.
4. **Pass:** every step uses only removable parts, and the unit fits through the opening.

## Open questions
- Does the opening also need to allow access to the USB port, memory card, or status lights while the unit is installed?
- Which carrier board will be used? A smaller one could use a smaller opening.

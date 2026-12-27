---
id: RULE-GEAR-001
title: Point the main wheels straight ahead
type: rule
summary: Mount the main landing gear so that both wheels roll straight ahead with the gear down.
tags: [landing-gear, main-wheels, toe, alignment]
status: draft
applies_when: Aircraft with fixed or retractable main wheels
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design"]
related: []                # IDs only
updated: 2026-12-27
strength: should
---
## Rule
With the gear down, point both main wheels straight ahead, parallel to the aircraft's centerline. Avoid toe-out, where the fronts of the wheels point away from each other.

![Top views of main wheels pointing straight ahead and toeing out](main-wheels-straight-ahead-top-view.png)

*Illustration only. The toe-out angle is exaggerated, and the wheel sizes and spacing are not design recommendations.*

## Why
The maintainer asked for toe-out to be removed from a design, but did not record a reason. A likely one is listed under Open questions.

Example, from an 80 mm EDF jet with retractable gear: the main wheels had 3.5° of toe-out. The fix was to turn the retract mounts so that their pivot axis runs exactly spanwise. The mounts also had to move about 5 mm forward to make room. This design has not been printed, load tested, or flown.

## Exceptions
None confirmed.

## How to check
1. Extend the gear and view the aircraft from directly above.
2. Draw a line along the rolling direction of each main wheel.
3. **Pass:** both lines are parallel to the aircraft's centerline.

## Open questions
- Is slight toe-in acceptable, or even preferred? The maintainer's request could be read either as "straight ahead" or as "slightly toe-in". This entry assumes straight ahead.
- Why avoid toe-out? One likely reason is that toed-out wheels scrub and make the aircraft wander on the ground. This has not been sourced or tested.
- Should the check be made with the gear loaded? Legs that flex could change the angle.

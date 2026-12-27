---
id: RULE-AVI-002
title: Provide a blank for optional equipment
type: rule
summary: Give every opening for optional equipment a flush blank, so the aircraft can fly without the equipment.
tags: [gps, pocket, plug, blank, modular, optional-equipment]
status: draft
applies_when: Aircraft with a pocket or opening in the outer skin for equipment that is not always fitted
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's twin-pusher canard design"]
related: [COMP-AVI-001, RULE-AVI-001, RULE-SRV-001]                # IDs only
updated: 2026-12-27
strength: should
---
## Rule
When a pocket or opening in the skin is for equipment that may be left out, also design a blank that fits the same opening and is flush with the skin.

Hold the equipment and the blank in the same opening, so that swapping them needs no change to the airframe.

![Section views of one skin pocket holding a GPS unit and then a flush blank](blank-for-optional-equipment-section.png)

*Illustration only. Shapes, sizes, and pocket depth are not design recommendations.*

## Why
The aircraft can be flown without the equipment and without an open hole in the skin.

Two of the maintainer's designs have a recessed pocket for a 68 mm Here 3 GPS and a matching blank:

| Aircraft | How the blank is held |
|---|---|
| 80 mm EDF jet | Two M3 screws into the pocket floor |
| Twin-pusher canard | Thin double-sided tape |

Both designs also have a nose cap that comes in two versions, one that holds a pitot tube and one that is plain.

The way each blank is held is a choice made for that design, not a recommendation. Neither design has been printed, load tested, or flown.

## Exceptions
None confirmed.

## How to check
1. List every opening in the skin that is for optional equipment.
2. Check that each one has a matching blank.
3. View the blank in place, in section.
4. **Pass:** the blank fits the same opening with no change to the airframe, follows the outer skin, and is held in place.

## Open questions
- Should the equipment also be flush? On the jet's curved top, the GPS sits slightly above the skin at its sides.
- Is tape enough to hold a blank in flight? It has not been tested.
- The weight difference between the equipment and its blank changes the balance. When does that need a new balance check?

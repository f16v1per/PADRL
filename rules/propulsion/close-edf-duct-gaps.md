---
id: RULE-PROP-001
title: Close the gaps between the duct and the fan
type: rule
summary: Make the intake duct, fan, and exhaust duct one continuous air passage with no open gaps.
tags: [edf, duct, fan, intake, exhaust]
status: reviewed
applies_when: Aircraft with an electric ducted fan inside the fuselage
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design"]
related: [CONC-PROP-001, RULE-PROP-004, RULE-PROP-005]                # IDs only
updated: 2026-12-27
strength: should
---
## Rule
Run the intake duct up to the front of the fan, and start the exhaust duct at the back of the fan. Leave no open gap at either joint, all the way around.

If the fan has to be removable, split the duct so that part of it comes out with the fan. Do not leave a gap for access.

![Side views of a fan with open duct gaps and with closed duct joints](close-edf-duct-gaps-side-view.png)

*Illustration only. Shapes, proportions, and gap sizes are not design recommendations.*

## Why
The maintainer's reason is appearance: a continuous duct looks better than one with visible gaps. There may also be an airflow benefit, but it is not confirmed. See Open questions.

Example, from an 80 mm EDF jet: cutting the fan hatch had also removed the lower half of the duct, which left gaps of about 9 mm ahead of the fan and 8 mm behind it. The fix was to make the lower half of the duct end and the front of the exhaust pipe part of the fan strap. The fan still drops out through the belly hatch, and the duct is complete when the strap is fitted. This design has not been printed, load tested, or flown.

## Exceptions
None confirmed.

## How to check
1. Cut a side view through the center of the fan.
2. Follow the duct wall from the intake to the nozzle, along the top and along the bottom.
3. Repeat with the design assembled for flight, with every hatch and strap in place.
4. **Pass:** the wall is continuous apart from closed joints, and no opening leads into the fuselage.

## Open questions
- Does a gap also affect performance? The maintainer suspects that a pressure difference matters here. For example, the fan might draw air from inside the fuselage and lose thrust. This has not been measured or sourced.
- How should the joint be sealed so that the fan can still be removed? The example design uses tape, which has not been tested.

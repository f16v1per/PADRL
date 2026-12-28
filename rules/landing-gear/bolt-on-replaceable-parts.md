---
id: RULE-GEAR-002
title: Make parts that may be damaged or redesigned bolt on
type: rule
summary: Attach landing gear and similar parts with screws and a shared pattern so they can be replaced without rebuilding the airframe.
tags: [landing-gear, skid, bolt-on, replaceable, repair, modular]
status: draft
applies_when: Landing gear, skids, pylons, and other parts likely to be damaged or redesigned
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's twin-pusher canard design"]
related: [COMP-BAT-001, INTF-WING-001, INTF-WING-002, RULE-GEAR-003, RULE-HDW-001, RULE-PROP-002, RULE-SRV-001]                # IDs only
updated: 2026-12-28
strength: should
---
## Rule
Attach parts that are likely to be damaged or redesigned with screws, not glue, and do not print them as part of the airframe.

Where several versions of a part may be used, give them all the same attachment pattern, so that any version fits without changing the airframe.

![Side view of a wheel leg and a landing skid that fit the same slot and three-screw pattern](bolt-on-replaceable-parts-side-view.png)

*Illustration only. Shapes, sizes, and screw spacing are not design recommendations.*

## Why
Damaged parts can be replaced, and new designs can be tried, without rebuilding the airframe.

Example, from a twin-pusher canard: the landing skid and the wheel leg have the same 10 mm thick tongue. It fits a slot under the wing and is held by three M4 screws, 40 mm apart, with lock nuts. Changing from skids to wheels needs no change to the wing. This design has not been printed, load tested, or flown.

The screw size, count, and spacing are choices made for this design, not recommendations.

## Exceptions
None confirmed.

## How to check
1. List the parts most likely to be damaged or redesigned.
2. Check how each one is attached.
3. **Pass:** each part comes off by removing screws, without cutting or breaking glue, and every version of the part uses the same attachment pattern.

## Open questions
- Which should fail first in a hard landing, the bolt-on part or the airframe? A replaceable part helps most if it breaks before its mount does.
- How strong is the example joint? Its strength has only been estimated in software, and the estimate for the wing rib is out of date.

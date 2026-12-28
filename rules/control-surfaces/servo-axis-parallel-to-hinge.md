---
id: RULE-CTRL-002
title: Set the servo shaft parallel to the hinge axis
type: rule
summary: Turn the servo so its output shaft is parallel to the hinge axis and its arm swings in the same plane as the control horn.
tags: [servo, pushrod, hinge, linkage, control-surface]
status: flight-tested
applies_when: Control surfaces driven by a servo arm, pushrod, and horn, including swept hinge lines
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design", "calculated: sideways arm movement, inputs shown under Why"]
related: [COMP-SRV-001, RULE-CTRL-001, RULE-CTRL-003, RULE-CTRL-004, RULE-CTRL-007, RULE-CTRL-008, RULE-SRV-001]                # IDs only
updated: 2026-12-28
evidence: ["Geometry: the arm and horn must swing in the same plane", "Established practice: used on RC aircraft for decades, per the PADRL maintainer"]
strength: should
---
## Rule
Set the servo's output shaft parallel to the hinge axis. Place the servo arm hole and the control horn hole in one plane, perpendicular to the hinge axis.

![Top view of a parallel and an angled servo](servo-axis-parallel-to-hinge-top-view.png)

*Illustration only. It shows relative position. The wing, servo, and pushrod shapes and sizes are not design recommendations.*

## Why
A servo set at an angle to the hinge forces the linkage to bend. The arm and the horn swing in different planes, so the pushrod ends have to move sideways as well as fore and aft.

Example, for a 16 mm arm that swings 20° each way from center:

| Shaft angle to the hinge axis | Sideways movement of the arm hole, each way |
|---|---|
| 0° | 0 mm |
| 24° | 2.2 mm |

Sideways movement = arm length × sin(arm swing) × sin(shaft angle).

On swept surfaces, line the servo up with the hinge axis, not with the direction of flight. The maintainer's 80 mm EDF jet does this for its flap, aileron, and tail servos, which sit parallel to swept hinge lines. That design has not been printed, load tested, or flown.

## Exceptions
**Angled linkages.** If the linkage cannot be square to the hinge, use ball links as described in RULE-CTRL-008.

## How to check
1. Look straight along the hinge axis.
2. **Pass:** the servo shaft points straight at you, and the pushrod lies flat in the view for the full travel. Otherwise, the design states why the servo is angled.

## Open questions
- Is a small angle acceptable with ball links at both ends? No limit has been set.

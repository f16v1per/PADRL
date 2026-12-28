---
id: RULE-CTRL-001
title: Align the control horn hole with the hinge axis
type: rule
summary: Place the pushrod hole directly above or below the hinge axis, perpendicular to the local chord line.
tags: [control-horn, pushrod, hinge, linkage, control-surface]
status: print-tested
applies_when: Hinged control surfaces driven by a horn and pushrod
sources: ["experience: PADRL maintainer", "calculated: horn geometry, inputs shown under Why and Exceptions"]
related: [RULE-CTRL-002, RULE-CTRL-004, RULE-CTRL-005, RULE-CTRL-006, RULE-CTRL-008]                # IDs only
updated: 2026-12-27
evidence: ["Established practice: used on RC aircraft for decades, per the PADRL maintainer"]
strength: should
---
## Rule
With the control surface at neutral, place the center of the horn's pushrod hole directly above or below the hinge axis, measured perpendicular to the local chord line at the horn.

Do not measure perpendicular to the skin. The terms are defined in [`conventions/`](../../conventions/README.md).

![Side view of the correct and incorrect hole positions](control-horn-hole-position-side-view.png)

*The sketch shows relative position only. The wing, skin, and control horn shapes are not design recommendations.*

## Why
When the hole is in line with the hinge axis, equal pushrod movement in each direction gives equal deflection up and down. A hole ahead of or behind the hinge axis makes the two unequal.

The skin slopes toward the trailing edge. A horn set perpendicular to the skin tilts, which moves the hole out of line with the hinge axis.

Example, for a horn on the upper surface, a hole 15 mm above the hinge axis, a long pushrod parallel to the chord line, and 5 mm of pushrod travel each way:

| Hole position | Trailing edge down | Trailing edge up |
|---|---|---|
| In line with the hinge axis | 19.5° | 19.5° |
| 3 mm aft of the hinge axis | 20.2° | 18.8° |

These dimensions only illustrate the effect. They are not recommended sizes.

## Exceptions
**Intentional differential travel.** A designer may offset the hole from the hinge axis on purpose so the surface travels further one way than the other, such as ailerons that travel further up than down. Note that the offset is deliberate, and give the intended up and down travel.

**Angled pushrod.** If the pushrod is not parallel to the chord line, the hole may be moved so that the line from the hinge axis to the hole is at 90° to the pushrod at neutral. Equal travel depends on that 90° angle. When the pushrod is parallel to the chord line, this gives the same position as the rule.

![Three side views comparing pushrod angle, hole position, and travel](control-horn-hole-position-angled-pushrod.png)

*The sketch shows relative position only. Shapes and sizes are not design recommendations. Travel is calculated for a hole 15 mm from the hinge axis, a long pushrod at 0° or 20° to the chord line, and 5 mm of pushrod travel each way.*

## How to check
1. View the surface from the side, at neutral.
2. Draw a line through the hinge axis, perpendicular to the local chord line at the horn.
3. **Pass:** the design places the center of the pushrod hole on that line, or documents which exception applies.

## Open questions
None.

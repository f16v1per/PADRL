---
id: RULE-CTRL-005
title: Anchor the control horn through the surface
type: rule
summary: Attach a control horn through the full thickness of the control surface instead of to one skin.
tags: [control-horn, control-surface, backing-plate, attachment, linkage]
status: print-tested
applies_when: Printed control surfaces with a horn, especially those with foamed or thin skins
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design"]
related: [RULE-CTRL-001, RULE-CTRL-006, RULE-PRN-003, RULE-PRN-004]                # IDs only
updated: 2026-12-27
evidence: ["Established practice: used on RC aircraft for decades, per the PADRL maintainer"]
strength: should
---
## Rule
Attach the control horn through the full thickness of the control surface, so that both skins carry the load. Do not rely on a tab held by one skin or by the edge of the surface.

![Section view of a tab on one skin and a horn through the surface](anchor-horn-through-surface-section.png)

*Illustration only. It shows how the horn is held. Shapes, sizes, and the horn hole position are not design recommendations.*

## Why
All of the control force passes through the horn attachment. The maintainer judged a small tab on the surface to be a poor connection, without giving a more detailed reason.

The maintainer's 80 mm EDF jet shows one way to do it. These are example values, not recommendations:

| Feature | Example |
|---|---|
| Horn | Separate PETG-CF part, 2 mm thick, with a 5 mm wide key that goes through the surface |
| Foot | 12.5 mm wide and 1.8 mm thick, flush in one skin |
| Backing plate | 12.5 mm wide and 1.6 mm thick, flush in the other skin |
| Screws | Two M2 × 16 countersunk, clamping the plate to the foot |

The design has not been printed, load tested, or flown. Use it as an example of the attachment only. Its horn holes are aft of the hinge axis by mistake. They will be corrected to follow [RULE-CTRL-001](control-horn-hole-position.md).

## Exceptions
None confirmed.

## How to check
1. Cut a section through the control surface at the horn.
2. **Pass:** the horn, or a part clamped to it, bears on both skins. Otherwise, the design shows by calculation or test that its attachment carries the full servo force.

## Open questions
- What load should the attachment be designed for? Full servo stall force is a possible starting point, but it has not been confirmed.
- Is a horn printed as one piece with the surface acceptable if its base is wide enough? `TBD`

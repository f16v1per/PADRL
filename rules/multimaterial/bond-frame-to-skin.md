---
id: RULE-MM-002
title: Give the frame enough joining area with the skin
type: rule
summary: Where an internal frame supports a skin of another material, add ribs or wide feet so they join over enough area.
tags: [multimaterial, skin, frame, rib, bonding, interlock]
status: reviewed
applies_when: Multimaterial parts with an internal frame in one material and a skin in another
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design"]
related: [COMP-SPAR-001, RULE-MM-001]
updated: 2026-12-27
strength: should
---
## Rule
Where an internal frame supports a skin made of another material, give the two enough area to join. If the contact is only a narrow edge, add ribs, a wide foot, or a shape that locks them together.

![Section of a narrow rib edge touching the skin and of a rib with a T-shaped foot held in skin rails](bond-frame-to-skin-rib-section.png)

*Illustration only. The sketch shows relative position, and its shapes and sizes are not design recommendations.*

## Why
The maintainer judged that narrow channels in the frame did not give enough material to bond with the skin, and suggested adding ribs.

Example: the maintainer's 80 mm EDF jet has upright ribs 0.84 mm thick with a T-shaped foot 7.8 mm wide. Hooked rails on the inside of the skin wrap around the foot, so the joint holds by shape as well as by bonding. These sizes are an example, not a recommendation. Nothing here has been printed, load tested, or flown.

## Exceptions
**Materials that fuse well.** If a test print shows that the two materials bond strongly, a plain contact face may be enough. Record the test.

## How to check
1. View the joint between the frame and skin in cross-section.
2. Find how the frame meets the skin along each rib or channel.
3. **Pass:** the frame meets the skin through a foot, flange, or interlocking shape that is wider than the rib itself, or the design documents which exception applies.

## Open questions
- `TBD`: how much joining area is enough, for example as a share of the skin area.
- How well common material pairs bond has not been tested. It decides whether a shape that locks is needed or a wide foot is enough.

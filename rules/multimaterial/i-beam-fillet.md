---
id: RULE-MM-001
title: Fillet the internal corners of I-beams
type: rule
summary: Round the internal corners between an I-beam's web and flanges, with a radius of 10% to 35% of the smaller of its flange width and height.
tags: [i-beam, fillet, stress-concentration, spar, web, flange]
status: reviewed
applies_when: FDM printed I-beams that support a skin, with web-to-flange corners of 60° to 120°, in any filament
sources: ["experience: PADRL maintainer", "calculated: largest fillet that fits, inputs shown under Exceptions"]
related: [COMP-SPAR-001, RULE-MM-002, RULE-PRN-001]   # IDs only
updated: 2026-12-27
strength: should
---
## Rule
Fillet every internal corner where the web of an I-beam meets a flange. Use a radius of 10% to 35% of the flange width or the I-beam height, whichever is smaller.

The exact radius is not critical. The aim is to take the edge off the corner.

![Cross-sections of an I-beam with sharp corners and with filleted corners](i-beam-fillet-cross-section.png)

*Illustration only. The shapes, proportions, and fillet size are not design recommendations.*

## Why
The skin presses on the flanges, and the web supports them. Stress from that pressure concentrates where the flange meets the web. A sharp internal corner makes the concentration worse, and a fillet spreads it over a larger area.

The fillet is part of the I-beam, in the same material as the web and flanges. It does not add bonding area between the I-beam and the skin.

Radius range for some example sizes:

| Smaller of flange width and height | 10% | 35% |
|---|---|---|
| 5 mm | 0.5 mm | 1.75 mm |
| 10 mm | 1 mm | 3.5 mm |
| 20 mm | 2 mm | 7 mm |

## Exceptions
**Corners that are not 90°.** Most I-beam corners are 90°. The rule also covers corners within 30° of that, from 60° to 120°, such as flanges that follow a curved skin.

**Small beams.** The fillet has to fit. Its radius cannot be larger than either of these:

- half of (flange width − web thickness)
- half of (height − 2 × flange thickness)

For example, a beam 5 mm high and 5 mm wide, with 0.9 mm flanges and a 1.4 mm web, has limits of 1.8 mm and 1.6 mm. The largest radius that fits is 1.6 mm, so 35% (1.75 mm) is too large.

**Single-material beams.** The rule can also be used where the I-beam and skin are the same material.

## How to check
1. View the I-beam in cross-section, perpendicular to its length.
2. Measure the flange width and the height. Take the smaller one.
3. Measure the radius at each of the four web-to-flange corners.
4. **Pass:** all four corners have a radius of 10% to 35% of the smaller dimension, or the design documents which exception applies.

[COMP-SPAR-001](../../components/multimaterial-i-beam/multimaterial-i-beam.md) is an adjustable I-beam that follows this rule.

## Open questions
- The 10% to 35% range is from experience. It has not been load tested.
- The maintainer's first guideline was a radius of 1 mm to 2 mm. That whole range fits within 10% to 35% where the smaller dimension is about 5.7 mm to 10 mm. Above 20 mm, 10% is already more than 2 mm. Should 1 mm to 2 mm still be acceptable on larger beams?
- `TBD`: whether the rule should also cover other internal corners, such as where a web joins the skin directly.

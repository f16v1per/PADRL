---
id: RULE-PROP-004
title: Stiffen thin duct walls with stringers
type: rule
summary: Add stringers along the outside of a thin air duct, some tied to the fuselage skin, so suction does not deform the duct.
tags: [edf, duct, intake, stringer, stiffener, suction]
status: reviewed
applies_when: Printed intake and exhaust ducts with thin walls, especially ahead of an electric ducted fan
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design", "calculated: bending stiffness of the duct wall, inputs shown under Why"]
related: [RULE-PROP-001, RULE-PROP-005]                # IDs only
updated: 2026-12-27
strength: should
---
## Rule
Stiffen thin duct walls with stringers that run along the duct, on the outside. Where the duct passes close to the fuselage skin, extend some of the stringers to the skin so that it helps hold the duct in shape.

Keep the inside of the duct smooth. Do not put stringers in the airflow.

![Cross-sections of a fuselage and intake duct without and with stringers](duct-stringers-cross-section.png)

*Illustration only. Drawn from the CAD model of one design, without its internal frame. The bent duct is exaggerated and was not calculated. Shapes, sizes, and stringer count are not design recommendations.*

## Why
The fan lowers the pressure in the intake duct, which pulls its thin walls inward. If the duct changes shape, it can disturb the air going into the fan. Stringers stiffen the wall, and the ones that reach the skin also hold it from outside.

Example, from the intake section of the maintainer's 80 mm EDF jet. These are values from one design, not recommendations:

| Feature | Value |
|---|---|
| Duct wall | About 1.6 mm thick |
| Stringers | 10 around the duct, 0.9 mm thick |
| Free stringers | 5 along the bottom, about 7 mm tall |
| Stringers that reach the skin | 5 along the top and sides, for most of their length |
| Exhaust duct | Has its own set, 0.9 mm thick |
| Print orientation | Standing on the end of the section, so the stringers print as upright walls without supports |

**How much stiffer:** a 26.9 mm wide strip of the 1.6 mm wall, with and without one stringer 0.9 mm thick and 6.9 mm tall. This treats the wall as flat.

| | Bending stiffness along the duct (second moment of area) |
|---|---|
| Wall only | 9 mm⁴ |
| Wall with stringer | 132 mm⁴ |

That is about 14 times stiffer lengthwise, for about 14% more material in the wall. It does not make the wall 14 times stiffer around the duct. That direction depends more on the stringers that are tied to the skin.

This design has not been printed, load tested, or flown.

## Exceptions
**Thick or strongly curved ducts.** A duct that is stiff enough on its own may not need stringers. Document the check.

**No room for stringers.** Use a thicker wall, or rings around the duct, instead.

## How to check
1. Cut a cross-section through the duct, partway between its supported ends.
2. **Pass:** stringers are spread around the thin walls, none are inside the airflow, and at least some connect to the skin or frame where the duct passes close to it. Otherwise, the design documents which exception applies.
3. On the finished aircraft, tie it down, raise the power in steps, and watch the duct walls. Stop and stiffen the duct if the walls pull in or buzz.

## Open questions
- What suction should the duct be designed for? The example design's software check assumes 3 kPa with the aircraft standing still at full power. This has not been measured.
- `TBD`: recommended stringer spacing, height, and wall thickness.
- Do stringers that touch the outer skin leave visible lines on it?

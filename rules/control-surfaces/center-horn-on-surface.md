---
id: RULE-CTRL-006
title: Center the control horn along the surface
type: rule
summary: Place the control horn near the middle of a control surface's span, especially on highly loaded surfaces such as flaps, so the surface twists less.
tags: [control-horn, control-surface, flap, aileron, twist, stiffness]
status: print-tested
applies_when: Hinged control surfaces driven by one control horn, especially flaps and other highly loaded surfaces
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD models of the maintainer's 80 mm EDF jet and twin-pusher canard designs", "calculated: twist of a uniform surface under an even load, method shown under Why"]
related: [RULE-CTRL-001, RULE-CTRL-005, RULE-PRN-003]                # IDs only
updated: 2026-12-27
evidence: ["Established practice: used on RC aircraft for decades, per the PADRL maintainer"]
strength: should
---
## Rule
Place the control horn of a highly loaded surface, such as a flap, near the middle of its span instead of at one end. This is also good practice on other control surfaces, but it is less important when the surface is rigid enough not to twist.

![Three control surfaces colored by twist, with the horn at the end, at two-thirds of the span, and at the middle](center-horn-on-surface-twist.png)

*Illustration only. The twist is calculated for a simple, uniform surface, and the colors compare the three cases. The shapes are not design recommendations.*

## Why
Air pushes on the whole surface, but only the horn holds it in position. Every part of the surface must pass its load along to the horn as torque. The farther a part is from the horn, the more it twists away from the commanded angle.

With the horn at one end, the full load passes through one side of the attachment, and the far end twists the most. With the horn in the middle, the load arrives from both sides.

**How much position matters.** For a surface of even stiffness under an even load, the twist at an end grows with the square of its distance from the horn:

| Horn position | Longest distance to an end | Twist at that end | Largest torque in the surface |
|---|---|---|---|
| At one end | 100% of the span | 100% | 100% |
| Two-thirds along | 67% | 45% | 67% |
| Middle | 50% | 25% | 50% |

- `twist at the end = t × L² / (2 × G × J)`, where `t` is the torque per length, `L` is the distance from the horn to that end, and `G × J` is the surface's stiffness in twist.
- `t`, `G`, and `J` are the same in all three cases, so they cancel out of the comparison.
- Real surfaces taper, and the hinges add friction, so use this as a comparison and not as a prediction.

Examples, from the maintainer's 80 mm EDF jet and twin-pusher canard. These are values from two designs, not recommendations:

| Surface | Horn position along the hinge |
|---|---|
| Jet flap | 207 mm from the inner end and 101 mm from the outer end, about two-thirds along |
| Jet aileron | About 5 mm from the inner end |
| Canard aircraft, wing control surface | 73 mm from the inner end and 260 mm from the outer end, about one-fifth along |
| Canard aircraft, elevator | 3 mm from the inner end and 340 mm from the outer end |

The jet flap's horn is well away from both ends. The jet's aileron and the canard's elevator have their horns at one end, so they depend on being rigid enough. The canard's wing surface is in between. Their twist has not been calculated or tested. Neither design has been printed, load tested, or flown.

## Exceptions
**Rigid surfaces.** A horn near one end is acceptable if the surface is stiff enough that its far end follows the horn under load.

**Hinge position.** Move the horn along the span if it would hit a hinge or its gap.

**Servo position.** The horn must line up with its servo. If the servo cannot go near the middle, stiffen the surface or use a second horn.

## How to check
1. Measure from the horn to each end of the surface, along the hinge.
2. **Pass:** the two distances are close to equal, or the design gives a reason and shows that the surface is rigid enough.
3. To test the stiffness, hold the horn still and press on the far trailing edge with the expected load. Compare the angle at the horn with the angle at the far end.

## Open questions
- `TBD`: how much twist is acceptable at the end of a flap or aileron.
- `TBD`: how far from the middle a horn can be on a highly loaded surface.
- Are the jet's aileron and the canard's elevator rigid enough with their horns at the inner end?

---
id: RULE-CTRL-010
title: Keep an even gap between the control surface and the wing
type: rule
summary: Curve the wing's trailing edge around the round nose of a control surface, with an even gap of about 0.5 mm to 0.6 mm.
tags: [control-surface, elevon, aileron, hinge, gap, cove, tolerance, clearance]
status: print-tested
applies_when: FDM printed control surfaces that turn on a rod or pin inside a rounded nose. The example values come from a 1 m flying wing with a nose radius of 3 mm to 4 mm.
sources: ["measured: Claude (AI model), 2026-12-27, from the STL files of Stunt Double's Interceptor V2, February 2025 and January 2026 releases: Wing Servo L, Wing Inner L, Wing Outer L, Elevon Inner L, Elevon Outer L", "reference: Stunt Double, Interceptor V2 Instruction Manual, January 6th 2026, pages 5 and 15", "experience: PADRL maintainer, who built the aircraft around May 2025, for the hinges working with minimal cleanup and no sanding", "calculated: smallest gap with the rod play taken up, inputs shown under Why"]
related: [INTF-CTRL-002, COMP-CTRL-001]                # IDs only
updated: 2026-12-27
evidence: ["Interceptor V2: printed and built by the maintainer, not flown by them"]
strength: should
---
## Rule
Round the front of the control surface around the hinge axis, and shape the wing's trailing edge as a matching hollow curve. Leave an even gap of about 0.5 mm to 0.6 mm between them, and always more than the play in the hinge.

This is the gap on one side, measured straight across from the wing to the surface. It is not a total clearance.

![Section through the hinge at neutral and with the trailing edge 30 degrees down](control-surface-skin-gap-section.png)

*Illustration only. The skin slope, rod size, and 30° angle are not design recommendations.*

## Why
When both curves are centered on the hinge axis, the gap hardly changes as the surface turns. The surface can then sit close to the wing skin without touching it, and no large slot opens at full travel.

**Too small:** print variation, a rough seam, or play in the hinge lets the surface rub or jam.

**Too large:** more air leaks from the lower to the upper side, which makes the surface less effective and adds drag.

**Credit:** the reference geometry comes from the Interceptor V2, designed by Stunt Double and [published on Thingiverse](https://www.thingiverse.com/thing:6946673). Its gap gets smaller toward the tip, along with the wing:

| Place on the hinge line | Nose radius | Gap at neutral | Gap at 30° either way |
|---|---|---|---|
| Near the root | 4.1 mm | 0.63 mm | 0.57 mm |
| Near the center support | 3.6 mm | 0.56 mm | 0.51 mm |
| Near the tip | 3.1 mm | 0.47 mm | 0.43 mm |

These are from the February 2025 release. The January 2026 release is slightly tighter, from 0.59 mm near the root to 0.46 mm near the tip. The maintainer built the 2025 release and expects the 2026 gaps to work too, but has not tested them.

**Allowing for play:** the rod fits in INTF-CTRL-002 let the surface move up to 0.3 mm toward the wing. The smallest gap near the tip is then about 0.13 mm (0.43 − 0.3), so the surface still does not touch. With a 0.3 mm gap it could.

The designer describes the tolerances as very tight, so that the elevons have no slop, and says the elevon edges can be lightly sanded if they do not move freely. The maintainer built the aircraft around May 2025 and needed only minimal cleanup after printing, with no sanding. They have not flown it.

## Exceptions
**Flexible hinges.** A sheet hinge such as COMP-CTRL-001 has no fixed axis inside the surface. It uses sloped edges instead of a round nose.

**Slots meant to pass air.** Slotted flaps need a shaped slot, not the smallest gap.

**Less accurate printers.** Use a larger gap if a test piece rubs.

## How to check
1. In CAD, turn the surface to full travel both ways and measure the smallest gap at the root, middle, and tip.
2. Add up the play in the hinge. Half of each total clearance counts, once for the wing and once for the surface.
3. Print a short test piece of the wing and surface, fit the rod, and turn it through full travel.
4. **Pass:** the smallest gap in CAD is larger than the play, and the test piece turns without rubbing.

## Open questions
- Which printer, material, and settings did the maintainer use? The result may differ on other printers.
- Should the gap grow with the size of the aircraft? Only one design has been measured.
- `TBD`: how much a larger gap reduces control and adds drag at this size.

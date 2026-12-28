---
id: RULE-AVI-003
title: Keep motor wires walled off from carbon
type: rule
summary: Run motor and battery wires in their own duct, with a printed wall between them and any carbon tube, rod, or sheet, because carbon conducts and can wear through the insulation.
tags: [wiring, motor-wires, phase-wires, carbon-tube, spar, short-circuit, fire, chafing, duct]
status: draft
applies_when: Aircraft with carbon tubes, rods, or sheet near motor or battery wires, such as a wing with a carbon spar and wing-mounted motors
sources: ["experience: PADRL maintainer, for wanting motor wires kept separate from the spar", "reference: Chris Mulcahy, RC Helicopters, Model Aviation, April 2014, https://library.modelaviation.com/article/rc-helicopters-201404", "measured: Claude (AI model), 2026-12-28, from the CAD model of the maintainer's 1.6 m B-17 design"]
related: [RULE-PROP-002, RULE-SPAR-001]                # IDs only
updated: 2026-12-28
evidence: []               # the referenced case is a failure without protection, not a test of this rule
strength: should
---
## Rule
Give motor and battery wires their own duct or channel, with a solid printed wall between them and any carbon tube, rod, or sheet. Do not run them loose in the same space as the carbon.

![Section across a wing with wires touching a carbon tube, and with the wires in their own duct](wall-off-motor-wires-from-carbon-section.png)

*Illustration only. Shapes, sizes, and spacing are not design recommendations.*

## Why
Carbon conducts electricity, and its edges are hard. In a vibrating airframe, a wire that rests on it can wear through its insulation. If two bare wires then touch the same piece of carbon, current flows through it. The carbon gets hot, and it may burn or lose its strength.

**This has happened.** Chris Mulcahy describes a 700-size electric helicopter that caught fire in flight. The covering on the motor and speed controller wires had rubbed away where they crossed a flat part of a carbon side frame. The current burned the resin out of the frame. Two layers of heat-shrink tubing had not been enough.

A wall prevents the contact in the first place, and it cannot shift the way tape or a cable tie can.

**Example, from the maintainer's 1.6 m B-17 design.** Its first version had this fault: the wire tunnels cut 0.5 mm to 1.2 mm into the main spar's hole, so the bare tube stood inside them. The corrected version runs the wires in closed ducts through the hollow wing:

| Feature | Corrected version |
|---|---|
| Duct wall | 0.9 mm |
| Smallest gap from the wire space to a carbon tube | 1.9 mm, from sampled points |

These sizes are an example, not a recommendation. Nothing here has been printed, load tested, or flown.

## Exceptions
**A crossing with no room for a wall.** Sleeve the wires with something that resists rubbing, tie them down so they cannot move, and keep the crossing short. Inspect it regularly.

**Carbon that is fully covered.** A tube inside a glued printed sleeve with no gaps is already walled off.

## How to check
1. Follow every motor and battery wire from end to end in CAD.
2. At each point where it passes carbon, look for the wall between them. Check where the duct crosses a spar and where it ends, since faults hide there.
3. Slice the part and check that the wall is still there. A thin wall can disappear in the slicer.
4. On the finished aircraft, check that no wire can be pushed against bare carbon.
5. **Pass:** a wall separates the wires from the carbon everywhere, or each remaining crossing is sleeved and tied down.

## Open questions
- Should the rule also cover servo and receiver wires? They carry less current, but a short could still cut power to the controls.
- Is a wall printed in a carbon-filled filament, such as PETG-CF, a good enough insulator? It has not been checked. Use an unfilled filament for the wall if in doubt.
- `TBD`: a recommended smallest wall thickness.

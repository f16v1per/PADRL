---
id: RULE-HDW-001
title: Install bolts with the head on top
type: rule
summary: Put the bolt head above and the nut below, so the bolt stays in place if the nut comes off.
tags: [bolt, nut, fastener, safety, wing-bolt]
status: flight-tested
applies_when: Bolts that pass vertically, or nearly so, through a joint and are held by a nut
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design"]
related: [COMP-WING-001, INTF-WING-001, INTF-WING-002, RULE-GEAR-002, RULE-WING-001]
updated: 2026-12-27
evidence: ["Established practice: standard in aviation for over a century, per the PADRL maintainer"]
strength: should
---
## Rule
Install vertical bolts with the head on top and the nut underneath.

![Side section of a bolt with its head on top and one with its head below, after the nut comes off](bolt-heads-on-top-side-section.png)

*Illustration only. The sketch shows relative position, and its shapes and sizes are not design recommendations.*

## Why
If the nut backs off, gravity keeps the bolt in its hole and the joint can still hold. With the head underneath, the bolt can drop out. The maintainer describes this as standard aviation practice.

Gravity only helps while the aircraft is roughly upright. In inverted flight, rolls, or hard maneuvers it does not hold the bolt, so this practice does not replace a locking nut.

Example: the wing bolts on the maintainer's 80 mm EDF jet drop in from the top and thread into nylon lock nuts in pockets below. Nothing here has been printed, load tested, or flown.

## Exceptions
**No access from above.** If the bolt can only go in from below, use the reverse direction and rely on a positive lock, such as a lock nut.

**Threads in the part.** The rule does not apply to screws that thread into an insert or the part itself, because there is no nut to lose.

## How to check
1. Set the aircraft upright.
2. Find each vertical bolt held by a nut.
3. **Pass:** the head is above the nut, or the design documents which exception applies.

## Open questions
- A published aviation reference for this practice has not been found. FAA AC 43.13-1B chapter 7 was searched, and no guidance on head direction was found there.
- Should the rule also require a locking nut?
- For bolts that are not vertical, should the rule give a direction, such as head forward?

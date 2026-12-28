---
id: RULE-CTRL-009
title: Add glue holes over hinge pockets
type: rule
summary: Put a small hole in the skin over each glued hinge, away from the hinge line, so glue reaches the hinge without stiffening the part that bends.
tags: [hinge, tpu, ca-glue, glue-hole, control-surface, assembly]
status: flight-tested
applies_when: Flexible sheet hinges glued into pockets in a printed wing or control surface
sources: ["reference: Oliver C, Rifter, Sabre, Scimitar mini-sized FPV cruisers, RC Groups thread 4223695, https://www.rcgroups.com/forums/showthread.php?4223695-Rifter-Sabre-Scimitar-mini-sized-FPV-cruisers", "experience: PADRL maintainer, who built the aircraft, for the purpose of the holes, gluing with a few drops of CA, and the holes being meant to reach the pocket", "measured: Claude (AI model), 2026-12-27, from the 3MF files of Oliver C's Scimitar v3 flying wing: Wing L 2", "calculated: distance from the hinge line, inputs shown under Why"]
related: [COMP-CTRL-001]                # IDs only
updated: 2026-12-27
evidence: ["Scimitar v3: printed and built by the PADRL maintainer, and flown by other builders, as the maintainer reports"]
strength: should
---
## Rule
Add one small hole through the skin over each hinge pocket, near the buried end of the hinge. The hole goes all the way into the pocket. After the hinge is in place, put a few drops of CA glue into the hole.

Keep the hole away from the hinge line, so the glue bonds the buried end and does not reach the part that bends. Put it on the underside where it shows less.

![Section through a glue hole, and the underside of a wing with three glue holes](glue-holes-over-hinge-pockets-section.png)

*Illustration only. The gap at the hinge line, the glue spread, the hinge spacing, and the airfoil are not design recommendations.*

## Why
CA glue is thin and spreads along narrow gaps. Glue applied at the open edge of the pocket passes the hinge line first and can set there. The hinge then becomes stiff, and may crack or bind.

A hole over the buried end puts the glue where the bond is needed. It also lets the hinge be placed and adjusted dry, then glued without taking it out.

**Credit:** the reference geometry comes from the Scimitar, designed by Oliver C and [published on RC Groups](https://www.rcgroups.com/forums/showthread.php?4223695-Rifter-Sabre-Scimitar-mini-sized-FPV-cruisers).

Example, from the Scimitar v3 wing:

| Feature | Value |
|---|---|
| Hole diameter | 3.5 mm |
| Hole center to the hinge line | 5.0 mm to 5.5 mm |
| Nearest edge of the hole to the hinge line | About 3.3 mm (5.0 − 3.5 / 2) |
| Holes per hinge | 1, on the wing side only |
| Side | Underside |

**Error in the Scimitar's 3MF file:** its glue holes stop 0.75 mm short of the pocket. The maintainer believes they were meant to go through, and that a model repair may have closed them. If you use that file, drill or pierce the holes before fitting the hinges.

**Why only the wing side:** the hinges are glued into the aileron first, one at a time, with nothing to line up. In the wing, all of them have to go in together, so they can only be glued once they are in place.

## Exceptions
**Hinges held another way.** Pinned hinges, or hinges held by screws, do not need glue holes.

**The side that is glued first.** Hinges can be glued into that side one at a time, so it does not need holes.

## How to check
1. Find each glued hinge pocket and its glue hole.
2. Check that the hole opens into the pocket, lines up with the buried part of the hinge, and does not overlap the hinge line.
3. Check the exported and sliced files too. A mesh repair can close a small hole.
4. **Pass:** all of these are true for every hinge, and the hinge line is still flexible after gluing.

## Open questions
- `TBD`: the best hole size and the amount of glue for each hinge size.

---
id: RULE-PRN-002
title: Chamfer the edges of sliding fits
type: rule
summary: Chamfer the corners of keys, tongues, and sockets by 0.5 mm so they slide together without catching.
tags: [chamfer, fit, key, socket, tolerance]
status: reviewed
applies_when: Printed parts that slide into one another, such as wing keys, tongues, and sockets
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design"]
related: [COMP-BAT-001, INTF-CTRL-001, INTF-FUS-001, INTF-WING-001, RULE-WING-001]
updated: 2026-12-28
strength: should
---
## Rule
Chamfer the edges of printed keys, tongues, and the sockets they slide into by 0.5 mm.

![A key and socket with sharp corners and with chamfered corners](chamfer-sliding-fits-key-and-socket.png)

*Illustration only. The sketch shows relative position, and its shapes and sizes are not design recommendations.*

## Why
Sharp corners cause fit problems when one printed part slides into another, even when the flat faces have the right clearance. A small chamfer takes the corners out of the fit.

Example: on the maintainer's 80 mm EDF jet, each wing key has a 0.5 mm chamfer on its four long corners and its leading end. The matching sockets in the fuselage are chamfered at the mouth. Nothing here has been printed, load tested, or flown.

The chamfer does not replace clearance. The flat faces still need the clearance given on the part or in [`conventions/`](../../conventions/README.md).

## Exceptions
**The corner locates the part.** Leave a corner sharp only if the design depends on it for position, and say so.

**Very small features.** If 0.5 mm would remove too much of the feature, use a smaller chamfer.

## How to check
1. Find each key or tongue and the socket it enters.
2. Check the long corners and leading end of the key, and the mouth of the socket.
3. **Pass:** those edges have a 0.5 mm chamfer, or the design documents which exception applies.

## Open questions
- Whether 0.5 mm is enough for larger nozzles or rougher prints has not been tested.
- Should the internal corners of the socket be relieved too, not only its mouth?

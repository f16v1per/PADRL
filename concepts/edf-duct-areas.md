---
id: CONC-PROP-001
title: Comparing EDF duct areas
type: concept
summary: How to compare the intake, duct, and nozzle areas of an EDF aircraft with the open area of its fan.
tags: [edf, duct, intake, nozzle, fan-area]
status: draft
applies_when: Aircraft with an electric ducted fan and a shaped intake or exhaust duct
sources: ["measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design", "calculated: areas from the duct section outlines and the fan's open ring, inputs shown under How it works"]
related: [RULE-PROP-001, RULE-PROP-005]                # IDs only
updated: 2026-12-27
---
## Summary
The hub in the middle of a ducted fan blocks part of the circle, so air passes only through the ring around it. Comparing intake, duct, and nozzle areas with that open ring gives a different picture from comparing them with the full circle.

## How it works
Open area of the fan:

`open ring = π/4 × (bore² − hub²)`

![A fan's open ring beside a bar chart of duct areas in an 80 mm EDF jet](edf-duct-areas-open-ring.png)

*Illustration only. The fan shape is simplified, and the areas describe one design. They are not targets.*

Worked example, from an 80 mm EDF jet with an 80.4 mm bore and a 44 mm hub:

- Full circle: π/4 × 80.4² = 5,077 mm²
- Hub: π/4 × 44² = 1,521 mm²
- Open ring: 5,077 − 1,521 = 3,556 mm²

| Section | Area | Compared with the full circle | Compared with the open ring |
|---|---|---|---|
| Intake mouth | 4,859 mm² | 96% | 137% |
| Duct, about 40 mm ahead of the fan | 5,024 mm² | 99% | 141% |
| Nozzle | 3,907 mm² | 77% | 110% |

Against the full circle, the nozzle looks like a strong squeeze. Against the open ring, it is slightly larger than the area the air has already passed through.

**The 44 mm hub is a guess, not a measurement,** so the last column will change once the real hub is measured. This design has not been printed, load tested, or flown.

## Trade-offs
| Choice | What changes |
|---|---|
| Compare with the full circle | Needs only the bore, but ignores the hub |
| Compare with the open ring | Counts the hub, but needs a measured hub diameter |
| Larger nozzle | The air leaves more slowly for the same flow |
| Smaller nozzle | The air leaves faster for the same flow, and the fan works against more back pressure |
| Larger intake mouth | The air enters more slowly for the same flow, and the opening takes more room on the airframe |

## Related rules
RULE-PROP-001 covers closing the gaps around the fan. RULE-PROP-005 covers the length of the tail pipe. No rule covers duct areas yet.

## Open questions
- What is the real hub diameter of the fan? The example uses a guess of 44 mm.
- Which intake and nozzle areas work best, and how does that depend on flight speed? No sourced or tested values are recorded.
- The trade-offs assume smooth, steady flow. They have not been tested on this design.

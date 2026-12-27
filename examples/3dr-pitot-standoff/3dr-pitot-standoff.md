---
id: EXMP-AIR-001
title: 3DR pitot tube and example standoff
type: example
summary: Reference geometry of the 3DR pitot tube and a two-piece standoff that holds it, for designing or checking a pitot mount.
tags: [pitot, airspeed, air-data, 3dr, standoff, reference-geometry]
status: draft
applies_when: Aircraft that carry the 3DR pitot tube, or a probe with the same body and barbs
sources: ["reference: PADRL maintainer, pitot-tube.stl and 3dr-pitot-standoff.step, supplied 2026-12-27", "measured: Claude (AI model), 2026-12-27, from those two files"]
related: [COMP-AIR-001, DATA-AIR-001]                # IDs only
updated: 2026-12-27
---
## Requirements
Hold a 3DR pitot tube clear of the airframe, pointing forward, and carry its two pressure tubes inside.

## Entries used
None. This design came before the library. Its pocket is reused in COMP-AIR-001.

## Design
![One half of the standoff with the probe in place](3dr-pitot-standoff-half-with-probe.png)

| File | Contents |
|---|---|
| [`pitot-tube.stl`](pitot-tube.stl) | The 3DR pitot tube, in mm |
| [`3dr-pitot-standoff.step`](3dr-pitot-standoff.step) | Both standoff halves, the probe in position, and a locating pin |

Both files are unchanged copies of the originals. The STEP file says it was converted from an STL, so it has no feature history. To change dimensions, use COMP-AIR-001.

**Axes differ from the library.** In the STEP file the probe points along −Y, Z is up, and Z = 0 is the underside of the flange.

**Probe:** see DATA-AIR-001. A straight barb leaves the back of the body, and a second barb angles down by about 22°. The straight one runs to the front opening, so it carries total pressure. The angled one is taken to be the static barb.

**The probe STL is a shape reference, not a working probe.** The bore of the angled barb stops inside solid material, so a print of it would not pass static pressure.

**Standoff:**

| Feature | Size |
|---|---|
| Probe bore | Ø4.1 × 17.2 mm |
| Barb chamber | Ø6.6 mm, tapering slightly, 30.3 mm long |
| Stop rib | 1.2 mm thick, 1.4 mm behind the front of the chamber, upper half only |
| Probe axis above the skin | 38 mm |
| Flange | 37 × 20 mm, 0.6 mm thick at the edge |
| Spigot through the skin | 10.6 × 7 mm outside, 20 mm deep |
| Locating pin | Ø1.75 mm in Ø1.9 mm holes |

The probe slides in from the front until its domed end meets the stop rib. The opening below the chamber gives the angled barb and both tubes room to turn down into the mast. The halves meet on the center plane.

## Results
`TBD`. No print, fit, or flight record came with these files.

In CAD, the probe fits the bore with 0.1 mm total clearance.

## Lessons
- The space around the barbs is what makes the probe fit. Keep it when changing the outside shape.
- Splitting on the center plane leaves the bore and duct open while printing.

## Open questions
- Who made each model, and under what license? Until this is known, do not assume the repository's CC BY 4.0 license covers these two files.
- `TBD`: print, fit, and flight results.
- Does the STL match a real 3DR probe? Measure one, especially the body diameter and barbs.
- What stops the probe sliding forward? The model shows only the bore's friction.
- Which tubing size was used?

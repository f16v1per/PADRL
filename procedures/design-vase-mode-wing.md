---
id: PROC-WING-001
title: Design a vase-mode wing panel
type: procedure
summary: Steps to model a straight wing panel whose skin, ribs, and spar tubes print as one unbroken line per layer.
tags: [wing, vase-mode, spiral, single-wall, lw-pla, rib, slit, slicer, gap-closing]
status: draft
applies_when: Straight, untapered FDM wing panels printed standing on end in one material with one wall, with separate tubes as spars
sources: ["reference: Danie Conradie, A Guide To 3D Printing Model Aircraft Wings, Hackaday, 2022-08-26, https://hackaday.com/2022/08/26/a-guide-to-3d-printing-model-aircraft-wings/", "measured: Claude (AI model), 2026-12-27, from the VTOL wing STL and the 180 mm NACA 4412 STEP file supplied by the PADRL maintainer", "calculated: line spacing at slits and gaps, inputs shown under Steps", "calculated: test slices in OrcaSlicer with a 0.4 mm nozzle, 0.45 mm line, and 0.2 mm layers"]
related: [CONC-WING-001, RULE-SPAR-001]                # IDs only
updated: 2026-12-28
---
## Goal
A solid CAD model of a wing panel that a slicer turns into one continuous line per layer. CONC-WING-001 explains how the method works.

## Inputs
- Airfoil, chord, and panel span. The span has to fit the printer's height.
- Outside diameter and chordwise position of each spar tube.
- Printed line width, called `w` below. The worked values use 0.45 mm.
- The slicer, and its gap closing setting.

## Steps
**Shortcut:** [Vase Wing](https://github.com/f16v1per/vase-wing), a separate tool, does steps 3 to 9 on a solid wing panel. It is experimental: one wing has been printed, with an earlier version. Its [step-by-step guide](https://github.com/f16v1per/vase-wing/blob/main/docs/converter-guide.md) covers slicing and gives the settings to use in place of steps 10 and 11. Steps 12 to 14 still apply.

**Model the solid**

1. Draw the airfoil and extrude it along the span as a **solid** body. Do not shell it. Keep the trailing edge thicker than `w`, or the outline cannot follow it.
2. Cut a hole for each spar tube. Use the default clearance in `conventions/` unless the fit is specified. See RULE-SPAR-001 for the center spar.

**Draw the ribs as thin bodies**

3. In a separate body, draw a crossing diagonal grid seen from above, and extend it through the wing's thickness. Make each rib as thick as the slit you want. Both examples use 0.1 mm, with ribs leaning 45° and about 56° from vertical.
4. Split every rib into upper and lower halves, leaving a gap between them. The gap stays solid and holds the front and rear of the wing together.

   | Gap | Result, from line spacing = gap − `w` |
   |---|---|
   | Below `w` | No room for a line. The layer breaks into pieces. |
   | `w` to 2 × `w` (0.45 mm to 0.9 mm) | The two lines overlap, joining the rib halves |
   | Above 2 × `w` | The lines do not touch, so the halves are not joined |

   The NACA example uses 0.6 mm. The VTOL example uses 1.0 mm.
5. Cut lightening holes through the ribs, running along the span. Leave a strip of rib along each skin. The examples leave about 2 mm.
6. Trim the ribs so they stay clear of every spar hole. A slit that breaks into a hole changes the path.

**Combine them**

7. Subtract the ribs from the solid wing. They become slits that open through the skin.
8. For each spar hole, cut one slit from the hole through the nearest skin. Cut a second slit from the hole toward the opposite skin, and stop it short of the outside. The examples stop 1.0 mm to 1.1 mm short. At that size, the table in step 4 predicts the web and skin do not quite touch, so a slightly smaller distance may join them better.

**Check the model**

9. Cut sections across the span at several heights, including where ribs cross and where lightening holes begin and end. Each section must be **one closed outline** with no separate loops.

**Slice it**

10. Turn on spiral or vase mode, with 1 wall, no infill, and no top layers. Use no bottom layers if the spar tubes must pass through.
11. Set gap closing below half of the narrowest slit. OrcaSlicer calls it the slice gap closing radius and seals gaps up to twice its value:

    | Slit | OrcaSlicer at 0.049 mm, its default | OrcaSlicer at 0.004 mm |
    |---|---|---|
    | 0.1 mm, NACA example | Stays open | Stays open |
    | 0.01 mm, VTOL spar slits | Sealed. The spar tube prints as a loose ring. | Stays open |

    ![The same wing layer with its spar slits sealed and open](design-vase-mode-wing-slit-closing.png)

    *Illustration only. One layer of the VTOL example, sliced in OrcaSlicer. The shape is not a design recommendation.*

12. Look through the preview with travel moves shown. OrcaSlicer gave no warning in the test slice where the line broke, so check by eye.

**Test it**

13. Print a short piece that includes a full rib crossing and every spar tube. Try to pull the two lines of a rib apart, and slide the spars in.
14. If the lines separate, raise the flow slightly or narrow the slits, then repeat from step 9. A wider line setting alone does not help, because the slicer moves the lines apart to match.

## Done when
- Every section checked is one closed outline.
- The slicer preview shows no travel moves between the first and last layers.
- In the test piece, the ribs are fused, the skin has no open slits, and the spar tubes fit.

## Open questions
- `TBD`: how much to raise the flow so the rib lines fuse, for ordinary PLA and for LW-PLA.
- `TBD`: the best rib spacing, lean, and lightening hole size for a given chord and load.
- How far can ribs lean before the overhang prints badly? The VTOL example leans about 56°, but no print record is available here.
- The gap table assumes lines of constant width placed exactly half a line inside the outline. It has not been tested in print.
- How should panels be joined to each other, and spars bonded in? The examples do not show this.
- Only OrcaSlicer was tested. Other slicers may close gaps differently.
- No CAD model is included. The example files belong to their designers, and their license terms have not been checked.

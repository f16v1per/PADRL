---
id: RULE-PRN-003
title: Use fine bores to add walls inside clamped areas
type: rule
summary: Cut a grid of fine bores through a lightly filled part where it is clamped or loaded, so the slicer prints extra walls there.
tags: [slicer, walls, infill, reinforcement, compression, control-horn, control-surface]
status: reviewed
applies_when: FDM parts printed with few walls and low infill that are squeezed or loaded in one area, such as between control horn plates
sources: ["experience: PADRL maintainer", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design", "calculated: share of the area that is plastic, inputs shown under Why"]
related: [CONC-WING-001, RULE-CTRL-005, RULE-CTRL-006, RULE-WING-002]                # IDs only
updated: 2026-12-27
strength: should
---
## Rule
Where a lightly filled part is clamped or loaded in one area, cut a grid of fine bores through that area. The slicer prints a wall around each bore, which puts much more material in that area.

Run the bores parallel to the print direction, from the bed upward, so that every layer gets a complete ring around each bore. Leave the bores open. Do not fill them in.

![One printed layer of a flap at its control horn, without and with the bores](bores-to-add-walls-layer-view.png)

*Illustration only. One layer, drawn from the CAD model with its print settings, not output from a slicer. Line width and infill pattern are assumed. Shapes, sizes, and bore spacing are not design recommendations.*

## Why
A light control surface is mostly empty inside. Between control horn plates, that cavity collapses easily when the screws squeeze the plates together or the horn pushes on one side. The bores turn the empty space into a cluster of printed walls that carries the compression.

The reinforcement is part of the model, so the rest of the part stays light and no separate slicer settings are needed for that area.

Example, from the control surfaces of the maintainer's 80 mm EDF jet. These are values from one design, not recommendations:

| Feature | Value |
|---|---|
| Print settings | 1 wall, 6% infill |
| Bore diameter | 0.8 mm |
| Bore spacing | 1.9 mm along the chord, 1.8 mm through the thickness |
| Bore length | About 15 mm to 16 mm, parallel to the hinge axis |
| Number of bores | 28 to 45 beside each horn |
| Print orientation | Standing on the inner end, so the bores run along the print direction |

The grid surrounds the horn slot and leaves gaps where the two screws pass.

**How much it adds:** calculated from the flap layer in the illustration, 5 mm into the bores, with an assumed line width of 0.45 mm and the outer wall left out.

| Between the plates | Share of the area that is plastic |
|---|---|
| Without bores | About 8% |
| With bores | About 38% |

The area is much denser, but not solid. The gaps for the screws and next to the plates stay empty. Inside the grid itself, the share is about 52%:

- Each ring is 0.8 + 2 × 0.45 = 1.7 mm across
- Wall area per bore = π/4 × (1.7² − 0.8²) = 1.77 mm²
- Grid area per bore = 1.9 × 1.8 = 3.42 mm²

This design has not been printed, load tested, or flown.

## Exceptions
**Already solid.** Parts with enough walls or infill to be solid in that area do not need bores.

**A solid insert.** A separate block or spacer that carries the clamping load can be used instead.

## How to check
1. Slice the part with the settings it will be printed with.
2. Look at the layers through the clamped area.
3. **Pass:** the slicer shows a closed wall around every bore, and no large empty space is left between the plates.

## Open questions
- `TBD`: the best bore diameter and spacing for each nozzle size and line width.
- Do all slicers keep bores this small? Some settings may close or skip narrow gaps, so check the sliced preview.
- Should the grid be tighter, or reach closer to the plates? In the example, a little over a third of the area is plastic.
- How much stronger is it? No crush test has been done with and without the bores.
- Does it work as well when the bores do not run along the print direction?

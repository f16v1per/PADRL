# Vase wing converter

`vase_convert.py` turns a solid wing or tail panel (STL or 3MF, in millimetres) into a solid that prints as one continuous line in spiral vase mode. It adds crossing ribs, joins spar tubes and pockets to the skin, and checks every layer. CONC-WING-001 explains how the method works, and PROC-WING-001 covers doing it by hand.

> **Experimental.** Converted wings have been sliced in OrcaSlicer, but none has been printed. Print a short test section first.

![Rib layout and nozzle paths of a converted wing](vase-wing-demo.png)

*Illustration only. Output of `--preview` for a generated test wing at the default settings. The wing's shape and hole positions are not design recommendations.*

## When to use it

- The part is one closed, solid wing or tail panel, without modelled infill, ribs, or hollow skin.
- It can print standing on end, with the span pointing up.

Do not use it for fuselages, or for parts that are already hollow. Export STEP files to STL or 3MF first.

## How to run it

**AI models:** run the script and read its report. Do not load the mesh or rebuild this geometry yourself.

Run these from this folder. With [`uv`](https://docs.astral.sh/uv/), the packages install themselves:

```text
uv run vase_convert.py inspect wing.stl
uv run vase_convert.py convert wing.stl -o wing_vase.3mf --preview
uv run vase_convert.py preview wing_vase.3mf
```

Without `uv`, run `pip install numpy shapely trimesh manifold3d scipy matplotlib`, then use `python` in place of `uv run`.

`inspect` reports size, holes, and print direction. Skip it if the part is clearly a wing panel. `convert` took 25 to 45 seconds for panels 180 mm to 225 mm long.

| Option | Default | Meaning |
|---|---|---|
| `--rib-spacing MM [MM]` | 25 | Distance between ribs along the chord. Larger is lighter |
| `--rib-angle DEG [DEG]` | 45 -45 | Angle from the span, up to 60. One value makes one set of ribs |
| `--rib-strip MM` | 2 | Rib kept along the skin beside the lightening holes |
| `--solid-ribs` | off | No lightening holes |
| `--up` | auto | CAD direction that points up in the print. Write negatives as `--up=-x` |
| `--layer-height`, `--line-width` | 0.2, 0.45 | Match the slicer profile |
| `--slit MM` | 0.11 | Gap between the two lines of a rib. OrcaSlicer's default gap closing seals slits below about 0.1 mm |
| `--original-coords` | off | Keep the CAD position, for checking fit in an assembly |
| `--preview` | off | Save a PNG with the rib layout and three nozzle paths |
| `--no-tie` | off | Refuse a panel that splits into pieces instead of tying it together |
| `--force` | off | Replace an existing output file |

The defaults are starting points that sliced correctly. They are not tested for strength.

## Reading the report

Each command prints one JSON object.

| Exit code | Meaning | What to do |
|---|---|---|
| 0 | Converted, and every layer is one line | Pass on `notes` and `slicer` to the user |
| 2 | This part or setting does not work | Follow `try`. If it still fails after two attempts, show the user `reason` |
| 1 | Wrong input, or an internal error | Correct the input named in `reason` |

No file is written unless every layer passes. Always tell the user about these `notes`:

- **CUT OFF AFTER PRINTING**: a strip was added to hold separate pieces together. It is not part of the wing.
- **Walls that start over air**: lengths of line with little below them. Give the heights so the user can check the slicer preview. Where ribs cross beside a spar tube, the line often sits just beside the one below it, about 0.6 mm away. Near slots and pockets it can be further away and may sag.

`estimated_weight_g` covers the walls only. Solid bottom layers, brim, and purge are extra.

## Slicer settings

Spiral vase on, 3 bottom layers, no supports, and the layer height and line width used here. Bottom layers cover any spar hole that opens onto the bed, so use none if a tube must pass through.

## Limits

- The output is a mesh. Make design changes in the original CAD model, then convert again.
- A panel is refused if it splits into pieces twice, or if the pieces join again across more than 10 mm.
- The check covers the nozzle path, not strength or how well the ribs fuse.

## What it has been tried on

| Part | Result |
|---|---|
| Scimitar v3 left wing panel, 225 mm span, with spar hole, servo pocket, and hinge slots | Sliced as one line per layer at 0.16, 0.2, and 0.28 mm layers |
| The same panel mirrored, with ribs at 30° and -50° | Sliced as one line per layer |
| Straight NACA 4412 panel, 180 mm span, two spar holes, with and without a notch | Sliced as one line per layer |
| The tapered test wing pictured above, 200 mm span | Sliced as one line per layer |

All slices used OrcaSlicer with a 0.4 mm nozzle and a 0.45 mm line. "One line per layer" means no travel moves between the solid bottom layers and the final layer.

## Files

| File | Role |
|---|---|
| `vase_convert.py` | The command to run: reads the part, builds the solid, checks it |
| `vase_planner.py` | Decides where the slits go. Used by `vase_convert.py` |

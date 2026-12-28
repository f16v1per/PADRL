# Vase wing converter

`vase_convert.py` turns a solid wing or tail panel (STL or 3MF, in millimetres) into a solid that prints as one continuous line in spiral vase mode. It adds crossing ribs, joins spar tubes and pockets to the skin, and checks every layer. CONC-WING-001 explains how the method works, and PROC-WING-001 covers doing it by hand.

> **Experimental.** One wing has been printed, with an earlier version. See [What it has been tried on](#what-it-has-been-tried-on). Print a short test section first.

**New to this? Follow the [step-by-step guide](guide.md).** It covers installing, converting, slicing, and what to do when something goes wrong.

![Rib layout and nozzle paths of a converted wing](vase-wing-demo.png)

*Illustration only. Output of `--preview` for a generated test wing at the default settings. The wing's shape and hole positions are not design recommendations.*

## When to use it

- The part is one closed, solid wing or tail panel, without modelled infill, ribs, or hollow skin.
- It can print standing on end, with the span pointing up.

Do not use it for fuselages, or for parts that are already hollow. Export STEP files to STL or 3MF first.

## How to use it

1. Export the wing from CAD as one **solid** body, in STL or 3MF, in millimetres.
2. Install [`uv`](https://docs.astral.sh/uv/). It installs the packages the script needs.
3. In this folder, run:

   ```text
   uv run vase_convert.py convert "wing.stl" -o "wing vase.3mf" --line-width 0.42 --slit 0.02 --preview
   ```

   Set `--line-width` to the outer wall width in your slicer profile.
4. If the report says `"ok": true`, open the 3MF in Bambu Studio or OrcaSlicer **as a project**, and turn on spiral vase.
5. Check in the slicer's preview that the ribs are there. Then print a short piece before the whole wing.

Without `uv`, run `pip install numpy shapely trimesh manifold3d scipy matplotlib`, then use `python` in place of `uv run`.

**AI models:** run the script and read its report. Do not load the mesh or rebuild this geometry yourself.

| Command | What it does |
|---|---|
| `inspect wing.stl` | Reports the size, holes, and print direction in a few seconds. Skip it if the part is clearly a wing panel |
| `convert wing.stl -o wing_vase.3mf` | Makes the vase-mode solid and checks every layer. Takes about a minute for a 225 mm panel |
| `preview wing_vase.3mf` | Saves a picture of a converted part |

### Options

| Option | Default | Meaning |
|---|---|---|
| `--line-width`, `--layer-height` | 0.45, 0.2 | Match the slicer profile |
| `--slit MM` | 0.11 | Gap between the two lines of a rib. 0.02 puts them closer together, which should help them fuse, but needs a slice gap closing radius of 0.004 mm. The 3MF stores that value |
| `--rib-spacing MM [MM]` | 25 | Distance between ribs along the chord. Larger is lighter |
| `--rib-angle DEG [DEG]` | 45 -45 | Angle from the span, up to 60. One value makes one set of ribs |
| `--rib-strip MM` | 2 | Rib kept along the skin beside the lightening holes |
| `--solid-ribs` | off | No lightening holes |
| `--seam-zigzag PART` | 0.25 | The seam that joins a tube to the skin weaves from side to side by this part of the hole width, to make it harder to split. 0 keeps it straight |
| `--no-stagger` | off | Keep equal rib spacings exactly. By default the second is widened, so the ribs do not all cross on one layer |
| `--top-layers N` | 4 | Layers that close upward-facing ends, drawn by the same single line. Holes stay open. 0 leaves the ends open |
| `--bottom-layers N` | 3 | Solid bottom layers the slicer will print. The script shapes the last one so that every later layer starts at the wing's edge, clear of the ribs. The 3MF stores this value. 0 turns this off |
| `--up` | auto | CAD direction that points up in the print. Write negatives as `--up=-x` |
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

- Spiral vase on, no supports, and the layer height and line width used here.
- Bottom shell layers equal to `--bottom-layers`, which is 3 by default. They cover any spar hole that opens onto the bed. If a tube must pass through, use `--bottom-layers 0` and set none in the slicer.
- Slice gap closing radius of 0.004 mm if `--slit` is below 0.1. Otherwise the slicer's default of 0.049 mm works.

The 3MF stores the last two with the part. **Open it as a project.** If you import only its geometry, or use an STL, set them by hand.

Why bottom layers matter: in spiral mode, the slicer starts each layer at the point nearest to where the last one ended. A start that lands on a rib is carried along with it, and jumps about half way round the outline where two ribs meet. In a Bambu Studio slice, that left part of one layer about 0.1 mm too high.

## Limits

- The output is a mesh. Make design changes in the original CAD model, then convert again.
- A panel is refused if it splits into pieces twice, or if the pieces join again across more than 10 mm.
- The check covers the nozzle path, not strength or how well the ribs fuse.
- Where the wing's own outline changes suddenly, one layer can still print slightly high or low. The layers that close the top also vary in height.

## What it has been tried on

**Printed:** the Scimitar v3 left wing panel, 225 mm span, by the PADRL maintainer with an earlier version. It came out complete, with two faults:

| Fault | Cause | Change since | Printed since |
|---|---|---|---|
| The straight seams along the spars split easily | The seam was one straight line up the wing | Seams weave from side to side | No |
| Weak lines about every 12 mm | All the ribs crossed on the same layers | Rib spacings differ, so crossings are spread out | No |

**Sliced:** each part below gave one line per layer with this version, in both Bambu Studio 02.09 and OrcaSlicer 2.5.4, with 0.2 mm layers and a 0.4 mm nozzle.

| Part | Settings tried |
|---|---|
| Scimitar v3 left wing panel, 225 mm span, with a spar hole, servo pocket, and hinge slots | 0.42 mm line with 0.02 mm slit, 0.45 mm line with 0.11 mm slit, and ribs at 30° and -50° |
| The top 48 mm of the same panel | 0.42 mm line with 0.02 mm slit |
| Straight NACA 4412 panel, 180 mm span | Defaults |
| The tapered test wing pictured above, 200 mm span | Defaults |

"One line per layer" means no travel moves between the solid bottom layers and the final layer. The slices were made from the command line, so opening the files in the slicers' windows has not been tested as thoroughly.

## Files

| File | Role |
|---|---|
| `guide.md` | Step-by-step instructions, with `vase-wing-guide-ribs.png` |
| `vase_convert.py` | The command to run: reads the part, builds the solid, checks it |
| `vase_planner.py` | Decides where the slits go. Used by `vase_convert.py` |

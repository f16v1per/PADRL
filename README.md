# Printable Aircraft Design Reference Library (PADRL)

Design rules and reference geometry for 3D printable aircraft, readable by humans and AI.

> **Status: early setup.** The structure, templates, and contribution rules are in place. The first entries are being added.

## What this is

PADRL collects reusable knowledge for designing 3D printable aircraft: how parts should connect, how they should be printed, and why. It is meant to be used by a person at a CAD workstation or by an AI model designing a part.

Planned topics include:

- Pitot tube geometry and mounting
- Wing connections
- Servo and battery mounting
- Control surfaces, hinges, and linkages
- Multimaterial printing practices

It is a reference for designing aircraft, not a collection of finished planes to download.

## What's inside

| Folder | Contains |
|---|---|
| `conventions/` | Units, axes, datums, and tolerances used everywhere |
| `rules/` | Single design guidelines, each with a way to check it |
| `concepts/` | Explanations of how things work and their trade-offs |
| `components/` | Reusable parametric geometry |
| `interfaces/` | Mating standards that let separately designed parts fit together |
| `data/` | Dimensions and specs for servos, batteries, materials, and hardware |
| `procedures/` | Step-by-step design tasks |
| `examples/` | Complete worked designs, including failures |
| `templates/` | Blank forms for new entries |
| [`tools/`](tools/README.md) | List of tools that do a design task, such as converting a wing for vase mode, and the script that checks entries |

## How to use it

**Designing a part yourself:** start with `INDEX.md`, which lists every entry by ID, title, and tags. Open the entry you need and follow its related links.

**Designing with an AI model:** give the model access to this repository and have it read `AGENTS.md`, then `INDEX.md`. Ask it to cite the IDs of the entries it used, so you can check its work. `tools/README.md` lists tools it can run instead of doing the work by hand.

## Recommended practice, not law

PADRL collects practices that usually work, and geometry that has worked or was designed to work. It does not guarantee that they will work in every case, and it does not try to find the limits of every part. Check that an entry suits your own aircraft, materials, and printer.

The guidance here is a good starting point, not a set of requirements. Some designs need to do things differently because of what they are, and that is fine. If you deviate, note which entry and why, so the next person knows it was deliberate.

## How far to trust an entry

Every written entry has a status:

| Status | Meaning |
|---|---|
| `draft` | Complete layout, but unchecked. Values may be missing. |
| `reviewed` | Checked by a person. |
| `print-tested` | It has been printed and it works. |
| `flight-tested` | It has been flown and it works. |
| `deprecated` | Do not use. Links to a replacement. |

A status above `draft` records something a person did. An AI model can update it on that person's behalf, when they say it happened.

The `evidence` line at the top of a tested entry says why: an aircraft it was used on, a long-established practice, or plain geometry or physics. None of these guarantees that it will work on your aircraft, so ground test before you fly.

## CAD files

[SolidCraft](https://solidcraft.io) is the master CAD format. Each part also includes a STEP file for other CAD tools, such as Fusion and SolidWorks, and an STL for slicing. Multimaterial parts include a 3MF.

## Contributing

Read [`AGENTS.md`](AGENTS.md) before adding anything. It applies to people and AI models alike, and covers entry types, required files, naming, sources, and the final checklist.

The most important rule: **never invent a value.** If you don't know a number, write `TBD`.

To check your entries (needs Python 3):

```text
pip install pyyaml
python tools/padrl.py check
```

GitHub runs the same check on every pull request, and rebuilds `INDEX.md` after every merge. Leave `INDEX.md` out of your changes.

## License

- Documentation, data, and CAD files: [CC BY 4.0](LICENSE)
- Scripts in `tools/`: [MIT](tools/LICENSE)

You may use, adapt, and sell designs based on this library if you credit "Printable Aircraft Design Reference Library (PADRL)", link to the license, and note any changes. By contributing, you agree to license your work under the same terms.

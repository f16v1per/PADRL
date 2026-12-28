# AGENTS.md

Rules for adding or changing entries in the **Printable Aircraft Design Reference Library (PADRL)**, a library of design concepts and reference geometry for 3D printable aircraft. They apply equally to people and AI models.

In this file, **MUST** is mandatory and **SHOULD** is expected unless the entry says why not. These words govern how entries are written, not how aircraft are designed.

## What the library promises

PADRL records two things: **practices that usually work**, and **geometry that has worked or was designed to work**. It does not guarantee that either will work in every aircraft, and it does not try to prove the limits of a part.

- **What matters most** in a part is its geometry: the shape, the dimensions, and the clearances that make it fit.
- **Do not chase limits.** The largest size, highest load, or hottest temperature a part survives depends on the aircraft, material, and printer. Record a limit only if someone found one.
- **Say why it can be trusted.** "Printed and flown on this aircraft" or "common RC practice for decades" is enough. It does not need a formal test program.

## Using the library in a design

The design guidance in PADRL is **recommended practice, not law**. Some designs need to deviate because of what they are, and that is fine.

- Follow an entry by default when its `applies_when` fits the design.
- Deviate when the design calls for it. The designer decides.
- When you deviate, name the entry ID and give the reason in one line, so the choice is clearly deliberate.
- AI models: do not refuse or silently "correct" a design because it differs from an entry. Point out the difference and its likely effect, then follow the designer's decision.
- Before building geometry by hand, check `tools/README.md` for a script that already does it (section 12).

## 1. Core rules

1. **Never invent a value.** Every dimension, load, or limit MUST have a source (section 7). If a value someone needs to build the part is unknown, such as a dimension or clearance, write `TBD` and list it under Open questions. Leave out other unknowns, such as an untested load limit. The one exception is an unspecified clearance or tolerance: use the default in `conventions/` and say that you did.
2. **One concept per entry.** If the title needs "and", split it.
3. **Store each value once.** Link to it by ID everywhere else.
4. **`model.sc` is authoritative for geometry, but it is never the only record.** Any dimension needed to use a part MUST appear in text, never only in an image or CAD file.
5. **Never edit exports by hand.** Change `model.sc` and regenerate.
6. **`status` records what a person did.** An AI model may change it on a person's behalf when that person says it happened, and the entry's `evidence` line says what the status rests on (section 8). It MUST NOT raise it from its own review, a calculation, or a CAD model.
7. **Search before creating.** Check `INDEX.md` for an entry to extend or link to.

## 2. Choose the entry type

Use the first row that fits.

| If you are adding... | Type | Location | ID prefix |
|---|---|---|---|
| Measured or datasheet facts about a purchased item or material | `data` | `data/<category>.csv` | `DATA` |
| A mating standard that two or more parts must share | `interface` | `interfaces/<name>/` | `INTF` |
| Reusable geometry | `component` | `components/<name>/` | `COMP` |
| A single design guideline or limit | `rule` | `rules/<topic>/<name>.md` | `RULE` |
| An explanation of how something works, or its trade-offs | `concept` | `concepts/<name>.md` | `CONC` |
| Ordered steps for a design task | `procedure` | `procedures/<name>.md` | `PROC` |
| A complete worked design, or a documented failure | `example` | `examples/<name>/` | `EXMP` |

`concept`, `rule`, and `procedure` entries do not need CAD.

**Concept or rule?** A rule says what to do and can be checked. A concept explains why, and MUST NOT contain requirements of its own. If a concept needs one, write it as a `rule` and link to it.

A new part often needs several entries. For example, a servo mount could need a `data` row for the servo, an `interface` for the bolt pattern, and a `component` for the mount.

## 3. Names and IDs

- Files and folders: lowercase `kebab-case`, letters, digits, and hyphens only. Describe the item, not its version: `pitot-mount`, not `pitot-mount-v2-final`.
- The folder, main Markdown file, and exports MUST share the same name.
- IDs: `<PREFIX>-<AREA>-<NNN>`, for example `COMP-SRV-001`. Use the next free number after those in `INDEX.md` and in open pull requests. Never reuse or change an ID.

| Area | Covers | Area | Covers |
|---|---|---|---|
| `AERO` | Aerodynamics | `BAT` | Batteries and power |
| `WING` | Wings and wing joints | `PROP` | Motors and propulsion |
| `TAIL` | Tail surfaces | `AIR` | Pitot and air data |
| `FUS` | Fuselage | `AVI` | Avionics and wiring |
| `SPAR` | Spars and internal structure | `PRN` | Printing, general |
| `CTRL` | Control surfaces and linkages | `MM` | Multimaterial printing |
| `SRV` | Servos | `MAT` | Materials |
| `GEAR` | Landing gear | `HDW` | Fasteners and hardware |

To add an area, add it to this table in the same change.

**Left and right** MUST mean the pilot's left and right, facing forward, in text, drawings, names, and CAD. Never use them for the viewer's side or the side of the page. See `conventions/`.

## 4. Required files

### Components and interfaces

```text
components/<name>/
├── <name>.md            # Documentation
├── model.sc             # SolidCraft design, the master geometry
├── model.script.json    # Command script exported from model.sc
├── preview.png          # Dimensioned view, datum and axes shown
├── exports/
│   ├── <name>.step
│   ├── <name>.stl
│   └── <name>.3mf       # Multimaterial parts only
└── tests.md             # Print, load, and flight test records
```

| File | Component | Interface |
|---|---|---|
| `<name>.md` | Required | Required |
| `model.sc` | Required | Required if it defines 3D geometry |
| `model.script.json` | Required | Required if `model.sc` exists |
| `preview.png` | Required | Required |
| `exports/<name>.step` | Required | Required if `model.sc` exists |
| `exports/<name>.stl` | Required | Optional |
| `exports/<name>.3mf` | Required if multimaterial | Optional |
| `tests.md` | Optional | Optional |

Do not add other files unless the main Markdown file links to them and says what they are for.

### Other types

- `rule`, `concept`, `procedure`: one Markdown file. Put images beside it, named `<name>-<description>.png`.
- `example`: `<name>.md`, plus the CAD source and exports if geometry is included.
- `data`: one row in the category's CSV (section 6).

## 5. Required documentation

### 5.1 Header

Every Markdown entry MUST start with this header. Keep the field order. Use `[]` for an empty list.

```yaml
---
id: COMP-XXX-000
title: Short descriptive name
type: component            # rule | concept | component | interface | procedure | example
summary: One sentence saying what this is and when to use it.
tags: []
status: draft              # see section 8
applies_when: Aircraft scale, materials, process, and other limits on use
sources: []                # see section 7
related: []                # IDs only
updated: YYYY-MM-DD
evidence: []               # what the status rests on, see section 8
---
```

Add these fields by type:

```yaml
# component and interface
parameters:
  parameter_name: {default: TBD, unit: mm, description: What it controls}
interfaces: []             # INTF IDs this entry uses
cad: {tool: SolidCraft, version: TBD}   # version that last saved model.sc

# component only
print:
  process: FDM
  materials: []            # DATA IDs, one per material region
  nozzle: {value: TBD, unit: mm}
  layer_height: {value: TBD, unit: mm}
  orientation: Which face sits on the bed, and why
  supports: none           # none | required, with location
hardware: []               # DATA IDs and quantities

# rule only
strength: should           # must | should | consider
```

`strength` says how strongly a rule is recommended. None of the levels forbids a deviation:

| Strength | Meaning |
|---|---|
| `must` | Deviating is likely to cause a failure or an unsafe aircraft. Have a specific reason and test it. |
| `should` | Good default for most designs. Deviate when the design calls for it. |
| `consider` | Worth thinking about. Often depends on the design. |

Parameter names MUST match the user parameter names in `model.sc` exactly. Add `min` or `max` to a parameter only when there is a known limit, such as one set by the CAD model or a range that was tried. Leave them out otherwise, and never write `TBD` for them.

### 5.2 Body sections

If a sketch only illustrates an idea, say so in a caption beneath it and in the image, and state which features are not design recommendations.

Use these headings in this order. If a section does not apply, keep the heading and write `Not applicable:` with the reason.

**Component**

1. `## Purpose`: the problem it solves, and when not to use it.
2. `## Geometry`: key dimensions, datum, and clearances. Embed `preview.png`. For every fit, give both sizes, the total clearance, and its source.
3. `## Interfaces`: what it connects to, and how it is located and retained.
4. `## Known limits`: how the part is loaded, what has been tried, what failed, and what to watch for. Do not list untested limits.
5. `## Printing`: orientation, walls, infill, supports, and material boundaries.
6. `## Assembly`: order, hardware, adhesive, and tool access.
7. `## How to check`: pass or fail checks for a design that uses this part.
8. `## Open questions`: every `TBD`, and questions whose answer would change the geometry or the advice.

**Interface**

1. `## Purpose`
2. `## Mating geometry`: datum, dimensions, and tolerances for **both** sides, with the source of each clearance. This is the most important section.
3. `## Keep-out zones`: space that other parts must leave clear.
4. `## Known limits`: as for a component.
5. `## Compatibility`: which parts and versions fit.
6. `## How to check`
7. `## Open questions`

**Rule**

1. `## Rule`: one or two sentences, with numbers and units.
2. `## Why`: the physical or manufacturing reason.
3. `## Exceptions`
4. `## How to check`
5. `## Open questions`

A rule about a design principle, such as where one feature sits relative to another, MUST NOT include a manufacturing tolerance. Tolerances belong to components, interfaces, `conventions/`, or rules that are specifically about fit.

**Concept**

1. `## Summary`: the idea in two or three sentences.
2. `## How it works`: the explanation, with a sketch if position or shape matters.
3. `## Trade-offs`: what improves and what gets worse with each choice.
4. `## Related rules`: IDs of the rules that apply this concept.
5. `## Open questions`

**Procedure**

1. `## Goal`
2. `## Inputs`
3. `## Steps`: numbered, each linking the IDs it relies on.
4. `## Done when`
5. `## Open questions`

**Example**

1. `## Requirements`
2. `## Entries used`: IDs, and any deviations from them.
3. `## Design`
4. `## Results`: what was measured, including failures.
5. `## Lessons`
6. `## Open questions`

## 6. Data tables

Each category has one CSV in `data/`, for example `servos.csv`.

- Every table MUST include: `id, name, manufacturer, part_number, source, verified, updated`.
- `verified` is `datasheet`, `measured`, or `unverified`.
- Put units in column names: `body_length_mm`, `mass_g`, `stall_torque_nmm`.
- Leave unknown cells blank. Never estimate one.
- If a measurement differs from the datasheet, use the measurement and explain it in a `notes` column.

## 7. Sources

Give each source as one of these forms:

- `datasheet: <manufacturer, document, revision or URL>`
- `reference: <author, title, page or section>`
- `measured: <who, date, method>`
- `test: <path to tests.md and test number>`
- `calculated: <method, with inputs shown in the entry>`
- `experience: <who>` for a rule of thumb without test evidence

If sources support different values, say in the body which value each one supports. An AI model's general knowledge is not a source. Mark such values `TBD` and put the suggestion under Open questions.

## 8. Status

| Status | Requirement |
|---|---|
| `draft` | Complete layout. Values may still be `TBD`. |
| `reviewed` | A person has checked it. Every parameter has a default value. |
| `print-tested` | It has been printed and it works. `evidence` says on what basis. |
| `flight-tested` | It has been flown and it works. `evidence` says on what basis. |
| `deprecated` | Do not use. The first line of the body links the replacement. |

A tested status means **it has been done and it worked**, not that it works everywhere. Say why in `evidence`, one line per item. Any of these is enough:

- **An aircraft:** its name and what was done, such as printed, built, or flown. Flights by other people count. Say who flew it, or who reports it.
- **Established practice:** something the RC, aviation, or 3D printing community has used for a long time. A specific aircraft is not needed.
- **Geometry or physics:** the rule follows directly from it. Show the reasoning under `## Why`.

```yaml
evidence: ["Aircraft name: printed and flown"]
evidence: ["Established practice: used on RC aircraft for decades"]
evidence: ["Geometry: follows from the arc of the servo arm"]
```

- Components and interfaces need an aircraft or a test print, because their exact sizes and clearances matter.
- A design that exists only in CAD does not count as an aircraft.
- An AI model sets `reviewed` only when a person says they checked the entry.
- `tests.md` is optional. Add it when there is more worth recording.

Concepts use only `draft`, `reviewed`, and `deprecated`.

If a change affects fit, strength, or material, a person MUST decide whether the status still holds. Until then, return it to `draft`.

If you add a `tests.md` record, give what is known of: test number, date, person, parameter values, printer, material, settings, method, result, and photos if available.

## 9. CAD source

**SolidCraft** is the master CAD format.

| File | Role |
|---|---|
| `model.sc` | Master. All geometry changes are made here. |
| `model.script.json` | Readable build steps, for AI models and Git comparison. Never edit it by hand. |
| `exports/` | Finished shapes for other CAD tools and slicers. |

- Units are millimetres, grams, and degrees.
- Every dimension that a user may change MUST be a named user parameter. Do not type unexplained numbers into features.
- Defaults MUST match the documented defaults and produce a valid, closed solid with no timeline errors.
- Give sketches, features, and bodies descriptive names.
- For multimaterial parts, model each material as a separate named body in one shared coordinate system, and export 3MF.
- Place the origin at the part's functional datum, such as a mating face or hole centre, and describe it under Geometry.
- X points aft, Y points to the right wing, and Z points up, as defined in `conventions/`.
- After every change to `model.sc`, regenerate the script and all exports in the same change.
- The script can omit items such as appearances and some configurations. If it reports omissions that affect geometry, list them under Open questions.

**Without SolidCraft access:** do not write or edit `model.sc` or its script as text. Complete the documentation, list the missing CAD files under Open questions, and keep the entry at `draft`.

**Parts from Fusion or SolidWorks:** import a STEP file into SolidCraft and save it as `model.sc`. If the original feature history is lost, say so under Open questions. The native file may be kept beside it, linked from the main Markdown file.

## 10. Workflow for adding an entry

1. Search `INDEX.md` for overlap.
2. Choose the type and list every entry needed.
3. Ask the requester for missing critical facts. If they cannot be answered, use `TBD`.
4. Create `data` first, then `interface`, then `component`, then any concepts, rules, or procedures.
5. Copy the matching file from `templates/`, then fill in the header and all body sections.
6. If the type needs CAD, build `model.sc`, then generate the script, exports, and preview.
7. Add the new ID to `related` in each linked entry.
8. Leave `INDEX.md` out of the pull request. GitHub rebuilds it after every merge to `main`.
9. Complete the checklist below.
10. Report the files created, every `TBD`, and any rule you could not meet.

### Pull requests

- Every illustration, sketch, or preview that a pull request adds or changes MUST be shown in its description, so reviewers can see it without opening files.
- Give each image a short caption saying what it shows and which entry it belongs to.
- Either method is acceptable, as long as the image is included:
  - **Upload it** to the pull request description as a GitHub attachment.
  - **Embed it from the repository.** Link by commit, not by branch, so it still loads after the branch is deleted:

    ```text
    ![Short description](https://github.com/<owner>/<repo>/blob/<commit>/<path>.png?raw=true)
    ```

- If an image changes later in the same pull request, replace it in the description too.
- Read the saved description back to confirm the images are there. If your tools cannot include an image, add a plain link for now and ask a person to add the image before merging.

## 11. Checklist before finishing

Run `python tools/padrl.py check` and fix every error. GitHub also runs it on every pull request. A warning that `INDEX.md` is out of date is expected. The checker covers structure, not engineering, so confirm the other items by hand. Never claim a check you did not perform.

- [ ] Correct type, location, name, and unique ID
- [ ] All required files present, or missing CAD listed under Open questions
- [ ] Header complete, body headings present and in order
- [ ] Every value has a unit and a source. Any missing value needed to build the part is `TBD`
- [ ] Every `TBD` is listed under Open questions
- [ ] Every linked ID exists
- [ ] Left and right are the pilot's, and drawings state the view direction where the side matters
- [ ] Concepts contain no requirements

For entries with CAD:

- [ ] Parameters match between the Markdown and `model.sc`
- [ ] `model.sc` rebuilds without errors
- [ ] Script and exports match the current `model.sc`
- [ ] Preview shows the datum, axes, and key dimensions

For every entry:

- [ ] `INDEX.md` not changed
- [ ] A `status` above `draft` matches what a person said, and a tested status has an `evidence` line
- [ ] Pull request description shows every added or changed illustration

## 12. Tools

`tools/` holds scripts that carry out a design task. A tool is not an entry: it has no ID, header, or `status`, and it is not listed in `INDEX.md`.

**Using a tool**

- `tools/README.md` lists every tool. If one fits the task, read its instructions and run it, rather than repeating the work or reading its source.
- Pass on its warnings to the designer, and say which tool and settings you used.
- A tool's defaults are starting points, not recommended values. Entries in the library take precedence.
- If a tool refuses a part, report its reason. Do not edit the tool to force a result.

**Adding or changing a tool**

- Add one only if it carries out something the library describes. Link it from that entry, but keep the entry usable without the tool.
- Give it a folder, `tools/<name>/`, with a `README.md`, and add a row to `tools/README.md`. A larger tool can have its own repository instead. Then add only the row, with a link, and do not keep a copy of its files here.
- The `README.md` MUST say when to use the tool, how to run it, how to read its output, its limits, and what it has been tried on. Say plainly if nothing made with it has been printed.
- The script MUST list its dependencies, print a short report, exit with an error code when it fails, and never overwrite a file unless told to.
- It MUST NOT send files or data anywhere.
- Do not commit generated parts. Designs that belong to someone else need their permission.
- Tools in `tools/` use the MIT license in `tools/LICENSE`. A tool in its own repository states its own license.

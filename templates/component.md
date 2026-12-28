---
id: COMP-XXX-000
title: Short descriptive name
type: component
summary: One sentence saying what this is and when to use it.
tags: []
status: draft
applies_when: Aircraft scale, materials, process, and other limits on use
sources: []
related: []                # IDs only
updated: YYYY-MM-DD
evidence: []               # what a tested status rests on
parameters:
  parameter_name: {default: TBD, unit: mm, description: What it controls}
interfaces: []             # INTF IDs this entry uses
cad: {tool: SolidCraft, version: TBD}   # version that last saved model.sc
print:
  process: FDM
  materials: []            # DATA IDs, one per material region
  nozzle: {value: TBD, unit: mm}
  layer_height: {value: TBD, unit: mm}
  orientation: Which face sits on the bed, and why
  supports: none           # none | required, with location
hardware: []               # DATA IDs and quantities
---
## Purpose
The problem it solves, and when not to use it.

## Geometry
Key dimensions, datum, and clearances. For every fit, give both sizes, the total clearance, and its source.

![Dimensioned view](preview.png)

## Interfaces
What it connects to, and how it is located and retained.

## Known limits
How it is loaded, what has been tried, what failed, and what to watch for.

## Printing
Orientation, walls, infill, supports, and material boundaries.

## Assembly
Order, hardware, adhesive, and tool access.

## How to check
A pass or fail check.

## Open questions
- Every `TBD`, and questions whose answer would change the geometry or the advice, or "None".

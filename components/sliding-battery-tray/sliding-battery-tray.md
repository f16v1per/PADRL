---
id: COMP-BAT-001
title: Sliding battery tray with numbered stops
type: component
summary: Battery sled that slides in a railed tray and locks at numbered, evenly spaced stops, so the battery can be moved to adjust the balance and put back in the same place.
tags: [battery, tray, sled, rail, balance, center-of-gravity, adjustable, access]
status: draft
applies_when: FDM printed fuselages with a straight, flat space for the battery and an opening at one end to slide it out. The example values come from a 1.6 m four-motor aircraft with a 340 g battery.
sources: ["experience: PADRL maintainer, for asking for a battery on a sliding rail for easy access and balance adjustment, reached by taking the nose off", "measured: Claude (AI model), 2026-12-28, from the CAD model of the maintainer's 1.6 m B-17 design", "calculated: balance shift, travel, and clearances, inputs shown under Geometry"]
related: [RULE-AVI-001, RULE-GEAR-002, RULE-PRN-001, RULE-PRN-002]                # IDs only
updated: 2026-12-28
evidence: []               # not printed yet
parameters:
  deck_width: {default: 58, unit: mm, description: "Sled deck across its bottom edges, along Y"}
  deck_thickness: {default: 3.2, unit: mm, description: "Sled deck. Its sides slope in at 45 degrees"}
  deck_length: {default: 169, unit: mm, description: "Sled deck, along X"}
  deck_lead: {default: 5, unit: mm, description: "Deck ahead of the first and last notch"}
  fit_clearance: {default: 0.4, unit: mm, description: "Total clearance between the deck and the two rails, along Y"}
  rail_height: {default: 5, unit: mm, description: "Tray top to the top of the rails"}
  rail_outer_width: {default: 63, unit: mm, description: "Across the outside of both rails, along Y"}
  rail_length: {default: 173.5, unit: mm, description: "Rails, along X"}
  tray_width: {default: 76, unit: mm, description: "Tray, along Y"}
  tray_thickness: {default: 2.4, unit: mm, description: "Tray"}
  step: {default: 10, unit: mm, description: "Spacing of the stops"}
  stop_count: {default: 7, unit: count, description: "Number of stops. The engraved numbers do not follow it"}
  notch_width: {default: 3.5, unit: mm, description: "Notch for the lock screw tip, along X"}
  notch_depth: {default: 7.1, unit: mm, description: "Notch, in from the bottom edge of the deck, along Y"}
  lock_height: {default: 1.6, unit: mm, description: "Tray top to the lock screw axis"}
  lock_hole: {default: 3.4, unit: mm, description: "Clearance hole for the M3 lock screw"}
  insert_diameter: {default: 4, unit: mm, description: "Hole for the M3 heat-set insert"}
  insert_depth: {default: 5, unit: mm, description: "Insert hole, from the outer face of the lug"}
  lug_length: {default: 11, unit: mm, description: "Lock lug, along X"}
  lug_width: {default: 6, unit: mm, description: "Lock lug, along Y"}
  lug_height: {default: 5.2, unit: mm, description: "Tray top to the top of the lock lug"}
  front_stop_height: {default: 17, unit: mm, description: "Battery stop above the deck"}
  front_stop_width: {default: 38, unit: mm, description: "Battery stop, along Y"}
  front_stop_thickness: {default: 3.4, unit: mm, description: "Battery stop, along X"}
  battery_front: {default: -31.8, unit: mm, description: "Aft face of the battery stop, with the sled at stop 1"}
  strap_width: {default: 21, unit: mm, description: "Strap slots and grooves, along X"}
interfaces: []             # INTF IDs this entry uses
cad: {tool: SolidCraft, version: 0.75.0}   # version that last saved model.sc
print:
  process: FDM
  materials: []            # PETG-CF in the example, no DATA row yet
  nozzle: {value: TBD, unit: mm}
  layer_height: {value: TBD, unit: mm}
  orientation: Both parts flat on their undersides, so the rail and sled slopes are 45 degree overhangs
  supports: none           # expected from the shape, not yet sliced
hardware: []               # one M3 x 14 knurled thumb screw, one M3 heat-set insert, two battery straps, no DATA rows yet
---
## Purpose
Holds the battery so it can slide fore and aft to adjust the balance, then lock in place. The stops are numbered, so a setting that works can be written down and repeated, or changed when a different battery is used.

Do not use it to correct a badly balanced design. The range is small, as shown below. Do not use it where the battery cannot slide out of one end.

Sizes come from one design and are **examples, not recommendations**. An AI model chose them while drawing it. The maintainer asked for a battery on a sliding rail, for access and for balance adjustment.

## Geometry
![Dimensioned views of the tray, sled, and stops](preview.png)

*A, B, C, and D show `model.sc`. The lock screw and battery are drawn for reference.*

**Datum:** the lock screw axis, on the center plane, at the top face of the tray. X points aft, Y points to the pilot's right, and Z points up. The lock screw is on the pilot's left in this design. It can be mirrored.

**Bodies:** `Rail tray` and `Sled`, shown with the sled at stop 1, all the way forward.

**How it works:** the sled has sloped sides that sit under sloped rails, so it can slide but not lift out. A thumb screw goes through a lug and the rail, and its tip enters one of the notches along the sled's edge. To move the sled, back the screw out, slide to another stop, and tighten it again.

**Fits.** All are the design's own choices. None has been printed.

| Fit | One part | Other part | Total clearance |
|---|---|---|---|
| Sled between the rails, along Y | 58 mm | 58.4 mm | 0.4 mm |
| Sled under the rails, along Z | | | 0.2 mm (0.4 / 2, because the sides slope at 45°) |
| Lock screw tip in a notch, along X | 3.0 mm screw | 3.5 mm notch | 0.5 mm |
| Lock screw in its hole | 3.0 mm screw | 3.4 mm hole | 0.4 mm |

These are looser than the 0.2 mm default in [`conventions/`](../../conventions/README.md). The sled can move 0.5 mm fore and aft while locked.

**Difference from the source design:** the aircraft's rails slope at about 44°, and its clearance grows from about 0.4 mm at the bottom of the sled to 0.8 mm at the top. `model.sc` uses 45° and one constant clearance.

**Travel:** (`stop_count` − 1) × `step` = 6 × 10 = 60 mm. At stop 7, the sled is 0.7 mm short of the back stop.

### How far each stop moves the balance

`balance shift = battery movement × battery mass ÷ aircraft mass`

| Example | Value |
|---|---|
| Battery mass | 340 g |
| Aircraft mass, estimated | 2,910 g |
| Shift per stop | 10 × 340 ÷ 2,910 = 1.2 mm |
| Shift over the full travel | 60 × 340 ÷ 2,910 = 7.0 mm |
| Share of the 211 mm average chord | 7.0 ÷ 211 = 3.3% |

Use the total mass with the battery fitted. If the sled is heavy, add its mass to the battery's.

**What the CAD model does not adjust:** the lightening holes and the strap positions are plain numbers, and the engraved numbers stop at 7. Move them when changing the length, `step`, or `stop_count`.

## Interfaces
- **Battery:** held by two straps up to 21 mm wide. They pass through slots beside the battery and along grooves under the sled, so they do not drag on the tray. The front stop takes the load in a nose-over.
- **Airframe:** the model has no mounting holes. In the source design, the tray hooks into the wing box with two tongues at the back and is held by two M3 screws. Removing them lets the whole tray come out forward.
- **Access:** the lock screw must be reachable with the battery fitted. In the source design it is reached with the nose off.

## Known limits
**How it is loaded:** mostly fore and aft. In a hard stop the battery pushes on the front stop, and the sled pushes on the tip of the lock screw. The rails hold it down.

Nothing here has been printed, load tested, or flown. Likely failures are the front stop breaking off along its layers, the notch edge crushing under the screw tip, and the thumb screw working loose with vibration.

**Without the lock screw, the sled can slide out of the front.** Check it before every flight.

## Printing
Print both parts flat. The rail and sled slopes are 45°, and the strap grooves under the sled bridge about 21 mm. Neither part has been sliced.

The source design uses PETG-CF with 3 walls, and 40% infill for the tray and 30% for the sled.

| File | Contents |
|---|---|
| [`sliding-battery-tray.stl`](exports/sliding-battery-tray.stl) | Both parts in position, for reference |
| [`sliding-battery-tray-rails.stl`](exports/sliding-battery-tray-rails.stl) | The tray alone, for printing |
| [`sliding-battery-tray-sled.stl`](exports/sliding-battery-tray-sled.stl) | The sled alone, for printing |

## Assembly
1. Set the M3 heat-set insert into the lug from its outer face.
2. Slide the sled in from the front, with the notches on the lock screw's side.
3. Turn the thumb screw in until its tip enters a notch.
4. Thread the straps through the slots and grooves, and strap the battery against the front stop.
5. Balance the finished aircraft, and write down the stop number and battery used.

## How to check
1. The sled slides the full travel by hand without binding, and cannot be lifted out of the rails.
2. The screw tip enters every notch, and the sled does not move more than the notch clearance when pushed and pulled.
3. The battery cannot slide on the sled with the straps tight.
4. The target balance point is inside the range, with travel left in both directions.
5. The lock screw can be reached with the battery fitted.

**Pass:** all five are true.

## Open questions
- `TBD`: nozzle size and layer height.
- Does it print without supports? It has not been sliced.
- Is 0.4 mm the right clearance? No other value has been tried.
- Does the thumb screw stay tight, or does it need a locking nut or a spring?
- Should the front stop have a fillet at its base, as in RULE-PRN-001? The battery sits against that corner, so the fillet would need a matching gap.

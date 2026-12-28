# Conventions

**Status: draft.** These apply to every entry. Avoid changing them once geometry exists, because every part would need to change too.

## Units

| Quantity | Unit | Column suffix |
|---|---|---|
| Length | millimetre | `_mm` |
| Mass | gram | `_g` |
| Angle | degree | `_deg` |
| Force | newton | `_n` |
| Torque | newton-millimetre | `_nmm` |
| Temperature | degree Celsius | `_c` |

## Axes

This is a right-handed axis system, seen by a pilot sitting in the aircraft and facing forward:

- **X** points aft
- **Y** points to the pilot's right, toward the right wing
- **Z** points up

### Left and right

**Left and right always mean the pilot's left and right,** sitting in the aircraft and facing forward. They never mean the viewer's side or the side of the page. This applies to text, drawings, part names, file names, and CAD features. On an aircraft with no pilot on board, imagine one.

- The right wing is on the pilot's right. It has positive Y, and the left wing has negative Y.
- **Draw cross-sections looking forward if the two sides differ,** from behind the aircraft, so the pilot's right is also on the right of the page. In a view from the front, the sides swap: the aircraft's right wing appears on the left of the page.
- **In a view from below, the sides also swap** if forward is at the top of the page.
- State the view direction on any drawing where the side matters.
- **Symmetrical drawings need neither.** If both sides are the same, leave out left and right labels and the view direction. Call matching parts by one name, such as "Spar" on both sides.
- For directions on the page, use a labeled arrow, such as "Forward" or "Aft", or name the part. Do not write "forward is left".

## Datums

| Item | Origin |
|---|---|
| Whole aircraft | Nose tip, on the centerline (see below) |
| Wing | Leading edge of the root chord (see below) |
| Control surface | Hinge axis, at the inboard end of the surface (see below) |
| Component | Its functional datum, such as a mating face or hole centre |

### Airframe-specific parts

Wings, fuselages, tails, and other large airframe parts do not have to be interchangeable between aircraft. The designer decides.

- A part made for one aircraft may be modeled directly in that aircraft's coordinates. Record where the part's own origin sits, such as the wing's root leading edge.
- A part meant for reuse is modeled from its own origin and uses a documented interface.

### Aircraft origin

- **X = 0:** the forward-most point of the fuselage, not counting the propeller, spinner, or pitot probe. On a flying wing with no fuselage, use the leading edge at the centerline.
- **Y = 0:** the plane of symmetry between the aircraft's left and right sides.
- **Z = 0:** the fuselage reference line, a straight line parallel to the X axis through the origin.
- **The origin is fixed once a design starts.** If the nose is later lengthened or shortened, the origin stays where it was, and X positions ahead of it are negative.
- **Record the firewall as a named station** on powered aircraft, for example `firewall_x_mm`. Measure motor and cowl parts from it where that is clearer.

### Wing origin

- **X = 0:** the leading edge of the root chord.
- **Y = 0:** the root face, where the wing panel meets the fuselage. For a one-piece wing, use the centerline.
- **Z = 0:** the leading edge of the root chord.
- **Model the right wing.** Mirror it to make the left wing.
- **Incidence and dihedral are the designer's choice.** They can be built into the wing or applied when it is placed on the aircraft. State which in the documentation, with the angles, so they are never applied twice.
- **Axes stay parallel to the aircraft axes.** If incidence is built in, the root chord line is tilted relative to X.
- **Record the main spar as a named position** at the root, for example `spar_root_x_mm`.

### Control surface origin

- **Origin:** on the hinge axis, at the inboard end of the surface. For a vertical surface such as a rudder, use the lower end.
- **Measure from the hinge axis:** deflection angles, horn positions, and clearances.
- **Model the surface at neutral.** Record trim or reflex as an angle from neutral.
- **Deflection sign:** trailing edge down is positive. For a rudder, trailing edge to the pilot's left is positive.
- **Control horn position** is measured from the hinge axis, perpendicular to the local chord line at the horn. Do not use the skin as the reference, because it slopes toward the trailing edge.

## Reference lines

| Term | Definition |
|---|---|
| Chord line | Straight line from the leading edge to the trailing edge |
| Hinge axis | The line the surface actually rotates about, not the hinge gap |
| Local chord line | The chord line of the airfoil section at the spanwise position being measured |
| Neutral | The position where a control surface continues the airfoil's original shape, with no deflection |

## Clearances and tolerances

**Default: 0.2 mm.** If a part does not define a clearance or tolerance, use 0.2 mm. This applies to parts and interfaces, not to rules about design principles. This gives a fit that moves without being sloppy, and suits simple hinges and 3D printed threads.

- **As a clearance,** it is the **total** difference in size between the two parts, not the gap on each side. A 20.0 mm cylinder gets a 20.2 mm hole, which leaves 0.1 mm per side when centered. The same applies to slots: a 20.0 mm wide tab gets a 20.2 mm wide slot.
- **Add it once.** Put the clearance in the hole or slot, and keep the pin or tab at its nominal size.
- **As a position tolerance,** it is the most a feature may be from its specified position.
- **All clearances in this library are total.** If a source gives a per-side value, double it before recording it.

| Fit | Total clearance | Basis |
|---|---|---|
| Moving, and any fit not specified | 0.2 mm | experience: PADRL maintainer |
| Press | No default. Specify it on the part. | |
| Loose | No default. Specify it on the part. | |

A value given on a part, interface, or rule always overrides this default.

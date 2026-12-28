# Index

Rebuilt automatically after every merge to `main`. Do not edit by hand.

## Rules

| ID | Title | Summary | Tags | Status |
|---|---|---|---|---|
| RULE-AVI-001 | [Provide access to the flight controller](rules/avionics/access-to-flight-controller.md) | Design a way to install, reach, and remove the flight controller without taking the airframe apart. | flight-controller, autopilot, hatch, tray, access | draft |
| RULE-AVI-002 | [Provide a blank for optional equipment](rules/avionics/blank-for-optional-equipment.md) | Give every opening for optional equipment a flush blank, so the aircraft can fly without the equipment. | gps, pocket, plug, blank, modular, optional-equipment | draft |
| RULE-AVI-003 | [Keep motor wires walled off from carbon](rules/avionics/wall-off-motor-wires-from-carbon.md) | Run motor and battery wires in their own duct, with a printed wall between them and any carbon tube, rod, or sheet, because carbon conducts and can wear through the insulation. | wiring, motor-wires, phase-wires, carbon-tube, spar, short-circuit, fire, chafing, duct | draft |
| RULE-CTRL-001 | [Align the control horn hole with the hinge axis](rules/control-surfaces/control-horn-hole-position.md) | Place the pushrod hole directly above or below the hinge axis, perpendicular to the local chord line. | control-horn, pushrod, hinge, linkage, control-surface | print-tested |
| RULE-CTRL-002 | [Set the servo shaft parallel to the hinge axis](rules/control-surfaces/servo-axis-parallel-to-hinge.md) | Turn the servo so its output shaft is parallel to the hinge axis and its arm swings in the same plane as the control horn. | servo, pushrod, hinge, linkage, control-surface | flight-tested |
| RULE-CTRL-003 | [Leave room for an adjustable pushrod](rules/control-surfaces/pushrod-length-for-adjustment.md) | Place the servo so the arm and horn holes are at least 50 mm apart when the pushrod is a threaded rod with a clevis at each end. | servo, pushrod, clevis, linkage, control-surface | flight-tested |
| RULE-CTRL-004 | [Place the servo so the critical load pulls the pushrod](rules/control-surfaces/servo-pulls-under-critical-load.md) | When one direction of control matters most, place the servo so moving the surface that way pulls on the pushrod. | servo, pushrod, tension, canard, control-surface | flight-tested |
| RULE-CTRL-005 | [Anchor the control horn through the surface](rules/control-surfaces/anchor-horn-through-surface.md) | Attach a control horn through the full thickness of the control surface instead of to one skin. | control-horn, control-surface, backing-plate, attachment, linkage | print-tested |
| RULE-CTRL-006 | [Center the control horn along the surface](rules/control-surfaces/center-horn-on-surface.md) | Place the control horn near the middle of a control surface's span, especially on highly loaded surfaces such as flaps, so the surface twists less. | control-horn, control-surface, flap, aileron, twist, stiffness | print-tested |
| RULE-CTRL-007 | [Keep pushrods clear through their full travel](rules/control-surfaces/pushrod-clearance.md) | Make sure a pushrod and its clevises cannot touch the airframe anywhere in their travel, by removing skin under them if needed. | pushrod, clevis, servo, binding, clearance, skin, linkage | flight-tested |
| RULE-CTRL-008 | [Use a ball link when the linkage is not square to the hinge](rules/control-surfaces/ball-links-for-angled-linkages.md) | Connect the pushrod with a ball link instead of a clevis at any end where the linkage is not perpendicular to the hinge axis or the servo shaft. | ball-link, clevis, pushrod, control-horn, hinge, swept-hinge, linkage | print-tested |
| RULE-CTRL-009 | [Add glue holes over hinge pockets](rules/control-surfaces/glue-holes-over-hinge-pockets.md) | Put a small hole in the skin over each glued hinge, away from the hinge line, so glue reaches the hinge without stiffening the part that bends. | hinge, tpu, ca-glue, glue-hole, control-surface, assembly | flight-tested |
| RULE-CTRL-010 | [Keep an even gap between the control surface and the wing](rules/control-surfaces/control-surface-skin-gap.md) | Curve the wing's trailing edge around the round nose of a control surface, with an even gap of about 0.5 mm to 0.6 mm. | control-surface, elevon, aileron, hinge, gap, cove, tolerance, clearance | print-tested |
| RULE-FUS-001 | [Keep bulkheads thin and thicken them only locally](rules/structure/thin-bulkheads-local-blocks.md) | Make bulkheads thin, and add a small block only where a screw or other point load needs material. | bulkhead, fuselage, weight, screw-block | reviewed |
| RULE-GEAR-001 | [Point the main wheels straight ahead](rules/landing-gear/main-wheels-straight-ahead.md) | Mount the main landing gear so that both wheels roll straight ahead with the gear down. | landing-gear, main-wheels, toe, alignment | reviewed |
| RULE-GEAR-002 | [Make parts that may be damaged or redesigned bolt on](rules/landing-gear/bolt-on-replaceable-parts.md) | Attach landing gear and similar parts with screws and a shared pattern so they can be replaced without rebuilding the airframe. | landing-gear, skid, bolt-on, replaceable, repair, modular | draft |
| RULE-GEAR-003 | [Mount the main gear close to the main spar](rules/landing-gear/gear-near-main-spar.md) | Place wing-mounted main gear as close to the main spar as balance allows, and tie its mount directly to the spar with ribs. | landing-gear, retract, main-spar, rib, load-path, center-of-gravity, rotation | reviewed |
| RULE-HDW-001 | [Install bolts with the head on top](rules/hardware/bolt-heads-on-top.md) | Put the bolt head above and the nut below, so the bolt stays in place if the nut comes off. | bolt, nut, fastener, safety, wing-bolt | flight-tested |
| RULE-MM-001 | [Fillet the internal corners of I-beams](rules/multimaterial/i-beam-fillet.md) | Round the internal corners between an I-beam's web and flanges, with a radius of 10% to 35% of the smaller of its flange width and height. | i-beam, fillet, stress-concentration, spar, web, flange | reviewed |
| RULE-MM-002 | [Give the frame enough joining area with the skin](rules/multimaterial/bond-frame-to-skin.md) | Where an internal frame supports a skin of another material, add ribs or wide feet so they join over enough area. | multimaterial, skin, frame, rib, bonding, interlock | reviewed |
| RULE-PRN-001 | [Fillet stressed internal corners](rules/printing/fillet-stressed-corners.md) | Round internal corners on loaded printed parts with a 1 mm to 3 mm fillet to help prevent cracks. | fillet, stress-concentration, crack, corner | reviewed |
| RULE-PRN-002 | [Chamfer the edges of sliding fits](rules/printing/chamfer-sliding-fits.md) | Chamfer the corners of keys, tongues, and sockets by 0.5 mm so they slide together without catching. | chamfer, fit, key, socket, tolerance | reviewed |
| RULE-PRN-003 | [Use fine bores to add walls inside clamped areas](rules/printing/bores-to-add-walls.md) | Cut a grid of fine bores through a lightly filled part where it is clamped or loaded, so the slicer prints extra walls there. | slicer, walls, infill, reinforcement, compression, control-horn, control-surface | reviewed |
| RULE-PRN-004 | [Slope the corner where a wide layer steps to a narrow one](rules/printing/slope-layer-steps.md) | Add a chamfer or fillet where the printed shape jumps from a wide layer to a narrow one, to strengthen the bond between layers. | layer-adhesion, z-strength, chamfer, fillet, print-orientation, control-horn, wing-box | print-tested |
| RULE-PRN-005 | [Skeletonize lightly loaded walls with a diamond lattice](rules/printing/diamond-lattice-in-light-walls.md) | Save weight in lightly loaded walls by cutting rounded diamond openings between the loaded areas, so the bars that remain brace the wall and print without supports. | skeletonize, lightening-holes, lattice, weight, supports, overhang | draft |
| RULE-PROP-001 | [Close the gaps between the duct and the fan](rules/propulsion/close-edf-duct-gaps.md) | Make the intake duct, fan, and exhaust duct one continuous air passage with no open gaps. | edf, duct, fan, intake, exhaust | reviewed |
| RULE-PROP-002 | [Mount the ESC near the motor when its phase wires are short](rules/propulsion/esc-near-motor-short-phase-wires.md) | Put the speed controller next to the motor when the motor and ESC have short phase wires and the battery wires are long. | esc, 4-in-1-esc, motor, wiring, phase-wires, cooling, pod | reviewed |
| RULE-PROP-003 | [Give cooling air an exit larger than its inlet](rules/propulsion/cooling-air-exit.md) | Cool the ESC with its own air inlet, and give that air an exit larger than the inlet so pressure cannot build up inside the aircraft. | esc, cooling, naca-duct, inlet, exit, pressure, hatch | flight-tested |
| RULE-PROP-004 | [Stiffen thin duct walls with stringers](rules/propulsion/duct-stringers.md) | Add stringers along the outside of a thin air duct, some tied to the fuselage skin, so suction does not deform the duct. | edf, duct, intake, stringer, stiffener, suction | reviewed |
| RULE-PROP-005 | [Keep the EDF tail pipe short](rules/propulsion/short-exhaust-duct.md) | Keep the exhaust duct behind an electric ducted fan as short as the design allows, because air rubbing on its walls costs thrust. | edf, exhaust, tail-pipe, thrust-tube, friction, thrust | draft |
| RULE-SPAR-001 | [Run the center spar through the fuselage](rules/structure/continuous-center-spar.md) | Use one unbroken spar across the fuselage instead of two spars that stop at a center block. | spar, wing-box, center-section, carbon-tube | reviewed |
| RULE-SPAR-002 | [Tie the wing box into the fuselage structure](rules/structure/tie-wing-box-to-fuselage.md) | Connect the wing attachment box directly to the fuselage's main internal members, not only to its skin. | wing-box, longeron, keel, load-path, fuselage | reviewed |
| RULE-SRV-001 | [Size the servo bay for a class of servos](rules/servos/size-servo-bay-for-a-class.md) | Leave spare room around the servo so builders can fit different servos of the same size class, route the wire from either side, and glue it in if they choose. | servo, servo-bay, mounting, wiring, glue, compatibility | print-tested |
| RULE-WING-001 | [Spread wing bolts fore and aft](rules/structure/wing-bolts-fore-and-aft.md) | Hold each removable wing with one bolt near the front spar and one near the rear, not side by side. | wing, bolt, removable-wing, wing-root | reviewed |
| RULE-WING-002 | [Run a small closed channel along the leading edge](rules/structure/leading-edge-channel.md) | Add a small hollow channel just behind the leading edge, so the slicer prints a second closed wall there for very little weight. | wing, leading-edge, slicer, walls, stiffness, layer-adhesion, led, lighting | flight-tested |

## Concepts

| ID | Title | Summary | Tags | Status |
|---|---|---|---|---|
| CONC-PROP-001 | [Comparing EDF duct areas](concepts/edf-duct-areas.md) | How to compare the intake, duct, and nozzle areas of an EDF aircraft with the open area of its fan. | edf, duct, intake, nozzle, fan-area | draft |
| CONC-WING-001 | [Vase-mode wings](concepts/vase-mode-wings.md) | How a wing's skin, ribs, and spar tubes can be printed as one unbroken line per layer, and what that gains and costs. | wing, vase-mode, spiral, single-wall, lw-pla, rib, slit, slicer, weight | draft |

## Components

| ID | Title | Summary | Tags | Status |
|---|---|---|---|---|
| COMP-AIR-001 | [Parametric pitot mount](components/pitot-mount/pitot-mount.md) | Two-piece mast that holds a 3DR pitot tube, with adjustable height, sweep, tilt, and skin curvature around a fixed barb pocket. | pitot, airspeed, air-data, 3dr, mast, standoff, parametric | draft |
| COMP-AVI-001 | [Recessed GPS pocket with a flush blank](components/recessed-gps-pocket/recessed-gps-pocket.md) | Round pocket that sets a puck-shaped GPS into the top skin, with a matching blank that fills the pocket when no GPS is fitted. | gps, avionics, pocket, blank, fuselage, optional-equipment | draft |
| COMP-BAT-001 | [Sliding battery tray with numbered stops](components/sliding-battery-tray/sliding-battery-tray.md) | Battery sled that slides in a railed tray and locks at numbered, evenly spaced stops, so the battery can be moved to adjust the balance and put back in the same place. | battery, tray, sled, rail, balance, center-of-gravity, adjustable, access | draft |
| COMP-CTRL-001 | [TPU sheet hinge](components/tpu-hinge/tpu-hinge.md) | Flat eight-sided TPU hinge that is glued into matching pockets in a wing and its control surface. | hinge, tpu, control-surface, aileron, ca-glue | flight-tested |
| COMP-SPAR-001 | [Multimaterial I-beam](components/multimaterial-i-beam/multimaterial-i-beam.md) | Adjustable I-beam in one material with a skin strip in a second material on each flange, for use as example spar geometry. | i-beam, spar, fillet, multimaterial, parametric | draft |
| COMP-SRV-001 | [Servo tube across the fuselage](components/cross-body-servo-tube/cross-body-servo-tube.md) | Rectangular tube that runs across a thin-skinned fuselage and holds two servos back to back, so their loads go into a stiff part instead of the skin. | servo, tail, elevator, rudder, fuselage, mounting, thin-skin, load-path | draft |
| COMP-WING-001 | [Spar clamp wing lock](components/spar-clamp-wing-lock/spar-clamp-wing-lock.md) | Split clamp in the wing root that grips the spar with one M3 screw, so the wing stays on and can still be removed. | wing, wing-joint, spar, clamp, removable, split-clamp | flight-tested |

## Interfaces

| ID | Title | Summary | Tags | Status |
|---|---|---|---|---|
| INTF-CTRL-001 | [Indexing tongue and socket for split control surfaces](interfaces/indexing-tongue-and-socket/indexing-tongue-and-socket.md) | Small tapered tongue and socket that line up two halves of a control surface and help carry load across the glued joint. | control-surface, aileron, joint, tongue, socket, alignment, ca-glue | flight-tested |
| INTF-CTRL-002 | [Carbon rod hinge for control surfaces](interfaces/carbon-rod-hinge/carbon-rod-hinge.md) | Full-length hinge where a 3 mm carbon rod runs through the round nose of a control surface and three supports in the wing. | hinge, carbon-rod, control-surface, elevon, aileron, cove, removable | print-tested |
| INTF-FUS-001 | [Sliding canopy rails](interfaces/sliding-canopy-rail/sliding-canopy-rail.md) | Removable canopy that slides aft onto two undercut rails on the fuselage, stops against a sloped face, and is held by a tight fit, with optional magnets at the front. | canopy, hatch, fuselage, rail, slide, undercut, magnet, access, removable | print-tested |
| INTF-WING-001 | [Wing key and socket joint](interfaces/wing-key-and-socket/wing-key-and-socket.md) | Removable wing joint with one wing tube and two rectangular keys that slide into fuselage sockets, each held by one vertical bolt. | wing, wing-joint, key, socket, wing-tube, removable | draft |
| INTF-WING-002 | [Telescoping wing spar joint](interfaces/telescoping-wing-spar/telescoping-wing-spar.md) | Removable outer wing joint where a smaller spar slides inside the center spar, two pins stop twist, and one screw stops the wing sliding off. | wing, wing-joint, spar, carbon-tube, removable, transport | draft |

## Procedures

| ID | Title | Summary | Tags | Status |
|---|---|---|---|---|
| PROC-WING-001 | [Design a vase-mode wing panel](procedures/design-vase-mode-wing.md) | Steps to model a straight wing panel whose skin, ribs, and spar tubes print as one unbroken line per layer. | wing, vase-mode, spiral, single-wall, lw-pla, rib, slit, slicer, gap-closing | draft |

## Examples

| ID | Title | Summary | Tags | Status |
|---|---|---|---|---|
| EXMP-AIR-001 | [3DR pitot tube and example standoff](examples/3dr-pitot-standoff/3dr-pitot-standoff.md) | Reference geometry of the 3DR pitot tube and a two-piece standoff that holds it, for designing or checking a pitot mount. | pitot, airspeed, air-data, 3dr, standoff, reference-geometry | draft |
| EXMP-SRV-001 | [EMAX ES08MA II servo](examples/emax-es08ma-ii-servo/emax-es08ma-ii-servo.md) | Reference geometry of the EMAX ES08MA II servo, for designing or checking a servo bay, mount, or linkage. | servo, emax, es08ma-ii, reference-geometry, mounting | draft |

## Data

| ID | Name | Table | Verified |
|---|---|---|---|
| DATA-AIR-001 | 3DR pitot tube | [air-data.csv](data/air-data.csv) | unverified |
| DATA-SRV-001 | ES08MA II servo | [servos.csv](data/servos.csv) | datasheet |

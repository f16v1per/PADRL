---
id: RULE-PROP-005
title: Keep the EDF tail pipe short
type: rule
summary: Keep the exhaust duct behind an electric ducted fan as short as the design allows, because air rubbing on its walls costs thrust.
tags: [edf, exhaust, tail-pipe, thrust-tube, friction, thrust]
status: draft
applies_when: Aircraft with an electric ducted fan that exhausts through a duct
sources: ["experience: PADRL maintainer", "reference: Richard Dierking, EDF Rocketry thread, The Rocketry Forum, page 2, https://www.rocketryforum.com/threads/edf-rocketry.168878/page-2", "reference: Vu et al., Aerodynamic Characteristics of Ducted Propulsion Fan Using Secondary Air Intake, Eng 7(6) 295, 2026, section 1", "reference: Flite Test, EDF Thrust Tubes, https://www.flitetest.com/articles/edf-thrust-tubes-flite-tip", "measured: Claude (AI model), 2026-12-27, from the CAD model of the maintainer's 80 mm EDF jet design", "calculated: Darcy-Weisbach wall friction, inputs shown under Why"]
related: [CONC-PROP-001, RULE-PROP-001, RULE-PROP-004]                # IDs only
updated: 2026-12-27
strength: should
---
## Rule
Keep the exhaust duct behind an electric ducted fan (EDF) as short as the design allows. Make it long enough to clear the motor and its cone, and to narrow smoothly to the nozzle, but no longer without a reason.

![Short and long tail pipes beside a chart of estimated thrust loss against pipe length](short-exhaust-duct-length-and-loss.png)

*Illustration only. The pipe shapes are simplified, and their lengths are not design recommendations. The chart is a calculation, not a measurement.*

## Why
Air leaving the fan is moving at its fastest, and it rubs on the duct wall all the way to the nozzle. A longer pipe has more wall, so more of the fan's power goes into friction instead of thrust.

**Estimated loss.** For a straight, smooth-flowing pipe at constant fan power:

| Pipe length | Smooth wall | Rougher wall |
|---|---|---|
| 1 fan diameter | 0.9% | 1.4% |
| 2 fan diameters | 1.8% | 2.7% |
| 4 fan diameters | 3.5% | 5.3% |

- `thrust kept = (1 + f × L/D)^(−2/3)`, where `L/D` is the length in fan diameters.
- Friction factor `f`: 0.0136 for a smooth wall and 0.0214 for a rougher wall, from the Haaland formula.
- Inputs: 80 mm EDF, 2.9 kg of thrust (seller's figure), 3,907 mm² nozzle, which gives an air speed of about 77 m/s. The rougher wall assumes 0.1 mm bumps. That roughness is an assumption, not a measurement of a print.
- Bends, steps, swirl, and sudden changes of shape are not included. They add to the loss.

**What others report:**

| Source | What it supports |
|---|---|
| Rocketry Forum bench test, 70 mm EDF | A 1 inch exhaust averaged 1,460 g and a 1.5 inch exhaust averaged 1,433 g, about 2% less. Readings in each test varied by far more than that, so this is weak evidence. |
| Vu et al., 2026 | Says that a duct that is too long loses pressure to surface friction. It gives no figure for tail pipes. |
| Flite Test | **Disagrees:** suggests a tube about 4 fan diameters long, as a rule of thumb. The article gives no length test. |

Example: the tail pipe of the maintainer's 80 mm EDF jet is about 124 mm long, or 1.5 fan diameters. This is one design's value, not a recommendation. By the formula above, it loses about 1.4% to 2.1%. The design has not been printed, load tested, or flown.

## Exceptions
**Balance and shape.** The fan may need to sit forward for balance, or the airframe may be long behind it. Accept the longer pipe, and keep it straight, smooth, and free of steps.

**A longer intake instead.** Moving the fan back shortens the tail pipe but lengthens the intake, which also has friction. Compare the whole duct, not only the tail pipe.

**Removing the pipe entirely.** This rule does not say that no pipe is best. The pipe also guides the air around the motor and sets the nozzle size.

## How to check
1. Measure from the back of the fan to the nozzle, and divide by the fan diameter.
2. Find what sets that length: the motor cone, the taper, balance, or the airframe's shape.
3. **Pass:** the pipe is no longer than one of these needs, and any extra length has a documented reason.
4. To measure the real cost, run the fan at the same battery voltage with the short and long pipes, and compare thrust and power.

## Open questions
- `TBD`: a recommended largest length in fan diameters. The sources disagree, and no controlled test across several lengths was found.
- The Rocketry Forum figures were read from a search excerpt because the page would not open. A person should confirm them.
- What is the real roughness of a printed duct wall, and how much does smoothing it help?
- How short can the pipe be before the air no longer closes smoothly behind the motor?

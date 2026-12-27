# DA-01 — Rev3 Preliminary Model Review

**Status:** PROPOSED — visual review only; independent review and owner disposition pending.  
**HOLD:** Mechanical HOLD D-003 remains active.  
**Source:** User-supplied *Amar Updates Engineering Rev3 CAD Images*, slide 17, dated 13 Dec 2026.  
**Evidence boundary:** The slide labels the image preliminary draft geometry and not for manufacture. No native model, source revision, datum definition, pose, measurement procedure, or reproducible envelope export was supplied. Reported model values below are unverified; this review does not accept CAD or establish design conformance.

## Reported envelope and target comparison

| Item | Value | Classification and limitation |
|---|---:|---|
| Model envelope (X × Y × Z) | 911 × 250 × 387 mm | Deck-reported model output; not independently regenerated |
| Concept base target | 300 × 250 mm | `CONCEPT_TARGET` in [`README.md`](../README.md); not a released interface |
| Concept height target | 400 mm | `CONCEPT_TARGET` in [`README.md`](../README.md) |
| Reach target | 350 mm per arm; 700 mm total span | `CONCEPT_TARGET` in [`README.md`](../README.md); pose and datum remain unresolved |
| Conditional X-span delta | +211 mm | Arithmetic: 911 − 700; comparison is conditional on X being the same arm-to-arm span and on a common pose/datum |
| Conditional height delta | −13 mm | Arithmetic: 387 − 400; comparison is conditional on matching envelope definitions |

The reported span does not resolve the existing reach/span/pose ambiguity. The 350 mm per-arm reach, 700 mm total reach, and 700 mm arm-to-arm width cannot be assessed against the model without agreed shoulder origins, end-effector point, pose, and measurement convention. The base depth displayed as 250 mm matches the concept target numerically but is not evidence of interface fit.

**Arithmetic evidence:** The +211 mm and −13 mm deltas are simple calculations from deck-reported inputs (evidence type C); they are not independent measurements or conformance results.

## Electrical and PCB boundary

The supplied review deck contains no PCB layout, schematic, pinout, electrical load schedule, harness drawing, or board-mechanical interface definition. The concept's 24 V and 5 V / 12 V indications remain concept targets in [`INTERFACES.md`](../INTERFACES.md); this review does not select rails, connectors, wire sizes, protection, or board dimensions. Electrical packaging, thermal behavior, grounding, isolation, and service access therefore remain unverified.

## Blocked inputs

- Native model and source revision: **BLOCKED** — not supplied with the review deck.
- Electrical/PCB interface data: **BLOCKED** — no versioned schematic, layout, load schedule, or harness definition was supplied.
- Any robot-level CAD release or detailed design: **BLOCKED** — D-003 remains active.

## Required follow-up

1. Obtain the native model and immutable source revision, then reproduce its envelope with units, coordinate frame, pose, and measurement method recorded.
2. Resolve the concept's reach, total-span, and tabletop-support datums before comparing model dimensions to targets.
3. Obtain versioned compute, actuator, driver, power, and harness interface data from their owners before checking clearances or packaging.
4. Keep all CAD release, board design, BOM, procurement, fabrication, and physical work blocked unless the program owner records the required decision.

**Disposition:** NOT_REVIEWED. This paper note records questions only; it does not release D-003, select a design, or claim validated engineering, simulation, bench, or physical evidence.

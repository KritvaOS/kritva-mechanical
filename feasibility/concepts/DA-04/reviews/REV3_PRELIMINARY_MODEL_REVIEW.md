# DA-04 — Rev3 Preliminary Model Review

**Status:** PROPOSED — visual review only; independent review and owner disposition pending.  
**HOLD:** Mechanical HOLD D-003 remains active.  
**Source:** User-supplied *Amar Updates Engineering Rev3 CAD Images*, slide 19, dated 13 Dec 2026.  
**Evidence boundary:** The slide labels the image preliminary draft geometry and not for manufacture. No native model, source revision, datum definition, pose, measurement procedure, or reproducible envelope export was supplied. Reported model values below are unverified; this review does not accept CAD or establish design conformance.

## Reported envelope and target comparison

| Item | Value | Classification and limitation |
|---|---:|---|
| Model envelope (X × Y × Z) | 1,588 × 610 × 1,165 mm | Deck-reported model output; not independently regenerated |
| Concept base target | 500 × 600 mm | `CONCEPT_TARGET` in [`README.md`](../README.md); W × L, not an overall robot envelope |
| Concept overall width target | 1,200 mm | `CONCEPT_TARGET` in [`README.md`](../README.md); datum and pose remain unresolved |
| Concept height target | 1,200 mm | `CONCEPT_TARGET` in [`README.md`](../README.md); overall robot envelope |
| Arm reach target | 450 mm per arm | `CONCEPT_TARGET` in [`README.md`](../README.md); shoulder datum and pose remain unresolved |
| Conditional X-width delta | +388 mm | Arithmetic: 1,588 − 1,200; conditional on X matching the concept's arm-to-arm overall-width convention |
| Conditional height delta | −35 mm | Arithmetic: 1,165 − 1,200; conditional on matching the concept's overall-height convention |

The displayed model width and the 450 mm per-arm reach do not share an established shoulder datum or pose. The base target is not interchangeable with the full robot envelope. The deck's numbers identify review questions; they do not establish that the model is over-width or under-height until the concept and model use the same coordinate frame and measurement definition.

**Arithmetic evidence:** The +388 mm and −35 mm deltas are simple calculations from deck-reported inputs (evidence type C); they are not independent measurements or conformance results.

## Electrical and PCB boundary

The supplied review deck contains no PCB layout, schematic, pinout, electrical load schedule, harness drawing, or board-mechanical interface definition. [`INTERFACES.md`](../INTERFACES.md) describes conceptual torso and mobile-base reservations only. Power distribution, battery, protection, controller selection, moving torso-to-base harness, connectors, thermal behavior, and service access remain unresolved; this review does not define an electrical design.

## Blocked inputs

- Native model and source revision: **BLOCKED** — not supplied with the review deck.
- Electrical/PCB interface data: **BLOCKED** — no versioned schematic, layout, load schedule, or harness definition was supplied.
- Any robot-level CAD release or detailed design: **BLOCKED** — D-003 remains active.

## Required follow-up

1. Obtain the native model and immutable source revision, then reproduce its envelope with units, coordinate frame, arm pose, wheel/base contact plane, and measurement method recorded.
2. Establish shoulder origins, reach endpoints, and the overall-width datum before interpreting the reported +388 mm difference.
3. Confirm the height datum and whether optional head or sensor features are included in both the target and model.
4. Obtain versioned drive, actuator, compute, power, controller, and moving-harness interface data from their owners before evaluating packaging or mobility clearances.
5. Keep CAD release, board design, BOM, procurement, fabrication, and physical work blocked unless the program owner records the required decision.

**Disposition:** NOT_REVIEWED. This paper note records questions only; it does not release D-003, select a design, or claim validated engineering, simulation, bench, or physical evidence.

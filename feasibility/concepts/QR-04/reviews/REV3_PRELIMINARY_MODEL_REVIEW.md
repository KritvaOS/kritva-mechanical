# QR-04 — Rev3 Preliminary Model Review

**Status:** PROPOSED — visual review only; independent review and owner disposition pending.  
**HOLD:** Mechanical HOLD D-003 remains active.  
**Source:** User-supplied *Amar Updates Engineering Rev3 CAD Images*, slide 20, dated 13 Dec 2026.  
**Evidence boundary:** The slide labels the image preliminary draft geometry and not for manufacture. No native model, source revision, datum definition, pose, measurement procedure, or reproducible envelope export was supplied. Reported model values below are unverified; this review does not accept CAD or establish design conformance.

## Reported envelope and target comparison

| Item | Value | Classification and limitation |
|---|---:|---|
| Model envelope (X × Y × Z) | 512 × 617 × 801 mm | Deck-reported model output; not independently regenerated |
| Concept body target (L × W × H) | 450 × 280 × 320 mm | `CONCEPT_TARGET` in [`README.md`](../README.md); not a released interface |
| Concept leg-envelope target (L × W) | 620 × 520 mm | `CONCEPT_TARGET` in [`README.md`](../README.md); no source Z target |
| Conditional axis-mapped horizontal comparison | 617 × 512 mm vs 620 × 520 mm | Arithmetic gives −3 mm and −8 mm if the axes are mapped to the concept's length and width; not a conformance result |
| Vertical envelope | 801 mm | Model output only; no corresponding concept target is stated |

The reported envelope includes the legs, while the 450 × 280 × 320 mm concept values describe the body. These must not be compared as if they were the same geometry. The horizontal leg-envelope values appear close after an axis mapping, but the supplied image does not establish model orientation, stance, foot-contact points, or measurement datums. The 801 mm vertical output has no stated concept target.

**Arithmetic evidence:** The −3 mm and −8 mm mapped horizontal deltas are simple calculations from deck-reported inputs (evidence type C); they are not independent measurements or conformance results.

## Electrical and PCB boundary

The supplied review deck contains no PCB layout, schematic, pinout, electrical load schedule, harness drawing, or board-mechanical interface definition. [`INTERFACES.md`](../INTERFACES.md) records only concept-level power and sensor provisions; battery properties, protection, motor-driver selection, cable fatigue, connectors, and thermal limits remain TBD. This review does not infer a board layout or wiring design.

## Blocked inputs

- Native model and source revision: **BLOCKED** — not supplied with the review deck.
- Electrical/PCB interface data: **BLOCKED** — no versioned schematic, layout, load schedule, or harness definition was supplied.
- Any robot-level CAD release or detailed design: **BLOCKED** — D-003 remains active.

## Required follow-up

1. Obtain the native model and immutable source revision, then reproduce its envelope with units, coordinate frame, stance, foot-contact definition, and measurement method recorded.
2. Record the horizontal axis mapping and separate the body envelope from the leg-extended envelope.
3. Define a source-backed vertical target before making a vertical conformance statement.
4. Obtain versioned compute, actuator, driver, power, sensor, mounting, and harness interface data from their owners before checking packaging or service access.
5. Keep CAD release, board design, BOM, procurement, fabrication, and physical work blocked unless the program owner records the required decision.

**Disposition:** NOT_REVIEWED. This paper note records questions only; it does not release D-003, select a design, or claim validated engineering, simulation, bench, or physical evidence.

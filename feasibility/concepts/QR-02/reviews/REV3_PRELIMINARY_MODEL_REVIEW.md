# QR-02 — Rev3 Preliminary Model Review

**Status:** PROPOSED — visual review only; independent review and owner disposition pending.  
**HOLD:** Mechanical HOLD D-003 remains active.  
**Source:** User-supplied *Amar Updates Engineering Rev3 CAD Images*, slide 18, dated 13 Dec 2026.  
**Evidence boundary:** The slide labels the image preliminary draft geometry and not for manufacture. No native model, source revision, datum definition, pose, measurement procedure, or reproducible envelope export was supplied. Reported model values below are unverified; this review does not accept CAD or establish design conformance.

## Reported envelope and target comparison

| Item | Value | Classification and limitation |
|---|---:|---|
| Model envelope (X × Y × Z) | 478 × 518 × 477 mm | Deck-reported model output; not independently regenerated |
| Concept body target (L × W × H) | 350 × 260 × 250 mm | `CONCEPT_TARGET` in [`README.md`](../README.md); not a released interface |
| Concept leg-envelope target (L × W) | 520 × 480 mm | `CONCEPT_TARGET` in [`README.md`](../README.md); no source Z target |
| Axis-mapped horizontal envelope | 518 × 478 mm vs 520 × 480 mm | Conditional mapping gives −2 mm on each horizontal dimension; arithmetic only, not a conformance result |
| Direct X/Y comparison | X: −42 mm; Y: +38 mm | Arithmetic against 520 × 480 mm without remapping; demonstrates why the axis convention must be documented |
| Vertical envelope | 477 mm | Model output only; no corresponding concept target is stated |

The deck reports that the model body is oriented 260 mm across X and 350 mm along Y. A consistent mapping can make the displayed horizontal leg envelope close to the concept targets, but the supplied image does not establish the datum, stance, foot contact points, or model configuration needed to verify that comparison. The vertical output must not be described as passing or failing a target that the concept does not define.

**Arithmetic evidence:** The −2 mm mapped and −42 mm / +38 mm direct-axis deltas are simple calculations from deck-reported inputs (evidence type C); they are not independent measurements or conformance results.

## Electrical and PCB boundary

The supplied review deck contains no PCB layout, schematic, pinout, electrical load schedule, harness drawing, or board-mechanical interface definition. [`INTERFACES.md`](../INTERFACES.md) records only concept-level 24 V and 5 V / 12 V indications and an internal compute, power, and driver reservation. Battery, protection, connectorization, sensor power, thermal limits, and cable routing remain TBD; no board or power design is inferred here.

## Blocked inputs

- Native model and source revision: **BLOCKED** — not supplied with the review deck.
- Electrical/PCB interface data: **BLOCKED** — no versioned schematic, layout, load schedule, or harness definition was supplied.
- Any robot-level CAD release or detailed design: **BLOCKED** — D-003 remains active.

## Required follow-up

1. Obtain the native model and immutable source revision, then reproduce its envelope with units, coordinate frame, stance, foot-contact definition, and measurement method recorded.
2. Confirm whether model X/Y axes correspond to concept length/width and record the mapping before making target comparisons.
3. Define a source-backed vertical envelope and body-to-leg interface before any vertical or packaging assessment.
4. Obtain versioned compute, actuator, driver, power, sensor, and harness interface data from their owners before checking fit or service access.
5. Keep CAD release, board design, BOM, procurement, fabrication, and physical work blocked unless the program owner records the required decision.

**Disposition:** NOT_REVIEWED. This paper note records questions only; it does not release D-003, select a design, or claim validated engineering, simulation, bench, or physical evidence.

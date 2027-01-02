# Mechanical CAD and Analysis Rules

Apply these rules when creating, modifying, exporting, or analysing mechanical CAD.

## Before modelling

- Identify the task ID, approved scope, source revision, requirements, coordinate convention, units, and acceptance criteria.
- Check upstream actuator/interface data and label each input as approved, preliminary, placeholder, or unknown.
- Do not infer dimensions, materials, tolerances, loads, fasteners, motor envelopes, or joint limits. Ask for missing design inputs or use clearly labelled placeholders for exploratory work.
- Prefer parametric, reviewable source (for example FreeCAD, CadQuery, or OpenSCAD) over opaque one-off geometry when practical.

## Model structure

- Keep coordinate frames, origins, axes, signs, handedness, and parent-child relationships explicit and documented.
- Use stable names for parts, bodies, joints, interfaces, and exported files. Avoid names that depend on transient GUI order.
- Separate design geometry from reference geometry, fixtures, mesh artefacts, and analysis-only objects.
- Make mounting interfaces explicit. Visual contact, overlap, or a single connected solid is not proof of a valid mechanical attachment or load path.
- Do not hide interference by overlapping solids, suppressing bodies, or changing display settings.

## Validation

Run only checks applicable to the task, and report each separately:
- source recompute/build and deterministic regeneration;
- solid validity, topology, body/part count, and connected-component checks;
- dimensions, coordinate frames, joint origins/axes, and register-to-model consistency;
- mating faces, mounting features, fastener definitions, and attachment/load paths;
- clearances, interference, range of motion, collision, and service access;
- mass properties, centre of mass, and inertia when material/density inputs are justified;
- STEP/STL or other export and re-import consistency;
- mesh quality, convergence, boundary conditions, and solver sensitivity for simulation;
- analytical/FEA strength, fatigue, thermal, buckling, or stability only when required inputs and criteria exist.

A geometry check does not establish kinematic correctness, strength, thermal adequacy, manufacturability, or safety. A connected-component result does not establish a sound joint or load path.

## Simulation and external models

- Record model source URL/repository, author, licence, revision, retrieval date, and any modifications for openly available reference models.
- For workflow validation, use at least two or three meaningfully different mechanical models when feasible. Choose models that exercise different geometry/assembly or analysis features; explain why the sample is representative enough for the stated workflow claim.
- Keep third-party workflow demonstrations separate from Kritva robot design evidence.
- State all assumptions, simplifications, material properties, loads, restraints, contacts, mesh settings, solver versions, and limitations.
- Do not describe placeholder-load or tutorial-model results as design verification.

## Output and evidence

- Preserve editable source and reproducible scripts alongside derived exports where repository conventions permit.
- Record tool versions, commands, input commit, model revision, settings, output paths, and hashes.
- Do not overwrite reference baselines or accepted evidence without an explicit task and review.
- Use `PASS`, `FAIL`, `BLOCKED`, `NOT RUN`, and `NOT IMPLEMENTED` accurately. Never convert a skipped or unavailable check into a pass.

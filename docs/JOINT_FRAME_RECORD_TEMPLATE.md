# Joint Frame Record Template

Status: PROPOSED (blank template; no joint value is recorded here)
Implementation Gate: HOLD (D-003). Paper-only documentation; no CAD, geometry or simulation is authorized by this file.
Convention: kritva-program D-192; `docs/CAD_WORKFLOW.md` section 7 (right-handed, X forward, Y left, Z up; positive rotation by the right-hand rule).
Maintenance: owner-maintained. Interns may supply evidence and proposed entries; only the owner may set a record to OWNER-CONFIRMED or close an owner question.

## 1. Purpose

Give every concept one place to record, joint by joint, the facts that coordinate-dependent analysis needs, without turning assumptions into engineering facts. This file holds the template only. Concept-specific records are added when there is confirmed information worth recording, not as placeholders for every joint of every concept.

## 2. Rules

1. Axis directions stay ASSUMED unless the owner explicitly confirms them. Artwork, sheet labels and joint names (Yaw, Pitch, Roll) are not evidence of an axis direction.
2. A joint with no source for a field records UNKNOWN in that field, not a guess.
3. Zero positions are defined per joint. There is no universal pose.
4. Positive direction is stated as a right-hand-rule rotation about the axis unit vector, or as a translation along it.
5. Each record names the evidence it rests on (a file and section, an owner statement with date, or "none").
6. A change to a record is a new dated line in the record's history; earlier values are not overwritten.
7. Questions about orientation or sign that are not joint-axis facts (for example the direction of a slope, or the definition of an analysis angle) go in the concept's `OPEN_QUESTIONS.md`, not in a joint record.
8. The reserved frame name `head_pan` belongs to the optional DA-02 head; it has no geometry and is not part of the baseline eight-arm-actuator count.

## 3. Record fields

| Field | Meaning | Allowed content |
|---|---|---|
| Joint ID | Stable identifier within the concept | Text; for QR-06 the names Hip Yaw and Knee Pitch are kept |
| Parent link and child link | The two links the joint connects | Link names, or UNKNOWN |
| Joint frame | Origin and orientation of the joint-local frame, stated in the concept base frame B | Description, or UNKNOWN |
| Axis unit vector | Joint axis as a unit vector in B (X forward, Y left, Z up) | Three components, or UNKNOWN |
| Zero position | Reference pose of this joint (angle or displacement equals zero) | Description, or UNKNOWN |
| Positive direction | Positive rotation by the right-hand rule about the axis, or positive translation | Statement, or UNKNOWN |
| Range of motion | Minimum and maximum in degree (or mm for a translation) | Values with units, or UNKNOWN |
| Evidence | Where each field above comes from | File and section, dated owner statement, or "none" |
| Status | Reliability of the axis and sign fields | ASSUMED, UNKNOWN or OWNER-CONFIRMED |

## 4. Blank record

```
Concept:
Joint ID:
Parent link / child link:
Joint frame (in base frame B):
Axis unit vector (X, Y, Z in B):
Zero position:
Positive direction (right-hand rule):
Range of motion (degree or mm):
Evidence:
Status: ASSUMED | UNKNOWN | OWNER-CONFIRMED
History (dated lines, newest last):
```

## 5. Where completed records live

Decided by the owner when the first confirmed record exists (for example beside the concept's `ARCHITECTURE.md`). Until then no records exist and every concept's joint axes remain ASSUMED or TBD as stated in its own documents.

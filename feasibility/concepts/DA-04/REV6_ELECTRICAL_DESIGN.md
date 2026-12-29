# DA-04 Rev6 — Electrical Integration Design

**Status:** Preliminary electrical architecture / interface definition, not a circuit or power-stage release.

## Channel allocation

- Baseline channels: 10
- Optional motor/actuator channels: 2
- Shared interface capacity: 16 channels
- Motor power: external fused distribution; never route through CIB-16.
- Logic: external regulated +5V and common signal reference; channel limits TBD.

## Channel map

See `REV6_CHANNEL_MAP.csv`.

## Hardware architecture

Battery/BMS → main disconnect/protection → external fused distribution → independent motor driver modules → actuators. Controller signal lines route through CIB-16. If the selected driver uses EtherCAT, PWM, CAN, RS-485 or another protocol, the interface board must be revalidated/replaced to match the source-controlled electrical contract; CIB-16 labels `CMD_P/CMD_N` are generic signal names only.

## Required calculations

- Peak and continuous electrical power per channel: `P = τ × ω / η`; bus current `I ≈ P / V` as a first-order estimate only.
- Sum simultaneous channels using a justified coincidence/duty model; include startup, stall, gravity hold and regeneration.
- Branch wire: ampacity, temperature derating, bundle, cable flex, voltage drop and connector terminal limits.
- Fuse: protect wire/connector and coordinate with driver input and battery/BMS fault current.
- 5V/12V rails: load/inrush/current-limit and thermal budgets; no values are assumed.

## Harness and safety

Signal harnesses and motor power harnesses must be kept as distinct controlled interfaces. Moving arm/leg/torso paths need bend radius, twist, flex-life, strain relief, abrasion protection, shield/ground termination and service loops supplied by cable/driver owners. CIB E-stop connector is monitor-through only; separate safety-owner design is mandatory.

## Verification

Electrical load schedule, power tree, harness register, PCB pinout and `REV6_VERIFICATION_MATRIX.csv` capture open inputs. All electrical ratings, current sizing, EMC and safety validation remain NOT RUN until owner source packages and review are supplied.

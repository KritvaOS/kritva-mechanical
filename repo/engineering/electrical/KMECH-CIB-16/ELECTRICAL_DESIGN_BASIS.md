# Kritva CIB-16 + Electrical System Design Basis (Rev6)

**Design maturity:** Preliminary subsystem architecture + passive signal-interface PCB.  
**Scope:** Four INTERN-01 concepts; shared 16-channel driver interface carrier.  
**Units:** SI; all numeric ratings not sourced are TBD.  
**Owner authorization:** Owner authorization to develop design concepts stated in chat on 2026-12-25. A formal D-003 decision record and permitted scope must be committed to `kritva-program` before this package is treated as an implementation release.  
**Important:** This package is not an electrical safety approval, certified E-stop/STO circuit, final power distribution design, manufacturing release or tested PCB.

## 1. Architecture split

### 1.1 High-current power path (external to CIB-16)

Battery pack → BMS → main disconnect / main protection → external fused branch distribution → off-board motor driver modules → actuators. Every motor-driver branch requires individual protection coordinated with the selected driver's input current, wire ampacity, connector rating, fault current and battery/BMS capability. The CIB-16 board carries **no motor bus current**. Do not route actuator power through its copper.

### 1.2 Low-voltage / logic path

An externally regulated 5V logic supply is provided to the CIB-16. A 12V auxiliary supply is a separate concept-level rail for compatible sensors/auxiliaries. No buck converter, BMS, motor driver or safety relay is fitted to CIB-16. Rail source, tolerances, sequencing, current limit and grounding remain TBD pending platform/controller and load data.

### 1.3 CIB-16 role

CIB-16 is a passive 16-channel point-to-point signal carrier. Each channel has six conductors: `CMD_P`, `CMD_N`, `DRV_EN`, `DRV_FAULT`, `+5V_LOGIC`, `GND`. J1 controls channels 1–8 and J2 controls channels 9–16. J3..J18 connect to the corresponding external driver. The paired command wires are protocol-agnostic labels; their electrical level, impedance, termination, isolation, encoding, connector and pinout must be agreed with the controller/driver owners. There is no active transceiver, isolator, buffer, protocol translation or protection circuit on this PCB.

## 2. Concept channel mapping

| Concept | Baseline channels | Optional channels | Board capacity |
|---|---:|---:|---:|
| DA-01 | 6 arm axes | 2 grippers | 16 |
| QR-02 | 12 leg axes | Optional sensors do not consume actuator channels | 16 |
| DA-04 | 8 arm axes + 2 base drive channels | 2 grippers | 16 |
| QR-04 | 12 leg axes | Optional sensor module | 16 |

Detailed maps are in each concept's `REV6_CHANNEL_MAP.csv`. The allocation is provisional; joint/driver identity must be replaced by owner-controlled actuator and controller interfaces.

## 3. Power sizing equations

For each actuator channel, mechanical power at the output is `P_mech = torque_Nm × speed_rad_s`, where `speed_rad_s = rpm × 2π / 60`. A first-order electrical estimate is `I_bus ≈ P_mech / (V_bus × η_total)`. This is not sufficient for driver sizing: continuous/peak current, acceleration, gravity holding, stall, regenerative braking, simultaneous channel activity, DC/DC efficiency, wiring voltage drop, connector heating, battery sag and ambient temperature must all be assessed from selected component datasheets and the intended duty profile.

Use `tools/power_budget.py` to calculate a preliminary table once source inputs are populated. It rejects missing/invalid electrical inputs instead of silently filling assumptions. The script computes mechanical and first-order electrical power, channel current, simultaneous peak sum and copper voltage drop. It does not select a fuse or conductor.

## 4. Conductor sizing

For a two-wire copper circuit, first-order loop drop is `ΔV = I × (2 × L × ρ / A)`, where `L` is one-way length (m), `ρ` is copper resistivity at 20°C (1.72e-8 Ω·m), and `A` is conductor area (m²). Apply temperature correction and add connector/contact resistance. Choose conductor size from ampacity tables, installation/bundle derating, insulation temperature, flex cycles, bend radius, mechanical protection, voltage drop and connector terminal limits. The lowest permissible rating in the complete path governs.

## 5. Functional enable and E-stop boundary

CIB-16 exposes a passive `ESTOP_MONITOR_ONLY` connector as a monitoring hand-off; it does not interrupt motor power, drive STO or implement a safety function. A real E-stop must use a separately engineered, risk-assessed hardware path suitable for the selected driver safety inputs or energy isolation. Software status, a GPIO or this passive PCB cannot substitute for that path. Redundancy, contact monitoring, reset/restart behaviour, fault response and required performance level/category are owner/safety-engineer decisions.

## 6. Signal integrity / isolation

`CMD_P/CMD_N` are names only, not proof of a differential electrical standard. Before layout release specify protocol, common-mode range, amplitude, input impedance, termination, topology, max line length, edge rate, isolation requirement, ESD protection and EMC environment. If the selected interface is EtherCAT, redesign the carrier with the correct PHY/magnetics/connectors and line topology; the current passive point-to-point signal breakout is not an EtherCAT switch or PHY.

## 7. PCB constraints and review

- Board outline: 200 × 160 mm, 1.6 mm FR-4 assumed; 2 copper layers; outline/holes are provisional.
- J1/J2: 2×24 2.54mm control headers. J3..J18: 2×3 2.54mm driver connectors. J19: external 5V logic supply. J20: passive E-stop monitor pass-through only.
- Routing: direct straight signal tracks are a placement/routing starting point. The provisional 0.25mm track width is not a current rating. The shared 5V/GND contacts must be current-sized from the actual logic load and connector datasheet.
- No copper current capacity, differential impedance, creepage, thermal, EMC, ESD, reverse-polarity, overvoltage or short-circuit protection is claimed.
- DRC/ERC and manufacturing outputs are NOT_RUN because KiCad CLI is not available in this environment. Open the project in the approved KiCad version, map libraries, run ERC/DRC and update the board after the owner data are frozen.

## 8. Required inputs to close the design

1. Battery/BMS exact model/revision; min/nominal/max voltage, continuous/peak discharge, short-circuit/fault behaviour, and charge/regen policy.
2. Motor driver exact model/revision; input current envelope, fuse guidance, STO/enable/fault electrical interface, command protocol, grounding and isolation.
3. Actuator exact model/revision per joint; current/torque/speed/duty/temperature and encoder/feedback interface.
4. Controller connector, pinout, logic levels, protocol, source/sink limits and termination.
5. 5V and 12V loads, converter data, inrush, rail tolerance and current limits.
6. Connector part numbers/mating parts, wire gauge, temperature/flex/EMC requirements, enclosure/board mounting and service envelope.
7. Safety risk assessment and approved E-stop/STO design by the responsible safety owner.

## 9. Verification and release

Before PCB fabrication: schematic ERC; board DRC; netlist consistency; connector orientation; 5V/GND current and trace-width calculation; thermal rise; isolation/creepage; ESD/EMC; mounting and service review; independent electrical review. Before robot integration: verify each channel pinout, power sequencing, fault propagation, driver disable behaviour, cable flex/strain relief and channel mapping. None of these checks has been performed yet.

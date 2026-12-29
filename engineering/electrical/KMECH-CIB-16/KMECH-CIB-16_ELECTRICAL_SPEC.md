# KMECH-CIB-16 — Electrical and PCB Design Specification

> **NOT FOR FABRICATION, POWER-UP OR CONNECTION.** Preliminary, unvalidated Rev6 baseline. The board fails DRC and has open Critical findings; see the Rev6 defect register in `verification/REV6/DEFECT_REGISTER.md`.

**Revision:** Rev6 preliminary  
**Board intent:** 16-channel passive controller-to-driver low-voltage signal carrier.  
**Not:** Motor power distribution, safety relay, EtherCAT physical layer, CAN transceiver, PWM buffer, galvanic isolator or certified E-stop circuit.

## 1. Design boundary

CIB-16 provides a repeatable connector mapping between two controller headers and sixteen driver signal ports. It passively routes six conductors per channel: CMD_P, CMD_N, DRV_EN, DRV_FAULT, +5V_LOGIC and GND. The names are generic; the source controller/driver electrical contracts must define differential/common-mode range, logic thresholds, direction, idle state, current and protocol. Do not infer EtherCAT/CAN/RS-485 compatibility from CMD_P/CMD_N labels.

Motor phases and motor-bus DC power remain on a separate external fused distribution network. No high-current motor path traverses this PCB. This architecture avoids sizing board copper for unknown actuator peak/stall current, but does not size the external power network.

## 2. Physical board definition

| Property | Preliminary definition |
|---|---|
| Outline | 200 × 160 mm |
| Stack | 2 copper layers, nominal 1.6 mm FR-4 assumption |
| Input | J1/J2, two 2×24 headers, channels 1–8 and 9–16 |
| Outputs | J3–J18, sixteen 2×3 signal headers |
| Logic source | J19 1×2 +5V_LOGIC/GND input |
| E-stop monitor | J20/J21 pass-through monitor pair; no interruption or safety switching |
| Test points | TP1 +5V_LOGIC; TP2 GND; TP3 ESTOP_MON |
| Mounting | H1–H4, Ø3.2 mm NPTH; board retention only |
| Copper | Controller signals routed on F.Cu; +5V trunk on B.Cu; GND zone fill intended |

The SVG preview is a placement/routing illustration. The authoritative editable board is `KMECH-CIB-16.kicad_pcb`; the connectivity snapshot is `KMECH-CIB-16.net`.

## 3. Connector pinout

### Driver output connectors J3–J18

| Pin | Net | Direction / meaning |
|---:|---|---|
| 1 | CMD_P | Protocol-defined command signal positive / generic label only |
| 2 | CMD_N | Protocol-defined command signal negative / generic label only |
| 3 | DRV_EN | Driver enable command; polarity/active level TBD |
| 4 | DRV_FAULT | Fault return; direction and active level TBD |
| 5 | +5V_LOGIC | External regulated logic rail; source current limit TBD |
| 6 | GND | Signal reference return |

### Controller inputs J1/J2

J1 and J2 each carry eight channel groups (48 pins total); exact odd/even pad mapping is enumerated in `CIB16_PINOUT.csv`. Keep the cable keying and orientation under review; do not wire against connector shell view without matching pin-1 orientation drawing.

### Support connectors

- J19: externally regulated +5V_LOGIC and GND input. Do not connect to a source until polarity, operating range, inrush and current limit are defined.
- J20/J21: passive ESTOP_MON continuity hand-off. This board does not break motor power, assert STO or provide safety-rated redundancy.
- TP1/TP2/TP3: low-current measurement only; probe handling / ESD procedure is TBD.

## 4. Net and routing policy

- Signal names are carried channel-by-channel; each channel is not intentionally cross-connected to another channel.
- +5V_LOGIC is a shared trunk. Its total current, regulator, connector and copper capacity are NOT RATED until load is supplied.
- GND is shared as the signal reference. Ground-loop, isolation and chassis bond decisions are upstream system decisions.
- ESTOP_MON is a separate pass-through/monitor net. It is not the safety energy-control path.
- Board edge clearance, connector shrouds, polarity/keying, creepage and clearance must be checked against actual voltage category and environment.

## 5. Electrical limits that must be populated

1. Controller output type, protocol, signaling standard, absolute maximum, logic thresholds and source/sink current.
2. Driver input thresholds, input current, fail-safe state, fault output type, enable polarity and startup sequencing.
3. +5V source tolerance, max available current, per-channel allocation, total simultaneous load and reverse-current protection.
4. Connector family, plating, contact resistance, current/voltage rating, mating cycles, wire gauge range and pin-1 keying.
5. Copper weight, trace/plane current, thermal rise, via capacity, board temperature and ambient derating.
6. EMC/ESD, common-mode noise, shielding, reference routing and system isolation.

No fuse, TVS, resistor, buffer, transceiver or protection component has been selected because the interface and source electrical limits are absent. The current PCB is a passive carrier, not a complete driver/controller front-end.

## 6. External motor power and safety architecture

Battery/BMS → main disconnect → main protective device → separately fused branch distribution → driver module DC inputs → actuator phases. Choose branch protection from the selected cable and component fault envelopes, not from nominal motor power alone. Include stall, locked rotor, regenerative current, startup and cable fault cases.

The independent E-stop/STO path must be designed by the system safety owner and must act on the energy/enable path independently of software. CIB-16 ESTOP_MON is monitor-only. Its continuity must never be interpreted as a safety function.

## 7. Validation status

- PCB file: editable KiCad board snapshot created.
- Netlist: generated XML connectivity snapshot; parsed as XML.
- Local footprint library: included with 2×24, 2×3, 1×2 headers and board-only mount feature.
- KiCad CLI unavailable in build environment; ERC/DRC, board unconnected checks, fabrication output, signal integrity, current-capacity, thermal and EMC verification have NOT RUN.
- The SVG schematic block is a logical wiring overview, not an electrical rule-checkable native KiCad schematic.

**Status:** Preliminary concept interface board. NOT RELEASED FOR MANUFACTURE OR CONNECTION TO LIVE HARDWARE.

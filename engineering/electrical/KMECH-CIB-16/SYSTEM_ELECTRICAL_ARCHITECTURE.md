# Robot System Electrical Architecture — Rev6

## Scope

This document gives a common top-level power and signal architecture for DA-01, QR-02, DA-04 and QR-04. It is a design-basis draft. Supply rails and subsystem labels come from concept artwork; battery, BMS, driver, controller, sensor and actuator datasheets were not provided.

## Power domain separation

1. **Motor energy domain:** battery/BMS → main disconnect and protection → external branch protection/distribution → driver DC inputs → motor phases. This power network is outside CIB-16.
2. **Logic domain:** a source-controlled regulator/DC-DC stage produces the required logic rail(s), with current limit, sequencing and protection defined from load schedule data. J19 provides a provisional external +5V_LOGIC connection to CIB-16.
3. **Sensor/compute domain:** rails, transient tolerance, grounding/isolation, connectorization and service access must follow the owning platform/sensor source revisions.
4. **Signal domain:** controller command/enable/fault signals route through CIB-16 to the corresponding driver modules. The selected protocol and voltage levels remain TBD until both ends have matched contracts.

## Design calculations

`ELECTRICAL_LOAD_SCHEDULE_TEMPLATE.csv` is the per-channel input schedule. Populate source-datasheet nominal voltage, continuous/peak current, simultaneous-load factor, one-way cable length and conductor cross-section before running `tools/power_budget.py`. The tool calculates coincidence-weighted continuous/peak current screens and two-way copper voltage drop. Optional torque×peak-speed and efficiency fields provide an independent conservative power-corner comparison. It intentionally refuses incomplete inputs and is not a fuse/ampacity/thermal/safety sizing tool.

## Harness design

Separate motor-power and low-voltage signal bundles; maintain connector pin-1 orientation, service loops, controlled shield/ground termination, strain relief, bend radius, torsion and fatigue life. Robot-specific harness data is in each concept's `REV6_HARNESS_CONNECTOR_REGISTER.csv`.

## Safety

The CIB-16 ESTOP monitor is passive only. An independent, appropriately rated safety path is required to remove/disable hazardous energy at the driver or battery/disconnect level. Define reset/restart behavior, fault response, redundancy, diagnostics, e-stop accessibility and validation from a system risk assessment.

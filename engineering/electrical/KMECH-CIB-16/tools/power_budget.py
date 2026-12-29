#!/usr/bin/env python3
"""First-order DC load and conductor-drop screen; not a protection-sizing tool.

The current budget uses source-datasheet I_cont_A and I_peak_A. Optional
(torque_peak_Nm, speed_peak_rpm, efficiency_total) fields provide a conservative
mechanical power corner check. The tool fails closed on missing required data.
"""
import argparse
import csv
import math
import sys
from pathlib import Path

RHO_CU_20C = 1.72e-8  # ohm*m, nominal copper resistivity at 20 C
ALPHA_CU = 0.00393    # 1/K, first-order temperature coefficient
REQUIRED = [
    "V_nominal_V", "I_cont_A", "I_peak_A", "simultaneous_factor",
    "wire_length_one_way_m", "conductor_area_mm2",
]
OPTIONAL_MECH = ["torque_peak_Nm", "speed_peak_rpm", "efficiency_total"]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--temperature-c", type=float, default=20.0,
                        help="Copper operating temperature used for resistivity correction (default: 20 C)")
    args = parser.parse_args()

    try:
        with args.csv_path.open(newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            missing_headers = [key for key in REQUIRED if key not in headers]
            if missing_headers:
                print("Missing required columns: " + ", ".join(missing_headers), file=sys.stderr)
                return 2
            rows = list(reader)
    except OSError as exc:
        print(f"Cannot read CSV: {exc}", file=sys.stderr)
        return 2

    if not rows:
        print("No channel rows supplied.", file=sys.stderr)
        return 2

    rho = RHO_CU_20C * (1.0 + ALPHA_CU * (args.temperature_c - 20.0))
    if rho <= 0:
        print("Invalid copper resistivity temperature correction.", file=sys.stderr)
        return 2

    errors = []
    results = []
    total_continuous = 0.0
    total_peak_screen = 0.0

    for line_no, row in enumerate(rows, start=2):
        missing = [key for key in REQUIRED if not (row.get(key) or "").strip()]
        if missing:
            errors.append(f"line {line_no}: missing {', '.join(missing)}")
            continue
        try:
            values = {key: float(row[key]) for key in REQUIRED}
            voltage = values["V_nominal_V"]
            i_cont = values["I_cont_A"]
            i_peak = values["I_peak_A"]
            coincidence = values["simultaneous_factor"]
            length = values["wire_length_one_way_m"]
            area_mm2 = values["conductor_area_mm2"]
            if voltage <= 0 or i_cont < 0 or i_peak < 0 or coincidence < 0 or length < 0 or area_mm2 <= 0:
                raise ValueError("invalid sign/range in required electrical inputs")

            loop_resistance = 2.0 * length * rho / (area_mm2 * 1e-6)
            drop_cont = i_cont * loop_resistance
            drop_peak = i_peak * loop_resistance
            drop_cont_pct = 100.0 * drop_cont / voltage
            drop_peak_pct = 100.0 * drop_peak / voltage
            weighted_cont = i_cont * coincidence
            weighted_peak = i_peak * coincidence
            total_continuous += weighted_cont
            total_peak_screen += weighted_peak

            mech_current = ""
            mech_power = ""
            mech_check = "NOT_PROVIDED"
            if all((row.get(key) or "").strip() for key in OPTIONAL_MECH):
                torque = float(row["torque_peak_Nm"])
                rpm = float(row["speed_peak_rpm"])
                efficiency = float(row["efficiency_total"])
                if torque < 0 or rpm < 0 or not (0 < efficiency <= 1):
                    raise ValueError("invalid optional torque/speed/efficiency input")
                p_mech = torque * rpm * 2.0 * math.pi / 60.0
                p_elec = p_mech / efficiency
                mech_current = p_elec / voltage
                mech_power = p_elec
                mech_check = "COMPARE_WITH_DATASHEET_I_PEAK"

            results.append({
                "concept": row.get("concept", ""),
                "channel": row.get("channel", ""),
                "V_nominal_V": voltage,
                "I_cont_A_source": i_cont,
                "I_peak_A_source": i_peak,
                "simultaneous_factor": coincidence,
                "I_cont_A_weighted": weighted_cont,
                "I_peak_A_weighted_screen": weighted_peak,
                "loop_resistance_ohm": loop_resistance,
                "drop_cont_V_screen": drop_cont,
                "drop_cont_pct_screen": drop_cont_pct,
                "drop_peak_V_screen": drop_peak,
                "drop_peak_pct_screen": drop_peak_pct,
                "P_elec_W_torque_speed_corner": mech_power,
                "I_A_torque_speed_corner": mech_current,
                "torque_speed_comparison": mech_check,
            })
        except (TypeError, ValueError) as exc:
            errors.append(f"line {line_no}: {exc}")

    if errors:
        print("INPUT INCOMPLETE / INVALID; no aggregate current screen is produced:", file=sys.stderr)
        for error in errors:
            print(" - " + error, file=sys.stderr)
        return 2

    writer = csv.DictWriter(sys.stdout, fieldnames=list(results[0].keys()), lineterminator="\n")
    writer.writeheader()
    writer.writerows(results)
    print(f"Coincidence-weighted continuous current screen: {total_continuous:.3f} A", file=sys.stderr)
    print(f"Coincidence-weighted peak current screen: {total_peak_screen:.3f} A", file=sys.stderr)
    print("WARNING: first-order screening only; not a wire ampacity, connector, fuse, BMS, battery, driver, thermal or safety rating.", file=sys.stderr)
    print("Use actual driver operating envelopes; include startup/stall, gravity hold, transients, regeneration and protection coordination.", file=sys.stderr)
    print("Apply conductor bundle/ambient derating, connector contact limits, PCB trace/via capacity and independent electrical review.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

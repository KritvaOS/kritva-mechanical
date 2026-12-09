"""Fail-closed, software-only request validator for the Kritva machine-element-sizing mock contract.

This module validates request shape only. It never imports, installs, or invokes upstream
engineering code and never performs an engineering calculation.
"""
from __future__ import annotations

import math
import re
from typing import Any

CONTRACT_VERSION = "0.1.0"
SKILL_ID = "machine-element-sizing"
UPSTREAM_REPOSITORY = "BaratiLab/mechanical-engineering-skills"
UPSTREAM_COMMIT = "119b1a946e2ea43784f5d045057b59757a1a7dd1"
UPSTREAM_SKILL_PATH = "skills/machine-element-sizing"

ROOT_KEYS = {
    "contract_version", "request_id", "skill_id", "operation",
    "execution_mode", "inputs", "provenance", "assumptions",
}
PROVENANCE_KEYS = {
    "upstream_repository", "upstream_commit", "upstream_skill_path",
    "adapter_revision",
}
ASSUMPTION_KEYS = {
    "id", "value", "unit", "rationale", "source_reference", "disposition",
}
OPERATIONS = {"bolt", "shaft", "bearing", "spring", "weld", "gear"}
BOLT_SIZES = {"M3", "M4", "M5", "M6", "M8", "M10", "M12", "M14", "M16", "M20", "M24", "M30", "M36"}
BOLT_GRADES = {"8.8", "9.8", "10.9", "12.9"}
RELIABILITY_SHAFT = {0.5, 0.9, 0.95, 0.99, 0.999, 0.9999}
RELIABILITY_BEARING = {0.9, 0.95, 0.96, 0.97, 0.98, 0.99}
PROFILES = {"cast", "cut", "hobbed", "ground"}

INPUT_KEYS = {
    "bolt": {
        "required": {"size", "grade", "load_N", "n_bolts", "tensile_stress_area_mm2",
                     "proof_strength_MPa", "preload_fraction", "joint_stiffness_C",
                     "target_safety_factor", "fatigue"},
        "optional": {"fatigue_strength_MPa"},
    },
    "shaft": {
        "required": {"material_class", "alternating_bending_moment_Nmm",
                     "mean_bending_moment_Nmm", "alternating_torque_Nmm",
                     "mean_torque_Nmm", "Kf", "Kfs", "Sut_MPa", "Sy_MPa",
                     "fatigue_strength_MPa", "fatigue_strength_basis",
                     "reliability", "target_safety_factor"},
        "optional": set(),
    },
    "bearing": {
        "required": {"bearing_type", "equivalent_load_N", "dynamic_rating_N",
                     "rpm", "target_life_h", "reliability", "application_factor"},
        "optional": set(),
    },
    "spring": {
        "required": {"wire_diameter_mm", "mean_coil_diameter_mm", "active_coils",
                     "working_force_N", "shear_modulus_MPa", "ultimate_strength_MPa",
                     "shear_yield_fraction", "target_safety_factor"},
        "optional": set(),
    },
    "weld": {
        "required": {"shear_force_N", "leg_size_mm", "total_weld_length_mm",
                     "electrode_strength_MPa", "target_safety_factor"},
        "optional": {"bending_moment_Nmm", "unit_second_moment_mm3",
                     "extreme_fibre_distance_mm"},
    },
    "gear": {
        "required": {"module_mm", "tooth_count", "face_width_mm", "torque_Nmm",
                     "rpm", "yield_strength_MPa", "manufacturing_profile",
                     "target_safety_factor"},
        "optional": set(),
    },
}


def _is_number(value: Any) -> bool:
    if isinstance(value, bool):
        return False
    if isinstance(value, int):
        return True
    return isinstance(value, float) and math.isfinite(value)


def _positive(data: dict, key: str, errors: list[str]) -> None:
    value = data.get(key)
    if not _is_number(value) or value <= 0:
        errors.append(f"inputs.{key} must be a finite number greater than zero")


def _nonnegative(data: dict, key: str, errors: list[str]) -> None:
    value = data.get(key)
    if not _is_number(value) or value < 0:
        errors.append(f"inputs.{key} must be a finite non-negative number")


def _fraction(data: dict, key: str, errors: list[str], allow_one: bool = True) -> None:
    value = data.get(key)
    upper_ok = value <= 1 if _is_number(value) and allow_one else (
        value < 1 if _is_number(value) else False
    )
    if not _is_number(value) or value <= 0 or not upper_ok:
        upper = "1" if allow_one else "less than 1"
        errors.append(f"inputs.{key} must be greater than zero and at most {upper}")


def _in_set(value: Any, allowed: set) -> bool:
    try:
        return value in allowed
    except TypeError:
        return False


def _enum(data: dict, key: str, allowed: set, errors: list[str]) -> None:
    if not _in_set(data.get(key), allowed):
        errors.append(f"inputs.{key} must be one of {sorted(allowed)}")


def _check_exact_keys(data: Any, required: set, optional: set, prefix: str, errors: list[str]) -> bool:
    if not isinstance(data, dict):
        errors.append(f"{prefix} must be an object")
        return False
    missing = required - data.keys()
    unknown = data.keys() - required - optional
    for key in sorted(missing):
        errors.append(f"{prefix}.{key} is required")
    for key in sorted(unknown):
        errors.append(f"{prefix}.{key} is not permitted")
    return True


def _validate_inputs(operation: str, data: Any, errors: list[str]) -> None:
    spec = INPUT_KEYS[operation]
    if not _check_exact_keys(data, spec["required"], spec["optional"], "inputs", errors):
        return

    if operation == "bolt":
        _enum(data, "size", BOLT_SIZES, errors)
        _enum(data, "grade", BOLT_GRADES, errors)
        for key in ("load_N", "tensile_stress_area_mm2", "proof_strength_MPa", "target_safety_factor"):
            _positive(data, key, errors)
        count = data.get("n_bolts")
        if isinstance(count, bool) or not isinstance(count, int) or count < 1:
            errors.append("inputs.n_bolts must be an integer greater than or equal to 1")
        _fraction(data, "preload_fraction", errors)
        _fraction(data, "joint_stiffness_C", errors, allow_one=False)
        if not isinstance(data.get("fatigue"), bool):
            errors.append("inputs.fatigue must be a boolean")
        elif data["fatigue"] or "fatigue_strength_MPa" in data:
            _positive(data, "fatigue_strength_MPa", errors)
    elif operation == "shaft":
        _enum(data, "material_class", {"FERROUS", "NONFERROUS"}, errors)
        for key in ("alternating_bending_moment_Nmm", "mean_bending_moment_Nmm",
                    "alternating_torque_Nmm", "mean_torque_Nmm"):
            _nonnegative(data, key, errors)
        for key in ("Kf", "Kfs", "Sut_MPa", "Sy_MPa", "fatigue_strength_MPa", "target_safety_factor"):
            _positive(data, key, errors)
        _enum(data, "fatigue_strength_basis", {"ENDURANCE_LIMIT", "DESIGN_LIFE"}, errors)
        if data.get("material_class") == "NONFERROUS" and data.get("fatigue_strength_basis") != "DESIGN_LIFE":
            errors.append("non-ferrous shaft inputs require fatigue_strength_basis DESIGN_LIFE")
        if not _in_set(data.get("reliability"), RELIABILITY_SHAFT):
            errors.append("inputs.reliability is not in the supported reliability table")
    elif operation == "bearing":
        _enum(data, "bearing_type", {"ball", "roller"}, errors)
        for key in ("equivalent_load_N", "dynamic_rating_N", "rpm", "target_life_h", "application_factor"):
            _positive(data, key, errors)
        if not _in_set(data.get("reliability"), RELIABILITY_BEARING):
            errors.append("inputs.reliability is not in the supported bearing reliability table")
    elif operation == "spring":
        for key in ("wire_diameter_mm", "mean_coil_diameter_mm", "active_coils",
                    "working_force_N", "shear_modulus_MPa", "ultimate_strength_MPa",
                    "target_safety_factor"):
            _positive(data, key, errors)
        _fraction(data, "shear_yield_fraction", errors)
    elif operation == "weld":
        for key in ("shear_force_N", "leg_size_mm", "total_weld_length_mm",
                    "electrode_strength_MPa", "target_safety_factor"):
            _positive(data, key, errors)
        if "bending_moment_Nmm" in data:
            _nonnegative(data, "bending_moment_Nmm", errors)
            _positive(data, "unit_second_moment_mm3", errors)
            _positive(data, "extreme_fibre_distance_mm", errors)
        elif "unit_second_moment_mm3" in data or "extreme_fibre_distance_mm" in data:
            errors.append("weld bending properties require bending_moment_Nmm")
    elif operation == "gear":
        _positive(data, "module_mm", errors)
        teeth = data.get("tooth_count")
        if isinstance(teeth, bool) or not isinstance(teeth, int) or not 12 <= teeth <= 400:
            errors.append("inputs.tooth_count must be an integer in the range 12..400")
        for key in ("face_width_mm", "torque_Nmm", "rpm", "yield_strength_MPa", "target_safety_factor"):
            _positive(data, key, errors)
        _enum(data, "manufacturing_profile", PROFILES, errors)


def validate_request(request: Any) -> list[str]:
    """Return validation errors; an empty list means contract shape PASS only."""
    errors: list[str] = []
    if not _check_exact_keys(request, ROOT_KEYS, set(), "request", errors):
        return errors

    if request.get("contract_version") != CONTRACT_VERSION:
        errors.append(f"contract_version must equal {CONTRACT_VERSION}")
    request_id = request.get("request_id")
    if not isinstance(request_id, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", request_id):
        errors.append("request_id has an invalid format")
    if request.get("skill_id") != SKILL_ID:
        errors.append(f"skill_id must equal {SKILL_ID}")
    operation = request.get("operation")
    if not isinstance(operation, str) or operation not in OPERATIONS:
        errors.append(f"operation must be one of {sorted(OPERATIONS)}")
    if request.get("execution_mode") != "MOCK_ONLY":
        errors.append("execution_mode must equal MOCK_ONLY")

    provenance = request.get("provenance")
    if _check_exact_keys(provenance, PROVENANCE_KEYS, set(), "provenance", errors):
        if provenance.get("upstream_repository") != UPSTREAM_REPOSITORY:
            errors.append("provenance.upstream_repository does not match the reviewed source")
        if provenance.get("upstream_commit") != UPSTREAM_COMMIT:
            errors.append("provenance.upstream_commit does not match the reviewed pin")
        if provenance.get("upstream_skill_path") != UPSTREAM_SKILL_PATH:
            errors.append("provenance.upstream_skill_path does not match the reviewed skill")
        revision = provenance.get("adapter_revision")
        if not isinstance(revision, str) or not re.fullmatch(r"\d+\.\d+\.\d+", revision):
            errors.append("provenance.adapter_revision must be semantic version x.y.z")

    assumptions = request.get("assumptions")
    if not isinstance(assumptions, list) or len(assumptions) > 50:
        errors.append("assumptions must be an array with at most 50 entries")
    else:
        for i, item in enumerate(assumptions):
            prefix = f"assumptions[{i}]"
            if _check_exact_keys(item, ASSUMPTION_KEYS, set(), prefix, errors):
                limits = {"id": 64, "unit": 32, "rationale": 500, "source_reference": 256}
                for key, maximum in limits.items():
                    value = item.get(key)
                    if not isinstance(value, str) or not value.strip():
                        errors.append(f"{prefix}.{key} must be a non-empty string")
                    elif len(value) > maximum:
                        errors.append(f"{prefix}.{key} must be at most {maximum} characters")
                value = item.get("value")
                if not (isinstance(value, (str, bool)) or _is_number(value)):
                    errors.append(f"{prefix}.value must be a finite number, string or boolean")
                if item.get("disposition") != "UNAPPROVED_FOR_ENGINEERING":
                    errors.append(f"{prefix}.disposition must be UNAPPROVED_FOR_ENGINEERING")

    if isinstance(operation, str) and operation in OPERATIONS:
        _validate_inputs(operation, request.get("inputs"), errors)
    return errors


def build_mock_result(request: Any) -> dict:
    """Validate the request and build an envelope that cannot represent engineering work."""
    errors = validate_request(request)
    safe_request = request if isinstance(request, dict) else {}
    candidate_id = safe_request.get("request_id")
    if not isinstance(candidate_id, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", candidate_id):
        candidate_id = "invalid-request"
    return {
        "contract_version": CONTRACT_VERSION,
        "request_id": candidate_id,
        "skill_id": SKILL_ID,
        "execution_mode": "MOCK_ONLY",
        "contract_status": "PASS" if not errors else "FAIL",
        "engineering_result": "NOT_RUN",
        "upstream_invoked": False,
        "engineering_evidence": False,
        "fixture_id": candidate_id,
        "messages": list(errors) if errors else ["Mock contract shape accepted; no engineering calculation performed."],
    }

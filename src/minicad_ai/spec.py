"""Validate a MiniCAD AI parametric model spec.

The spec is the contract between the language model (which drafts it from a
natural-language request) and the CAD backend (which builds geometry from it).
Validation is deterministic: required fields, known units, positive sizes.
"""

import json
import sys

SUPPORTED_UNITS = {"mm", "cm", "m", "in"}
FEATURE_TYPES = {"box", "cylinder", "hole", "fillet", "chamfer"}


def validate(spec: dict) -> list[str]:
    errors = []
    if not spec.get("name"):
        errors.append("missing 'name'")
    units = spec.get("units")
    if units not in SUPPORTED_UNITS:
        errors.append(f"unsupported units: {units!r} (expected one of {sorted(SUPPORTED_UNITS)})")
    features = spec.get("features")
    if not isinstance(features, list) or not features:
        errors.append("'features' must be a non-empty list")
        return errors
    for i, feature in enumerate(features):
        ftype = feature.get("type")
        if ftype not in FEATURE_TYPES:
            errors.append(f"features[{i}]: unknown type {ftype!r}")
            continue
        for key in ("size", "diameter", "radius", "height", "depth"):
            value = feature.get(key)
            if value is None:
                continue
            values = value if isinstance(value, list) else [value]
            if any(not isinstance(v, (int, float)) or v <= 0 for v in values):
                errors.append(f"features[{i}].{key} must be positive number(s), got {value!r}")
        if ftype == "box" and len(feature.get("size", [])) != 3:
            errors.append(f"features[{i}]: box needs size [x, y, z]")
        if ftype in ("cylinder", "hole") and not feature.get("diameter"):
            errors.append(f"features[{i}]: {ftype} needs a diameter")
    return errors


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: python3 -m src.minicad_ai.spec <spec.json>")
        return 2
    with open(argv[1], encoding="utf-8") as f:
        spec = json.load(f)
    errors = validate(spec)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print(f"OK: {spec['name']} ({spec['units']}) — {len(spec['features'])} features")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

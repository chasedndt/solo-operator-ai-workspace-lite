"""Validate the starter harness contract."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from product_common import load_json


REQUIRED_PROFILES = {
    "quick-bounded",
    "deep-build",
    "visual-refinement",
    "computer-use",
    "supervised-runtime",
    "release-proof",
}


def validate_config(data: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["Root must be a JSON object."]
    if data.get("schema_version") != "1.0":
        errors.append("schema_version must be '1.0'.")
    profiles = data.get("profiles")
    if not isinstance(profiles, dict):
        errors.append("profiles must be an object.")
        return errors
    missing = sorted(REQUIRED_PROFILES - set(profiles))
    if missing:
        errors.append("Missing profiles: " + ", ".join(missing))
    for name, profile in profiles.items():
        if not isinstance(profile, dict):
            errors.append(f"Profile {name!r} must be an object.")
            continue
        for field in ("best_for", "effort", "checkpoint", "requires"):
            if field not in profile:
                errors.append(f"Profile {name!r} is missing {field!r}.")
    if data.get("external_effects_default") != "approval_required":
        errors.append("external_effects_default must fail closed as 'approval_required'.")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", default="starter/harness.json")
    args = parser.parse_args()
    path = Path(args.path).resolve()
    try:
        errors = validate_config(load_json(path))
    except (OSError, json.JSONDecodeError) as exc:
        errors = [str(exc)]
    print(json.dumps({"path": str(path), "valid": not errors, "errors": errors}, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())

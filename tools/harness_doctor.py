"""Check an installed workspace and optionally write an evidence receipt."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from private_data_scan import scan
from product_common import load_json, receipt_name, utc_now, write_json_new
from validate_config import validate_config


REQUIRED_PATHS = [
    "harness.json",
    "docs/CURRENT-STATE.md",
    "docs/PROJECT-MAP.md",
    "policy/approval-gates.json",
    "policy/protected-paths.txt",
    "work-orders/QUICK-BOUNDED.md",
    "memory/CURRENT-STATE.md",
    "evidence/CLOSEOUT-TEMPLATE.md",
]


def check(target: Path) -> dict:
    checks: list[dict] = []
    missing = [path for path in REQUIRED_PATHS if not (target / path).exists()]
    checks.append({"name": "required_paths", "status": "fail" if missing else "pass", "details": missing})

    config_path = target / "harness.json"
    config_errors: list[str] = []
    if config_path.exists():
        try:
            config_errors = validate_config(load_json(config_path))
        except (OSError, json.JSONDecodeError) as exc:
            config_errors = [str(exc)]
    else:
        config_errors = ["harness.json is missing"]
    checks.append({"name": "harness_config", "status": "fail" if config_errors else "pass", "details": config_errors})

    adapter_count = sum((target / item).exists() for item in [
        "AGENTS.md", "CLAUDE.md", "GEMINI.md", ".github/copilot-instructions.md"
    ])
    checks.append({
        "name": "runtime_adapter",
        "status": "pass" if adapter_count else "fail",
        "details": {"installed_adapter_count": adapter_count},
    })

    placeholders: list[str] = []
    for relative in ["docs/PROJECT-MAP.md", "work-orders/QUICK-BOUNDED.md"]:
        path = target / relative
        if path.exists() and "REPLACE" in path.read_text(encoding="utf-8"):
            placeholders.append(relative)
    checks.append({
        "name": "project_customization",
        "status": "warn" if placeholders else "pass",
        "details": placeholders,
    })

    findings = scan(target)
    checks.append({"name": "private_data_patterns", "status": "fail" if findings else "pass", "details": findings})

    status = "fail" if any(item["status"] == "fail" for item in checks) else (
        "warn" if any(item["status"] == "warn" for item in checks) else "pass"
    )
    return {
        "schema_version": "1.0",
        "tool": "harness-doctor",
        "timestamp": utc_now(),
        "target_name": target.name,
        "status": status,
        "checks": checks,
        "limitations": [
            "This checks workspace structure and policy, not product correctness.",
            "Visual, release and live states require separate evidence.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", required=True)
    parser.add_argument("--write-receipt", action="store_true")
    args = parser.parse_args()
    target = Path(args.target).expanduser().resolve()
    result = check(target)
    if args.write_receipt:
        receipt_path = target / "evidence" / receipt_name("doctor")
        write_json_new(receipt_path, result)
        result["receipt"] = str(receipt_path)
    print(json.dumps(result, indent=2))
    return 1 if result["status"] == "fail" else 0


if __name__ == "__main__":
    raise SystemExit(main())

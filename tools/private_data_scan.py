"""Scan text files for common private-data and credential indicators."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from product_common import relative_text_files, utc_now


PATTERNS = {
    "windows_user_path": re.compile(r"[A-Za-z]:\\Users\\[^\\\s]+", re.IGNORECASE),
    "email_address": re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.IGNORECASE),
    "openai_style_key": re.compile(r"\bsk-[A-Za-z0-9_-]{16,}\b"),
    "github_token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    "private_key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
}
TEXT_SUFFIXES = {".md", ".txt", ".json", ".yaml", ".yml", ".toml", ".csv", ".py", ".ps1"}


def scan(root: Path, allowed_emails: set[str] | None = None) -> list[dict]:
    allowed_emails = {address.casefold() for address in (allowed_emails or set())}
    findings: list[dict] = []
    for path, relative in relative_text_files(root):
        if path.suffix.lower() not in TEXT_SUFFIXES and path.name not in {"AGENTS.md", "CLAUDE.md", "GEMINI.md"}:
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for line_number, line in enumerate(content.splitlines(), start=1):
            for name, pattern in PATTERNS.items():
                match = pattern.search(line)
                if match and name == "email_address" and match.group(0).casefold() in allowed_emails:
                    continue
                if match:
                    findings.append({"kind": name, "path": str(relative).replace("\\", "/"), "line": line_number})
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".")
    parser.add_argument("--allow-email", action="append", default=[], help="Known public contact address to exclude")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    findings = scan(root, set(args.allow_email))
    print(json.dumps({
        "tool": "private-data-scan",
        "timestamp": utc_now(),
        "root": str(root),
        "clean": not findings,
        "findings": findings,
        "allowed_public_emails": sorted(args.allow_email),
        "note": "Pattern scanning reduces risk but does not replace human review.",
    }, indent=2))
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())

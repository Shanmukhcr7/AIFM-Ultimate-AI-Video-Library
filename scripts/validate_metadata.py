#!/usr/bin/env python3
"""Validate metadata fields and model compatibility labels in all concept files."""

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

VALID_DURATIONS = {"5", "8", "10", "15", "20", "30", "45", "60"}
VALID_DIFFICULTIES = {"Beginner", "Intermediate", "Advanced"}


def extract_field(text: str, label: str) -> str | None:
    match = re.search(rf"^{re.escape(label)}:\s*(.+)$", text, flags=re.MULTILINE)
    return match.group(1).strip() if match else None


def main() -> int:
    errors: list[str] = []
    compat = json.loads((ROOT / "data" / "model-compatibility.json").read_text(encoding="utf-8"))
    valid_statuses = set(compat["status_labels"])
    categories = {c["code"]: c for c in json.loads((ROOT / "data" / "categories.json").read_text(encoding="utf-8"))["categories"]}

    concept_files = sorted((ROOT / "categories").glob("*/ideas/*/README.md"))
    for md in concept_files:
        text = md.read_text(encoding="utf-8")
        rel = md.relative_to(ROOT)

        cid = extract_field(text, "Concept ID")
        if not cid or not re.match(r"^[A-Z]{2}-\d{3}$", cid):
            errors.append(f"{rel}: invalid or missing Concept ID '{cid}'")
        else:
            prefix = cid.split("-")[0]
            if prefix not in categories:
                errors.append(f"{rel}: unknown category prefix '{prefix}' in Concept ID '{cid}'")

        cat = extract_field(text, "Category")
        if not cat:
            errors.append(f"{rel}: missing Category field")

        dur = extract_field(text, "Duration")
        if not dur or not any(dur.startswith(f"{d} ") or dur == f"{d} seconds" for d in VALID_DURATIONS):
            errors.append(f"{rel}: Duration '{dur}' must be one of {sorted(VALID_DURATIONS, key=int)} seconds")

        diff = extract_field(text, "Difficulty")
        if diff not in VALID_DIFFICULTIES:
            errors.append(f"{rel}: invalid Difficulty '{diff}'")

        fmt = extract_field(text, "Format")
        if not fmt:
            errors.append(f"{rel}: missing Format field")

        testing_status = extract_field(text, "Model testing status")
        if testing_status not in valid_statuses:
            errors.append(f"{rel}: invalid Model testing status '{testing_status}' (allowed: {sorted(valid_statuses)})")

    if errors:
        print(f"METADATA VALIDATION FAILED ({len(errors)} error(s)):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"Metadata OK: {len(concept_files)} concept(s) validated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

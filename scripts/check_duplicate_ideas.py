#!/usr/bin/env python3
"""Check for duplicate Concept IDs and duplicate or highly similar concept titles."""

import difflib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SIMILARITY_THRESHOLD = 0.85


def main() -> int:
    errors: list[str] = []
    seen_ids: dict[str, pathlib.Path] = {}
    titles: list[tuple[str, pathlib.Path]] = []

    concept_files = sorted((ROOT / "categories").glob("*/ideas/*/README.md"))
    for md in concept_files:
        text = md.read_text(encoding="utf-8")
        rel = md.relative_to(ROOT)

        first_line = text.splitlines()[0].strip() if text.splitlines() else ""
        m = re.match(r"^#\s+([A-Z]{2}-\d{3}):\s+(.+)$", first_line)
        if not m:
            errors.append(f"{rel}: H1 title must match '# <CODE>-<NNN>: <Title>'")
            continue

        cid, title = m.group(1), m.group(2).strip()
        if cid in seen_ids:
            errors.append(f"Duplicate Concept ID {cid}: {seen_ids[cid]} and {rel}")
        else:
            seen_ids[cid] = rel

        norm_title = title.lower()
        for prev_title, prev_path in titles:
            ratio = difflib.SequenceMatcher(None, norm_title, prev_title).ratio()
            if ratio >= SIMILARITY_THRESHOLD:
                errors.append(
                    f"Highly similar titles ({ratio:.2f}): '{title}' ({rel}) vs '{prev_title}' ({prev_path})"
                )
        titles.append((norm_title, rel))

    if errors:
        print(f"DUPLICATE CHECK FAILED ({len(errors)} issue(s)):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"Duplicate check OK: {len(concept_files)} unique concept(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

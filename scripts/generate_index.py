#!/usr/bin/env python3
"""Generate data/library-index.json and data/progress.json from category concept files."""

import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def extract_field(text: str, label: str) -> str:
    match = re.search(rf"^{re.escape(label)}:\s*(.+)$", text, flags=re.MULTILINE)
    return match.group(1).strip() if match else ""


def build_index() -> tuple[dict, dict]:
    categories = json.loads((ROOT / "data" / "categories.json").read_text(encoding="utf-8"))["categories"]
    concepts: list[dict] = []
    category_progress: list[dict] = []

    total_completed = 0
    total_tested = 0

    for cat in categories:
        ideas_dir = ROOT / "categories" / cat["slug"] / "ideas"
        cat_completed = 0
        cat_tested = 0
        for md in sorted(ideas_dir.glob("*/README.md")):
            text = md.read_text(encoding="utf-8")
            first_line = text.splitlines()[0].strip() if text.splitlines() else ""
            m = re.match(r"^#\s+([A-Z]{2}-\d{3}):\s+(.+)$", first_line)
            cid = m.group(1) if m else extract_field(text, "Concept ID")
            title = m.group(2).strip() if m else md.stem

            testing_status = extract_field(text, "Model testing status")
            prompt_status = extract_field(text, "Prompt status")
            if prompt_status.lower() == "completed":
                cat_completed += 1
            if testing_status.lower() == "tested":
                cat_tested += 1

            concepts.append({
                "id": cid,
                "title": title,
                "category_id": cat["id"],
                "category_slug": cat["slug"],
                "subcategory": extract_field(text, "Subcategory"),
                "duration": extract_field(text, "Duration"),
                "difficulty": extract_field(text, "Difficulty"),
                "format": extract_field(text, "Format"),
                "prompt_status": prompt_status,
                "model_testing_status": testing_status,
                "path": md.relative_to(ROOT).as_posix(),
            })

        total_completed += cat_completed
        total_tested += cat_tested
        category_progress.append({
            "id": cat["id"],
            "code": cat["code"],
            "slug": cat["slug"],
            "name": cat["name"],
            "target": 100,
            "completed": cat_completed,
            "tested": cat_tested,
        })

    index_data = {
        "version": "0.1.0",
        "total_concepts": len(concepts),
        "concepts": concepts,
    }
    progress_data = {
        "version": "0.1.0",
        "target_total": 5000,
        "ideas_completed": len(concepts),
        "prompts_completed": total_completed,
        "prompts_tested": total_tested,
        "categories": category_progress,
    }
    return index_data, progress_data


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Verify existing index files match generated output.")
    args = parser.parse_args()

    index_data, progress_data = build_index()
    index_path = ROOT / "data" / "library-index.json"
    progress_path = ROOT / "data" / "progress.json"

    index_json = json.dumps(index_data, indent=2) + "\n"
    progress_json = json.dumps(progress_data, indent=2) + "\n"

    if args.check:
        if not index_path.exists() or not progress_path.exists():
            print("Index files missing. Run python scripts/generate_index.py")
            return 1
        if index_path.read_text(encoding="utf-8") != index_json or progress_path.read_text(encoding="utf-8") != progress_json:
            print("Index files are out of date. Run python scripts/generate_index.py")
            return 1
        print("Index files are up to date.")
        return 0

    index_path.write_text(index_json, encoding="utf-8")
    progress_path.write_text(progress_json, encoding="utf-8")
    print(f"Generated data/library-index.json ({index_data['total_concepts']} concepts) and data/progress.json.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

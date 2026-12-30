#!/usr/bin/env python3
"""Validate repository structure, 50 categories, and required sections in concept files."""

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

REQUIRED_SECTIONS = [
    "## Creative Idea",
    "## Creative Objective",
    "## Why This Concept Works",
    "## Visual Hook",
    "## Required References",
    "## Expected Production Requirements",
    "## Production Assets Summary",
    "## Prompt Files Directory",
    "## Scene Breakdown",
    "## Main Production Prompt",
    "### A. Video Objective",
    "### B. Visual Style",
    "### C. Subject Description & Acting Task",
    "### D. Environment, Physical Geography & Prop Continuity",
    "### E. Cinematography",
    "### F. Lighting",
    "### G. Motion, Physics & Action Timing",
    "### H. Audio",
    "### I. Ending",
    "### J. Negative Instructions & Continuity Lock",
    "## Happy Wan Prompt",
    "## Seedance Prompt",
    "## Kling Prompt",
    "## How to Generate",
    "## Prompt Engineering Breakdown",
    "## Recommended Settings",
    "## Common Mistakes",
    "## Improvement Tips",
    "## Research References",
    "## Quality Status",
]


def main() -> int:
    errors: list[str] = []

    cats_file = ROOT / "data" / "categories.json"
    if not cats_file.exists():
        print("ERROR: data/categories.json is missing.")
        return 1

    categories = json.loads(cats_file.read_text(encoding="utf-8"))["categories"]
    if len(categories) != 50:
        errors.append(f"Expected exactly 50 categories in data/categories.json, found {len(categories)}.")

    concept_count = 0
    for cat in categories:
        cat_dir = ROOT / "categories" / cat["slug"]
        if not cat_dir.is_dir():
            errors.append(f"Missing category directory: {cat_dir.relative_to(ROOT)}")
            continue
        for req in ["README.md", "references.md", "ideas", "prompts", "examples"]:
            if not (cat_dir / req).exists():
                errors.append(f"Missing {req} in {cat_dir.relative_to(ROOT)}")

        ideas_dir = cat_dir / "ideas"
        if ideas_dir.is_dir():
            for idea_dir in sorted(p for p in ideas_dir.iterdir() if p.is_dir()):
                concept_count += 1
                md = idea_dir / "README.md"
                if not md.exists():
                    errors.append(f"{idea_dir.relative_to(ROOT)}: missing README.md")
                    continue
                text = md.read_text(encoding="utf-8")
                for section in REQUIRED_SECTIONS:
                    if section not in text:
                        errors.append(f"{md.relative_to(ROOT)}: missing required section '{section}'")
                if not list((idea_dir / "prompts" / "character-sheets").glob("*.md")):
                    errors.append(f"{idea_dir.relative_to(ROOT)}: missing prompts/character-sheets/*.md")
                if not list((idea_dir / "prompts" / "location").glob("*.md")):
                    errors.append(f"{idea_dir.relative_to(ROOT)}: missing prompts/location/*.md")
                if not list((idea_dir / "prompts" / "scenes").glob("*.md")):
                    errors.append(f"{idea_dir.relative_to(ROOT)}: missing prompts/scenes/*.md")

    skills_dir = ROOT / "skills"
    if not skills_dir.is_dir() or not list(skills_dir.glob("*/SKILL.md")):
        errors.append("No SKILL.md files found under skills/.")
    else:
        for skill in sorted(skills_dir.glob("*/SKILL.md")):
            text = skill.read_text(encoding="utf-8")
            if not text.startswith("---\n"):
                errors.append(f"{skill.relative_to(ROOT)}: missing YAML frontmatter.")

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} error(s)):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"Library structure OK: {len(categories)} categories, {concept_count} concept(s) validated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

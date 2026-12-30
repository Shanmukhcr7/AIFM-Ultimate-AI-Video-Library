#!/usr/bin/env python3
"""Convert flat concept .md files into per-idea folders:
categories/<cat>/ideas/<ID>-<slug>/
  README.md
  prompts/
    character-sheets/character-sheet.md
    location/location-sheet.md
    scenes/scene-01.md, scene-02.md, ...
"""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def extract_section(text: str, heading: str) -> str:
    m = re.search(rf"^{re.escape(heading)}\s*\n(.*?)(?=^## |\Z)", text, re.MULTILINE | re.DOTALL)
    return m.group(1).strip() if m else ""


def remove_section(text: str, heading: str) -> str:
    return re.sub(rf"^{re.escape(heading)}\s*\n.*?(?=^## |\Z)", "", text, flags=re.MULTILINE | re.DOTALL).strip() + "\n"


def convert_concept(md_path: pathlib.Path) -> bool:
    text = md_path.read_text(encoding="utf-8")
    first_line = text.splitlines()[0].strip() if text.splitlines() else ""
    title_text = first_line.lstrip("# ").strip()

    idea_dir = md_path.parent / md_path.stem
    char_dir = idea_dir / "prompts" / "character-sheets"
    loc_dir = idea_dir / "prompts" / "location"
    scenes_dir = idea_dir / "prompts" / "scenes"

    char_dir.mkdir(parents=True, exist_ok=True)
    loc_dir.mkdir(parents=True, exist_ok=True)
    scenes_dir.mkdir(parents=True, exist_ok=True)

    char_content = extract_section(text, "## Character Sheet Prompt")
    loc_content = extract_section(text, "## Location Sheet Prompt")
    scenes_content = extract_section(text, "## Scene-by-Scene Production Prompts")
    wan_prompt = extract_section(text, "## Happy Wan Prompt")
    seed_prompt = extract_section(text, "## Seedance Prompt")
    kling_prompt = extract_section(text, "## Kling Prompt")

    # Write Character Sheet file
    (char_dir / "character-sheet.md").write_text(
        f"# Character Sheet Prompt — {title_text}\n\n{char_content}\n",
        encoding="utf-8",
    )

    # Write Location Sheet file
    (loc_dir / "location-sheet.md").write_text(
        f"# Location Sheet Prompt — {title_text}\n\n{loc_content}\n",
        encoding="utf-8",
    )

    # Split Scene-by-Scene into individual scene-01.md, scene-02.md, ...
    scene_parts = re.split(r"(?m)^### (Scene \d+ Prompt[^\n]*)$", scenes_content)
    scene_links = []
    if len(scene_parts) > 1:
        for i in range(1, len(scene_parts), 2):
            s_heading = scene_parts[i].strip()
            s_body = scene_parts[i + 1].strip()
            m_num = re.search(r"Scene\s*(\d+)", s_heading)
            s_num = int(m_num.group(1)) if m_num else (i // 2 + 1)
            fname = f"scene-{s_num:02d}.md"
            scene_md = (
                f"# {s_heading} — {title_text}\n\n"
                f"{s_body}\n\n"
                "---\n\n"
                "## Model-Specific Scene Adaptations\n\n"
                f"### Happy Wan\n{wan_prompt}\n\n"
                f"### Seedance\n{seed_prompt}\n\n"
                f"### Kling\n{kling_prompt}\n"
            )
            (scenes_dir / fname).write_text(scene_md, encoding="utf-8")
            scene_links.append(f"- [{s_heading}](prompts/scenes/{fname})")
    else:
        (scenes_dir / "scene-01.md").write_text(
            f"# Scene 1 Prompt — {title_text}\n\n{scenes_content}\n",
            encoding="utf-8",
        )
        scene_links.append("- [Scene 1 Prompt](prompts/scenes/scene-01.md)")

    # Build clean Idea README.md with Prompt Files Directory links
    readme_text = text
    readme_text = remove_section(readme_text, "## Character Sheet Prompt")
    readme_text = remove_section(readme_text, "## Location Sheet Prompt")
    readme_text = remove_section(readme_text, "## Scene-by-Scene Production Prompts")

    prompt_index_block = (
        "## Prompt Files Directory\n\n"
        "- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)\n"
        "- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)\n"
        "- **Scene-by-Scene Prompts:**\n"
        + "\n".join(f"  {lnk}" for lnk in scene_links)
    )
    readme_text = readme_text.replace("## Scene Breakdown", f"{prompt_index_block}\n\n## Scene Breakdown", 1)

    (idea_dir / "README.md").write_text(readme_text.strip() + "\n", encoding="utf-8")
    md_path.unlink()
    return True


def main() -> int:
    converted = 0
    for md in sorted((ROOT / "categories").glob("*/ideas/*.md")):
        if convert_concept(md):
            converted += 1
    print(f"Restructured {converted} concept(s) into per-idea folders.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

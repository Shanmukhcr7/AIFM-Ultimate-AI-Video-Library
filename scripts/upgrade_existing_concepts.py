#!/usr/bin/env python3
"""Upgrade all concept markdown files to include Production Assets Summary,
Character Sheet Prompt, Location Sheet Prompt, and Scene-by-Scene Production Prompts
modeled on Prompting_Methods.docx.
"""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def extract_section(text: str, heading: str) -> str:
    pattern = re.compile(
        rf"^{re.escape(heading)}\s*\n(.*?)(?=^## |\Z)",
        re.MULTILINE | re.DOTALL,
    )
    m = pattern.search(text)
    return m.group(1).strip() if m else ""


def extract_subsection(text: str, heading_prefix: str) -> str:
    pattern = re.compile(
        rf"^{re.escape(heading_prefix)}[^\n]*\n(.*?)(?=^### |^## |\Z)",
        re.MULTILINE | re.DOTALL,
    )
    m = pattern.search(text)
    return m.group(1).strip() if m else ""


def extract_ref_line(req_refs: str, token: str) -> str:
    for line in req_refs.splitlines():
        if token in line:
            cleaned = re.sub(r"^[\s\-*]+", "", line)
            cleaned = re.sub(rf"`?{re.escape(token)}`?\s*[:\-–—]?\s*", "", cleaned)
            return cleaned.strip()
    return ""


def parse_scenes(scene_breakdown: str, total_duration: str) -> list[dict[str, str]]:
    scenes: list[dict[str, str]] = []
    # Pattern 1: - **Scene 1 (0–8s):** description
    p1 = re.compile(
        r"[-*]\s*\*\*Scene\s*(\d+)\s*\(([^)]+)\)\s*:?\*\*\s*(.+?)(?=\n[-*]\s*\*\*Scene|\Z)",
        re.DOTALL,
    )
    for m in p1.finditer(scene_breakdown):
        scenes.append(
            {
                "num": m.group(1),
                "time": m.group(2).strip(),
                "desc": " ".join(m.group(3).strip().split()),
            }
        )
    if scenes:
        return scenes

    # Pattern 2: Scene 1 (`0–5s`) or Scene 1:
    p2 = re.compile(
        r"Scene\s*(\d+)\s*(?:\(([^)]+)\))?\s*:?\s*\n?(.*?)(?=\nScene\s*\d+|\Z)",
        re.DOTALL,
    )
    for m in p2.finditer(scene_breakdown):
        desc = " ".join(m.group(3).strip().split())
        if desc:
            scenes.append(
                {
                    "num": m.group(1),
                    "time": (m.group(2) or f"Segment {m.group(1)}").strip("` "),
                    "desc": desc,
                }
            )
    if scenes:
        return scenes

    # Fallback single scene
    return [
        {
            "num": "1",
            "time": f"0.00–{total_duration}",
            "desc": " ".join(scene_breakdown.split()) or "Full continuous sequence.",
        }
    ]


def build_assets_summary(
    has_person: bool,
    person_desc: str,
    location_desc: str,
    product_desc: str,
    outfit_desc: str,
    scenes: list[dict[str, str]],
) -> str:
    char_line = (
        f"1 primary on-camera character (`@PERSON_REFERENCE` — {person_desc or 'lead creator/talent'})"
        if has_person
        else "0 human characters (product/environment-focused visual storytelling)"
    )
    loc_line = f"1 primary location (`@LOCATION_REFERENCE` — {location_desc or 'controlled production set'})"
    props = []
    if product_desc:
        props.append(f"`@PRODUCT_REFERENCE` ({product_desc})")
    if outfit_desc:
        props.append(f"`@OUTFIT_REFERENCE` ({outfit_desc})")
    prop_line = "; ".join(props) if props else "Minimal scene-appropriate practical props only"

    return (
        "## Production Assets Summary\n\n"
        f"- **Characters Required:** {char_line}\n"
        f"- **Locations Required:** {loc_line}\n"
        f"- **Props / Products Required:** {prop_line}\n"
        f"- **Total Scenes Required:** {len(scenes)} scene(s) "
        + "("
        + ", ".join(f"Scene {s['num']}: {s['time']}" for s in scenes)
        + ")"
    )


def build_character_sheet_prompt(
    has_person: bool,
    person_desc: str,
    outfit_desc: str,
    product_desc: str,
    style_text: str,
    subject_text: str,
) -> str:
    if not has_person:
        hero = product_desc or subject_text or "Hero commercial product"
        return (
            "## Character Sheet Prompt\n\n"
            "> **Purpose:** This concept is product/environment-driven without a human lead. "
            "Generate a clean 3-panel 16:9 **Hero Object / Product Turnaround Sheet** (`@PRODUCT_REFERENCE`) "
            "before generating any video scenes.\n\n"
            f"ONE WIDE 16:9 PRODUCT TURNAROUND SHEET containing THREE views of the exact same hero subject ({hero}) "
            "arranged across a single continuous seamless mid-grey studio backdrop (`#8D8F91` wall blending smoothly into `#7A7C7E` floor), "
            "with NO panel borders, NO dividing lines, and NO studio equipment anywhere in frame:\n"
            "- **LEFT THIRD:** Straight-on front hero view at eye level, showing exact silhouette, surface finish, and typography/proportions.\n"
            "- **CENTER THIRD:** 45-degree three-quarter side profile at identical scale and ground line, revealing depth, edges, and hardware.\n"
            "- **RIGHT THIRD:** Rear/detail close-up crop highlighting material grain, seams, and physical craftsmanship.\n"
            f"- **MATERIAL & STYLE LOCK:** {style_text or 'Photorealistic commercial product photography, crisp specular roll-off, zero CGI plastic sheen.'} "
            "Soft 360-degree tent lighting with neutral white balance, 85mm rectilinear macro-normal lens at f/8, razor-sharp focus across all three views."
        )

    wardrobe = outfit_desc or "clean, fitted contemporary wardrobe matching the concept aesthetic"
    talent = person_desc or "the primary creator/presenter"
    return (
        "## Character Sheet Prompt\n\n"
        "> **Purpose:** Generate a clean 3-panel 16:9 `@PERSON_REFERENCE` character sheet first so facial identity, "
        "build, hair, and `@OUTFIT_REFERENCE` stay 100% locked across every scene.\n\n"
        f"ONE WIDE 16:9 CHARACTER SHEET containing THREE panels of the exact same person ({talent}), "
        "arranged across ONE continuous seamless mid-grey studio backdrop (`#8D8F91` backdrop blending smoothly into `#7A7C7E` floor) "
        "with NO panel borders, NO dividing lines, NO frames, and NO studio equipment (no softboxes, stands, lamps, or cables) anywhere in the image:\n"
        "- **LEFT HALF (TWO FULL-LENGTH FIGURES SIDE BY SIDE, SAME HEIGHT & GROUND LINE):**\n"
        "  1. **FRONT FULL-BODY VIEW:** Standing squarely facing camera, weight even on both feet hip-width apart, arms relaxed at sides, hands open and empty. "
        "**ERASE THE FACE** on this front full-body figure and leave a smooth, blank, softly blurred oval in neutral muted skin tone with NO eyes, nose, or mouth—so the right-half portrait is the sole facial identity reference.\n"
        "  2. **BACK FULL-BODY VIEW:** Turned 180 degrees away from camera at identical scale, showing the back of the hairstyle, collar, shoulders, and full garment continuity.\n"
        "- **RIGHT HALF (ONE LARGE TIGHT HEAD-AND-SHOULDERS PORTRAIT):**\n"
        "  3. **PORTRAIT CLOSE-UP:** Cropped from just above the crown down to mid-chest, filling the full height of the right half. "
        f"Preserve exact facial proportions, natural skin pores, eye shape, jawline, and hairstyle from `{talent}`. Neutral, composed expression with relaxed lips and direct eye contact into the lens.\n"
        f"- **WARDROBE (`@OUTFIT_REFERENCE`):** {wardrobe}. Realistic textile weave, natural seams, clean fit, zero extra logos or clutter. Hands empty.\n"
        f"- **LIGHTING, OPTICS & COLOR:** Soft, even 360-degree tent lighting with neutral white balance, gentle shadow falloff (`#5E6660` shadow tint, `#E8D9C3` highlight warmth), "
        f"50mm lens at f/5.6 for the full-body panels from hip height, short telephoto portrait lens at eye level for the portrait panel. {style_text}"
    )


def build_location_sheet_prompt(
    location_desc: str,
    env_text: str,
    lighting_text: str,
    style_text: str,
    is_vertical: bool,
) -> str:
    aspect = "9:16" if is_vertical else "16:9"
    loc = location_desc or env_text or "clean, realistic production environment"
    return (
        "## Location Sheet Prompt\n\n"
        "> **Purpose:** Generate an empty, clean `@LOCATION_REFERENCE` set still captured moments before talent enters, "
        "locking architecture, materials, stationary props, and light.\n\n"
        f"A straight-on, eye-level wide architectural still in {aspect} of the empty set: {loc}. "
        f"**SPATIAL LAYOUT & SURFACES:** {env_text or loc} Every prop rests completely stationary in its assigned position; zero people, zero moving pets, zero stray cables, and zero readable accidental text or watermarks. "
        f"**OPTICS & PERSPECTIVE:** Shot on a 28mm–35mm full-frame-equivalent rectilinear lens with straight verticals, natural perspective, and deep clarity across foreground and background (no anamorphic stretch or lens flare streaks). "
        f"**LIGHTING & PALETTE:** {lighting_text or 'Natural directional window key light from camera-left balanced by soft ambient interior bounce fill.'} "
        f"**LOOK & GRADE:** {style_text or 'Photorealistic commercial production still with organic texture, natural contrast, and clean highlights.'} "
        'HEX PALETTE ANCHORS: `["#EFE9DD", "#C9A97A", "#6B5F55", "#2E2A28"]`.'
    )


def build_scene_by_scene_prompts(
    scenes: list[dict[str, str]],
    has_person: bool,
    product_desc: str,
    outfit_desc: str,
    location_desc: str,
    style_text: str,
    subject_text: str,
    env_text: str,
    cine_text: str,
    light_text: str,
    motion_text: str,
    audio_text: str,
    neg_text: str,
) -> str:
    blocks = ["## Scene-by-Scene Production Prompts"]
    for idx, scene in enumerate(scenes):
        s_num = scene["num"]
        s_time = scene["time"]
        s_desc = scene["desc"]
        is_first = idx == 0

        refs = []
        if not is_first:
            refs.append(
                "- `@PREVIOUS_SCENE_LAST_FRAME` (Scene "
                + str(int(s_num) - 1)
                + " end frame): **PRIMARY CONTINUITY LOCK** — preserve exact opening composition, lighting, wardrobe, and prop placement with zero visual jump."
            )
        if has_person:
            refs.append(
                "- `@PERSON_REFERENCE`: Primary facial identity, natural proportions, and expression lock (do not inherit studio grey sheet backdrop)."
            )
        if outfit_desc:
            refs.append(f"- `@OUTFIT_REFERENCE`: Exact wardrobe lock ({outfit_desc}).")
        refs.append(
            f"- `@LOCATION_REFERENCE`: Architectural layout, surface materials, and palette lock ({location_desc or 'established set'}; camera framing comes from this prompt)."
        )
        if product_desc:
            refs.append(f"- `@PRODUCT_REFERENCE`: Hero product geometry, finish, and label lock ({product_desc}).")

        acting_block = (
            "**ACTING TASK:**\n"
            f"- **DIRECTION:** Execute Scene {s_num} ({s_desc}) naturally with zero awareness of a camera crew.\n"
            "- **MOTIVE:** Communicate a genuine, lived-in human experience that earns viewer trust immediately.\n"
            "- **GOAL:** Deliver the exact visual beat and spoken/physical payoff cleanly within the shot window.\n"
            "- **OBSTACLE:** Viewer skepticism—any exaggerated acting, rushed gesture, or stiff posture breaks authenticity.\n"
            "- **TACTIC:** Maintain grounded, conversational eye contact (or task-focused gaze), natural blink cadence, and deliberate micro-movements. "
            "(Safety: gaze always engaged—never a frozen, glassy stare.)"
            if has_person
            else "**SUBJECT & MOTION TASK:**\n"
            f"- **PRIMARY ACTION:** Execute Scene {s_num} ({s_desc}) with realistic physical weight, inertia, and micro-detail."
        )

        block = (
            f"\n### Scene {s_num} Prompt (`{s_time}`)\n\n"
            "**ACTIVE REFERENCES & PRIORITY:**\n"
            + "\n".join(refs)
            + "\n\n**PHYSICAL GEOGRAPHY & PROP CONTINUITY:**\n"
            + (env_text or "Maintain fixed spatial positions for subject, furniture, and hero props throughout the cut.")
            + "\n\n**VISUAL STYLE, OPTICS & LIGHTING:**\n"
            + f"{style_text or 'Photorealistic 24fps live-action commercial look with 180-degree shutter feel and organic texture.'} "
            + f"Camera/Optics: {cine_text or 'Locked or smooth deliberate cinema framing.'} "
            + f"Lighting: {light_text or 'Consistent directional key light with natural bounce fill.'}\n\n"
            + acting_block
            + "\n\n**ACTION TIMING & SHOT LIST:**\n"
            + f"- **{s_time} — SCENE {s_num} BEAT:** {s_desc}\n"
            + f"- **MOTION PROGRESSION:** {motion_text or 'Controlled, physically believable movement matching the exact timing window.'}\n"
            + f"- **END STATE:** Clean, stable composition at `{s_time.split('–')[-1] if '–' in s_time else 'end of shot'}` ready for "
            + ("a hard editorial cut / `@PREVIOUS_SCENE_LAST_FRAME` handoff to the next scene." if idx < len(scenes) - 1 else "final hold and clean post-production end-card placement.")
            + "\n\n**PHYSICS & CONTINUITY LOCK:**\n"
            + (neg_text or "Maintain exact facial identity, five-finger hand anatomy, rigid prop geometry, consistent lighting, and zero unintended text or watermarks.")
            + "\n\n**AUDIO — RAW PRODUCTION SOUND:**\n"
            + (audio_text or "Clean close-mic production sound and natural room tone only. No unintended background music or generated subtitles.")
        )
        blocks.append(block)

    return "\n".join(blocks)


def upgrade_file(md_path: pathlib.Path) -> bool:
    text = md_path.read_text(encoding="utf-8")
    if "## Production Assets Summary" in text and "## Character Sheet Prompt" in text and "## Scene-by-Scene Production Prompts" in text:
        return False

    # Metadata
    dur_m = re.search(r"^Duration:\s*(.+)$", text, re.MULTILINE)
    total_duration = dur_m.group(1).strip() if dur_m else "15 seconds"
    plat_m = re.search(r"^Recommended Platform:\s*(.+)$", text, re.MULTILINE)
    plat = plat_m.group(1) if plat_m else ""
    is_vertical = "9:16" in text or "Reels" in plat or "TikTok" in plat or "Shorts" in plat

    req_refs = extract_section(text, "## Required References")
    scene_breakdown = extract_section(text, "## Scene Breakdown")
    main_prompt = extract_section(text, "## Main Production Prompt")

    has_person = "@PERSON_REFERENCE" in text
    person_desc = extract_ref_line(req_refs, "@PERSON_REFERENCE")
    location_desc = extract_ref_line(req_refs, "@LOCATION_REFERENCE")
    product_desc = extract_ref_line(req_refs, "@PRODUCT_REFERENCE")
    outfit_desc = extract_ref_line(req_refs, "@OUTFIT_REFERENCE")

    style_text = extract_subsection(main_prompt, "### B.")
    subject_text = extract_subsection(main_prompt, "### C.")
    env_text = extract_subsection(main_prompt, "### D.")
    cine_text = extract_subsection(main_prompt, "### E.")
    light_text = extract_subsection(main_prompt, "### F.")
    motion_text = extract_subsection(main_prompt, "### G.")
    audio_text = extract_subsection(main_prompt, "### H.")
    neg_text = extract_subsection(main_prompt, "### J.")

    scenes = parse_scenes(scene_breakdown, total_duration)

    assets_summary = build_assets_summary(has_person, person_desc, location_desc, product_desc, outfit_desc, scenes)
    char_prompt = build_character_sheet_prompt(has_person, person_desc, outfit_desc, product_desc, style_text, subject_text)
    loc_prompt = build_location_sheet_prompt(location_desc, env_text, light_text, style_text, is_vertical)
    scene_prompts = build_scene_by_scene_prompts(
        scenes, has_person, product_desc, outfit_desc, location_desc,
        style_text, subject_text, env_text, cine_text, light_text, motion_text, audio_text, neg_text
    )

    # Insert Assets Summary, Character Sheet Prompt, Location Sheet Prompt right before ## Scene Breakdown
    # and Scene-by-Scene Production Prompts right before ## Main Production Prompt
    insertion_pre_scenes = f"{assets_summary}\n\n{char_prompt}\n\n{loc_prompt}\n\n"
    new_text = text.replace("## Scene Breakdown", insertion_pre_scenes + "## Scene Breakdown", 1)
    new_text = new_text.replace("## Main Production Prompt", f"{scene_prompts}\n\n## Main Production Prompt", 1)

    if new_text == text:
        return False

    md_path.write_text(new_text, encoding="utf-8")
    return True


def main() -> int:
    upgraded = 0
    total = 0
    for md in sorted((ROOT / "categories").glob("*/ideas/*.md")):
        total += 1
        if upgrade_file(md):
            upgraded += 1
    print(f"Upgraded {upgraded}/{total} concept files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

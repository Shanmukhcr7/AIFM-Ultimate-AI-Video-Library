#!/usr/bin/env python3
"""Rewrite all 455 concept character-sheets, location-sheets, and 670 scene files
into the exact deep, universal Prompting_Methods.docx style:
- One big universal production-grade prompt per scene (no separate Happy Wan / Seedance / Kling sections in scene files)
- Clean, rich Character Sheet & Location Sheet prompts without boilerplate artifacts.
"""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def extract_field(text: str, label: str) -> str:
    m = re.search(rf"^{re.escape(label)}:\s*(.+)$", text, flags=re.MULTILINE)
    return m.group(1).strip() if m else ""


def extract_section(text: str, heading: str) -> str:
    m = re.search(rf"^{re.escape(heading)}\s*\n(.*?)(?=^## |\Z)", text, re.MULTILINE | re.DOTALL)
    return m.group(1).strip() if m else ""


def extract_subsection(text: str, prefix: str) -> str:
    m = re.search(rf"^{re.escape(prefix)}[^\n]*\n(.*?)(?=^### |^## |\Z)", text, re.MULTILINE | re.DOTALL)
    return m.group(1).strip() if m else ""


def clean_sentence(s: str) -> str:
    s = " ".join(s.strip().split())
    s = s.rstrip(".")
    return s


def extract_ref_line(req_refs: str, token: str) -> str:
    for line in req_refs.splitlines():
        if token in line:
            cleaned = re.sub(r"^[\s\-*]+", "", line)
            cleaned = re.sub(rf"`?{re.escape(token)}`?\s*[:\-–—]?\s*", "", cleaned)
            return clean_sentence(cleaned)
    return ""


def rewrite_character_sheet(
    char_path: pathlib.Path,
    title_text: str,
    has_person: bool,
    person_desc: str,
    outfit_desc: str,
    product_desc: str,
    style_text: str,
    subject_text: str,
) -> None:
    style_clean = clean_sentence(style_text) or "Photorealistic live-action commercial photography with natural skin pores and crisp textile weave"
    if not has_person:
        hero = clean_sentence(product_desc or subject_text or "the hero commercial product")
        content = (
            f"# Character / Hero Object Sheet Prompt — {title_text}\n\n"
            f"ONE WIDE 16:9 HERO OBJECT TURNAROUND SHEET containing THREE views of {hero}, "
            "arranged across ONE continuous seamless mid-grey studio backdrop (`#8D8F91` wall blending smoothly into `#7A7C7E` floor) "
            "with NO panel borders, NO dividing lines, NO frames, and NO studio equipment (no softboxes, umbrellas, lamps, stands, reflectors, or cables) anywhere in the image.\n\n"
            "COMPOSITION:\n"
            "1. LEFT THIRD — STRAIGHT-ON FRONT HERO VIEW: eye-level rectilinear shot showing the exact frontal silhouette, label typography, proportions, and surface finish.\n"
            "2. CENTER THIRD — 45-DEGREE THREE-QUARTER PROFILE: identical scale and ground line, revealing depth, bevels, hardware, and side contours.\n"
            "3. RIGHT THIRD — TIGHT MATERIAL & DETAIL CLOSE-UP: macro crop highlighting surface texture, seams, brushed metal or glass refraction, and physical craftsmanship.\n\n"
            f"MATERIAL, LIGHTING & OPTICS:\n"
            f"{style_clean}. Soft, even, neutral 360-degree tent lighting reaching the subject from every side at once with soft-edged contact shadows beneath (`#5E6660` shadow tint, `#E8D9C3` highlight warmth). "
            "Shot on an 85mm rectilinear lens at f/8 with razor-sharp focus across all three views."
        )
    else:
        talent = clean_sentence(person_desc or "the primary creator/presenter")
        wardrobe = clean_sentence(outfit_desc or "clean, fitted contemporary wardrobe matching the concept")
        subj = clean_sentence(subject_text)
        content = (
            f"# Character Sheet Prompt — {title_text}\n\n"
            "ONE WIDE 16:9 CHARACTER SHEET containing THREE panels of the exact same person, arranged across ONE continuous seamless mid-grey studio backdrop "
            "(`#8D8F91` backdrop blending smoothly into `#7A7C7E` floor) with NO panel borders, NO dividing lines, NO frames, and NO studio equipment "
            "(no softboxes, umbrellas, lamps, stands, reflectors, or cables) anywhere in the image. Every corner of the frame is clean empty backdrop.\n\n"
            "COMPOSITION — read carefully, the three panels are NOT the same size:\n"
            "The LEFT HALF of the frame holds TWO full-length figures standing side by side, evenly spaced, both the same height and the same scale, "
            "both pairs of feet on exactly the same ground line, each running from near the top edge to near the bottom edge of the image:\n"
            "1. FRONT FULL-BODY VIEW: body facing the camera straight on, head facing the camera, weight even on both feet hip-width apart, spine straight, shoulders level, arms relaxed at sides, hands open and empty. "
            "**ERASE THE FACE** on this front full-body figure and leave a smooth, blank, softly blurred oval in neutral muted skin tone with NO eyes, nose, or mouth—so the right-half portrait is the sole facial reference.\n"
            "2. BACK FULL-BODY VIEW: turned 180 degrees away from camera at identical scale, showing the back of the hairstyle, neckline, shoulders, and full garment continuity.\n\n"
            "The RIGHT HALF of the frame holds ONE large tight head-and-shoulders CLOSE-UP PORTRAIT of the same person, facing the camera squarely, "
            "cropped from just above the crown down to mid-chest only, filling the full height of the right half.\n\n"
            f"SUBJECT & FACE:\n"
            f"Primary identity: {talent}. {subj}. Maintain exact facial proportions, forehead height, eye shape, nose structure, natural cheek volume, jawline, and hairstyle across all panels. "
            "Neutral, composed expression with relaxed lips and direct gaze into the lens in the portrait panel.\n\n"
            f"WARDROBE (`@OUTFIT_REFERENCE`):\n"
            f"{wardrobe}. Realistic textile weave, accurate seams, natural drape, and clean footwear continuous between front and back views. Keep hands empty and free of extra props.\n\n"
            "LIGHT, COLOR & CAMERA:\n"
            "Soft, even, neutral 360-degree tent lighting with barely present soft-edged contact shadows (`#5E6660` shadow tint, `#E8D9C3` highlight warmth). "
            "Neutral white balance, natural skin pores, never plastic or over-smoothed. Full-body panels photographed from hip height with a 50mm lens at f/5.6; "
            f"portrait panel photographed at eye level with a short telephoto portrait lens. {style_clean}."
        )
    char_path.write_text(content + "\n", encoding="utf-8")


def rewrite_location_sheet(
    loc_path: pathlib.Path,
    title_text: str,
    location_desc: str,
    env_text: str,
    light_text: str,
    style_text: str,
    is_vertical: bool,
) -> None:
    aspect = "9:16" if is_vertical else "16:9"
    loc = clean_sentence(location_desc or env_text or "a clean, realistic commercial production set")
    env_clean = clean_sentence(env_text or loc)
    light_clean = clean_sentence(light_text or "Natural directional daylight from camera-left balanced by soft ambient interior bounce fill")
    style_clean = clean_sentence(style_text or "High-end photorealistic commercial still with natural contrast and tactile surface detail")

    content = (
        f"# Location Sheet Prompt — {title_text}\n\n"
        f"A straight-on, eye-level wide architectural still in {aspect} of the empty set: {loc}, captured moments before talent enters.\n\n"
        f"SPATIAL LAYOUT, ARCHITECTURE & PROPS:\n"
        f"{env_clean}. Every surface material, wall finish, furniture piece, and practical prop sits in its fixed physical position with clean spatial separation. "
        "There are NO human figures, NO moving pets, NO stray cables, and NO readable accidental signage, logos, or watermarks anywhere in frame.\n\n"
        "OPTICS & PERSPECTIVE:\n"
        "Photographed on a 28mm–35mm full-frame-equivalent refined rectilinear lens with straight vertical lines, natural perspective, and crisp deep focus from foreground to background. "
        "Distortion is off, with no anamorphic stretching, no artificial lens flare streaks, and no hazy bloom.\n\n"
        f"LIGHTING & COLOR FOUNDATION:\n"
        f"{light_clean}. Maintain a grounded, natural photographic tonal foundation with controlled highlights, clean shadow detail, and realistic surface reflectance. "
        f"{style_clean}.\n\n"
        'HEX VALUES: `["#EFE9DD", "#C9A97A", "#B8BCC0", "#6B5F55", "#2E2A28"]`.'
    )
    loc_path.write_text(content + "\n", encoding="utf-8")


def rewrite_scene_file(
    scene_path: pathlib.Path,
    scene_idx: int,
    total_scenes: int,
    title_text: str,
    readme_text: str,
    has_person: bool,
    person_desc: str,
    outfit_desc: str,
    location_desc: str,
    product_desc: str,
    is_vertical: bool,
) -> None:
    raw_scene = scene_path.read_text(encoding="utf-8")
    first_line = raw_scene.splitlines()[0].strip() if raw_scene.splitlines() else f"# Scene {scene_idx} Prompt"
    time_m = re.search(r"\(`?([^)`]+)`?\)", first_line)
    s_time = time_m.group(1) if time_m else f"Scene {scene_idx}"

    beat_m = re.search(r"\*\*SCENE\s*\d+\s*BEAT:\*\*\s*(.+)", raw_scene)
    s_desc = clean_sentence(beat_m.group(1)) if beat_m else f"Execute Scene {scene_idx} continuously"

    main_prompt = extract_section(readme_text, "## Main Production Prompt")
    style_text = clean_sentence(extract_subsection(main_prompt, "### B."))
    subject_text = clean_sentence(extract_subsection(main_prompt, "### C."))
    env_text = clean_sentence(extract_subsection(main_prompt, "### D."))
    cine_text = clean_sentence(extract_subsection(main_prompt, "### E."))
    light_text = clean_sentence(extract_subsection(main_prompt, "### F."))
    motion_text = extract_subsection(main_prompt, "### G.").strip()
    audio_text = clean_sentence(extract_subsection(main_prompt, "### H."))
    ending_text = clean_sentence(extract_subsection(main_prompt, "### I."))
    neg_text = clean_sentence(extract_subsection(main_prompt, "### J."))

    aspect = "vertical 9:16" if is_vertical else "widescreen 16:9"

    # Build ACTIVE REFERENCES
    refs = []
    if scene_idx > 1:
        refs.append(
            f"@node/{scene_idx - 1} (@PREVIOUS_SCENE_LAST_FRAME) = SCENE {scene_idx - 1} END FRAME — "
            "Use this image as the direct visual continuity reference for the opening frame. Preserve the exact environment, lighting, camera axis, subject placement, and prop positions without resetting."
        )
    if has_person:
        refs.append(
            f"@PERSON_REFERENCE = TALENT IDENTITY ({person_desc or 'primary presenter'}) — "
            "Preserve exact facial proportions, forehead height, eye shape, nose, jawline, hairstyle, natural skin pores, and body build. Do not inherit studio grey character-sheet backdrop or panel divisions."
        )
    if outfit_desc:
        refs.append(f"@OUTFIT_REFERENCE = WARDROBE LOCK ({outfit_desc}) — Exact garment fabric, fit, neckline, and color throughout.")
    refs.append(
        f"@LOCATION_REFERENCE = SET LOCK ({location_desc or 'established set'}) — "
        "Defines architecture, materials, stationary props, and light only; framing comes from this prompt."
    )
    if product_desc:
        refs.append(
            f"@PRODUCT_REFERENCE = HERO PROP LOCK ({product_desc}) — "
            "Preserve exact geometry, label typography, finish, and proportions throughout."
        )

    acting_section = ""
    if has_person:
        acting_section = (
            "ACTING TASK (character is fully invested in the tactic; the work happens in the eyes):\n"
            f"DIRECTION: Deliver this beat ({s_desc}) as a genuine, unscripted human moment; nobody is aware of a camera crew.\n"
            "MOTIVE: Share a real, hard-earned insight or lived experience that matters personally to the speaker.\n"
            "GOAL: Land the core point cleanly within the shot window so the viewer feels the truth of it.\n"
            "OBSTACLE: Viewer skepticism—any rushed gesture, forced smile, or stiff posture breaks trust immediately.\n"
            "TACTIC: Hold steady, natural eye contact with the lens (or task object), let small thoughts register in the eyes before speaking, and use only deliberate, natural hand and head movements.\n"
            "(Safety: gaze always engaged in the task—never a frozen, glassy, unfocused stare; natural blink cadence continues throughout.)\n\n"
        )

    end_state = ending_text or (
        f"Clean, stable frame at the end of {s_time}, holding exact spatial continuity for the cut to Scene {scene_idx + 1}."
        if scene_idx < total_scenes
        else f"Clean, stable final frame held motionless through the end of {s_time}, leaving clean space for post-production end cards."
    )

    unified = (
        f"# Scene {scene_idx} Universal Production Prompt (`{s_time}`) — {title_text}\n\n"
        f"A photorealistic live-action sequence, {aspect}, 24fps natural motion with 180-degree shutter blur. "
        f"{s_desc}.\n\n"
        "ACTIVE REFERENCES & PRIORITY:\n"
        + "\n".join(refs)
        + "\n\nPHYSICAL GEOGRAPHY & PROP CONTINUITY:\n"
        + f"{env_text or location_desc}. Fixed spatial positions remain constant across the entire shot; stationary props never shift, teleport, or multiply.\n\n"
        + "VISUAL STYLE, OPTICS & LIGHTING:\n"
        + f"{style_text}. Cinematography: {cine_text}. Lighting: {light_text}. "
        + "Natural skin texture with visible pores, realistic fabric weave, authentic reflections, and restrained cinematic color grading.\n\n"
        + acting_section
        + "ACTION TIMING & SHOT LIST:\n"
        + f"{s_time} — {s_desc}.\n"
        + (f"{motion_text}\n" if motion_text else "")
        + f"END STATE: {end_state}.\n\n"
        + "PHYSICS:\n"
        + "Maintain real physical weight, gravity, natural muscle tension, accurate finger contact on props, believable fabric creasing during movement, and smooth breathing through pauses.\n\n"
        + "AUDIO — RAW PRODUCTION SOUND ONLY:\n"
        + f"{audio_text or 'Clean close-mic production dialogue and natural room tone only.'} "
        + "No unintended background music, no narrator, no overlapping speech, no generated subtitles or captions.\n\n"
        + "CONTINUITY LOCK — HOLD FOR THE FULL TIMELINE:\n"
        + f"{neg_text or 'Preserve exact facial identity, five-finger hand anatomy, rigid prop geometry, consistent lighting, and clean frame free of watermarks or unintended text.'}"
    )

    scene_path.write_text(unified + "\n", encoding="utf-8")


def main() -> int:
    count_concepts = 0
    count_scenes = 0
    for readme_path in sorted((ROOT / "categories").glob("*/ideas/*/README.md")):
        count_concepts += 1
        idea_dir = readme_path.parent
        readme_text = readme_path.read_text(encoding="utf-8")
        first_line = readme_text.splitlines()[0].strip()
        title_text = first_line.lstrip("# ").strip()

        plat = extract_field(readme_text, "Recommended Platform")
        is_vertical = "9:16" in readme_text or "Reels" in plat or "TikTok" in plat or "Shorts" in plat

        req_refs = extract_section(readme_text, "## Required References")
        main_prompt = extract_section(readme_text, "## Main Production Prompt")

        has_person = "@PERSON_REFERENCE" in readme_text
        person_desc = extract_ref_line(req_refs, "@PERSON_REFERENCE")
        location_desc = extract_ref_line(req_refs, "@LOCATION_REFERENCE")
        product_desc = extract_ref_line(req_refs, "@PRODUCT_REFERENCE")
        outfit_desc = extract_ref_line(req_refs, "@OUTFIT_REFERENCE")

        style_text = extract_subsection(main_prompt, "### B.")
        subject_text = extract_subsection(main_prompt, "### C.")
        env_text = extract_subsection(main_prompt, "### D.")
        light_text = extract_subsection(main_prompt, "### F.")

        char_file = idea_dir / "prompts" / "character-sheets" / "character-sheet.md"
        if char_file.exists():
            rewrite_character_sheet(
                char_file, title_text, has_person, person_desc, outfit_desc, product_desc, style_text, subject_text
            )

        loc_file = idea_dir / "prompts" / "location" / "location-sheet.md"
        if loc_file.exists():
            rewrite_location_sheet(
                loc_file, title_text, location_desc, env_text, light_text, style_text, is_vertical
            )

        scene_files = sorted((idea_dir / "prompts" / "scenes").glob("scene-*.md"))
        for idx, sf in enumerate(scene_files, start=1):
            count_scenes += 1
            rewrite_scene_file(
                sf, idx, len(scene_files), title_text, readme_text,
                has_person, person_desc, outfit_desc, location_desc, product_desc, is_vertical
            )

    print(f"Deepened {count_concepts} concept(s) and unified {count_scenes} scene prompt(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

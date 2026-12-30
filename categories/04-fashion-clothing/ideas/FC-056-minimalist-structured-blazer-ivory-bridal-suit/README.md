# FC-056: The Tailored Ivory Crepe Bridal Suit Terrace Stride

Category: Fashion and Clothing Advertisements
Subcategory: Modern Bridal & Tailoring
Concept ID: FC-056
Target Audience: Modern brides and minimalist civil-ceremony buyers aged 24–45
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Striding calmly across a sunlit architectural marble terrace (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` wears a razor-tailored ivory wool-silk crepe bridal suit (`@PRODUCT_REFERENCE`), fastening the covered satin button smoothly.

## Creative Objective

Showcase modern bridal tailoring alternative with impeccable drape and crisp lapel roll.

## Why This Concept Works

Architectural ivory bridal suits are one of the fastest-growing modern wedding editorial trends.

## Visual Hook

Modern bridal power—razor-sharp ivory satin shawl lapels and fluid wide-leg crepe trousers gliding effortlessly past tall marble columns.

## Required References

- `@PERSON_REFERENCE`: Bride (`@PERSON_REFERENCE`) with sleek low chignon and minimalist pearl ear-cuff.
- `@PRODUCT_REFERENCE`: Razor-tailored ivory heavyweight wool-silk crepe double-breasted bridal suit (`@PRODUCT_REFERENCE`) with satin shawl lapels and fluid wide-leg trousers.
- `@LOCATION_REFERENCE`: Sunlit architectural white-marble city hall terrace (`@LOCATION_REFERENCE`) with tall limestone columns.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Bride (`@PERSON_REFERENCE`) with sleek low chignon and minimalist pearl ear-cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit architectural white-marble city hall terrace (`@LOCATION_REFERENCE`) with tall limestone columns)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Razor-tailored ivory heavyweight wool-silk crepe double-breasted bridal suit (`@PRODUCT_REFERENCE`) with satin shawl lapels and fluid wide-leg trousers)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 50mm tracking shot as `@PERSON_REFERENCE` walks confidently forward between marble columns wearing `@PRODUCT_REFERENCE`.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses gently in warm column light and fastens the silk-covered center button cleanly.

## Main Production Prompt

### A. Video Objective
Showcase modern bridal tailoring alternative with impeccable drape and crisp lapel roll.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Bride (`@PERSON_REFERENCE`) with sleek low chignon and minimalist pearl ear-cuff wearing/styling Razor-tailored ivory heavyweight wool-silk crepe double-breasted bridal suit (`@PRODUCT_REFERENCE`) with satin shawl lapels and fluid wide-leg trousers.

### D. Environment, Physical Geography & Prop Continuity
Sunlit architectural white-marble city hall terrace (`@LOCATION_REFERENCE`) with tall limestone columns. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking backward smoothly down the marble colonnade, 24fps.

### F. Lighting
Bright luminous morning daylight (5100K) bouncing cleanly off pale marble onto ivory crepe.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 50mm tracking shot as `@PERSON_REFERENCE` walks confidently forward between marble columns wearing `@PRODUCT_REFERENCE`.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses gently in warm column light and fastens the silk-covered center button cleanly.

### H. Audio
Soft heavyweight crepe trouser sweep, crisp heeled steps on marble, and serene morning terrace air. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid baggy wrinkled linen, yellowed ivory tint, extra lapels, or distorted face.

## Happy Wan Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/` with the generated reference sheets.

## Seedance Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/`, anchoring Scene 2 to `@PREVIOUS_SCENE_LAST_FRAME`.

## Kling Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/` with reference binding.

## How to Generate

1. Generate the character/hero sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
2. Generate `@LOCATION_REFERENCE` using [location-sheet.md](prompts/location/location-sheet.md).
3. Generate Scene 1 using [scene-01.md](prompts/scenes/scene-01.md), extract its final frame as `@PREVIOUS_SCENE_LAST_FRAME`, and generate Scene 2 using [scene-02.md](prompts/scenes/scene-02.md).

## Prompt Engineering Breakdown

- **Formula:** `[CHARACTER/GARMENT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking garment drape, weave texture, and talent likeness before video generation prevents fabric morphing.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 15 seconds
- **Camera Motion:** Gimbal tracking or smooth motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/garment and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across seasonal lookbook variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form editorial fashion & luxury apparel commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

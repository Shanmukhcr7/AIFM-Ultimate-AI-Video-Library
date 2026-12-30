# FC-096: The Oversized Tuxedo Blazer Over Black Silk Slip

Category: Fashion and Clothing Advertisements
Subcategory: Evening Womenswear & Contrast
Concept ID: FC-096
Target Audience: Eveningwear & minimalist city buyers aged 24–50
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking calmly down warm-lit evening gallery steps (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` wears an oversized black tuxedo blazer (`@PRODUCT_REFERENCE`) draped lightly over her shoulders atop a fluid black silk slip dress.

## Creative Objective

Showcase classic masculine-feminine tailoring contrast for effortless evening polish.

## Why This Concept Works

Satin-lapel tuxedo blazer + bias silk slip dress is an iconic high-contrast evening formula.

## Visual Hook

Evening sconce light skims sharp tuxedo satin lapels draped casually over liquid-black bias-cut silk.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing minimal diamond studs and sleek strappy evening sandals.
- `@PRODUCT_REFERENCE`: Borrowed-from-the-boys oversized black wool tuxedo blazer (`@PRODUCT_REFERENCE`) draped effortlessly over shoulders atop a fluid charcoal-black silk bias slip dress.
- `@LOCATION_REFERENCE`: Warm evening limestone gallery steps (`@LOCATION_REFERENCE`) glowing with soft amber architectural sconces.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing minimal diamond studs and sleek strappy evening sandals)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm evening limestone gallery steps (`@LOCATION_REFERENCE`) glowing with soft amber architectural sconces)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Borrowed-from-the-boys oversized black wool tuxedo blazer (`@PRODUCT_REFERENCE`) draped effortlessly over shoulders atop a fluid charcoal-black silk bias slip dress)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm side-tracking shot as `@PERSON_REFERENCE` descends stone steps with `@PRODUCT_REFERENCE` draped cleanly across her shoulders.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses gently at the landing and lightly steadies the satin lapel in cool evening breeze.

## Main Production Prompt

### A. Video Objective
Showcase classic masculine-feminine tailoring contrast for effortless evening polish.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing minimal diamond studs and sleek strappy evening sandals wearing/styling Borrowed-from-the-boys oversized black wool tuxedo blazer (`@PRODUCT_REFERENCE`) draped effortlessly over shoulders atop a fluid charcoal-black silk bias slip dress.

### D. Environment, Physical Geography & Prop Continuity
Warm evening limestone gallery steps (`@LOCATION_REFERENCE`) glowing with soft amber architectural sconces. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking smoothly alongside the evening descent, 24fps.

### F. Lighting
Warm 3300K evening sconce light separating matte wool blazer, satin lapel sheen, and liquid silk.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm side-tracking shot as `@PERSON_REFERENCE` descends stone steps with `@PRODUCT_REFERENCE` draped cleanly across her shoulders.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses gently at the landing and lightly steadies the satin lapel in cool evening breeze.

### H. Audio
Soft silk slip swish, crisp subtle heel taps on stone steps, and serene evening city stillness. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid slipping falling jacket, shiny cheap polyester fabric, extra arms, or distorted face.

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
- **Duration:** 10 seconds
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

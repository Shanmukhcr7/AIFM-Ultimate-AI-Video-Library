# SE-002: The Ultra-Thin Aluminum Laptop Hinge Sunrise Open

Category: Smartphone and Electronics Advertisements
Subcategory: Ultrabooks & Laptops
Concept ID: SE-002
Target Audience: Creative professionals, students, and remote executives aged 20–48
Recommended Platform: YouTube / LinkedIn / Commercial Broadcast (16:9)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a clean minimalist travertine architectural desk bathed in warm golden-hour sunlight (`@LOCATION_REFERENCE`), a razor-thin anodized-silver aluminum laptop (`@PRODUCT_REFERENCE`) smoothly opens its precision hinge by 110 degrees, revealing a clean dark anti-reflective glass display with zero garbled text.

## Creative Objective

Highlight ultra-thin unibody aluminum craftsmanship and effortless one-finger hinge balance.

## Why This Concept Works

The iconic slow laptop-lid reveal in warm morning light signals premium industrial design instantly.

## Visual Hook

Warm golden sunbeam rakes across the razor-thin CNC-milled silver aluminum edge as the lid begins to rise silently.

## Required References

- `@PRODUCT_REFERENCE`: Ultra-thin anodized-silver unibody aluminum laptop with matte black keyboard and clean dark unlit glass display.
- `@LOCATION_REFERENCE`: Minimalist sunlit travertine stone desk against a warm cream architectural wall with soft morning window shadow stripes.

## Expected Production Requirements

- 16:9 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist sunlit travertine stone desk against a warm cream architectural wall with soft morning window shadow stripes)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-thin anodized-silver unibody aluminum laptop with matte black keyboard and clean dark unlit glass display)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low-angle 50mm side-profile shot of the closed laptop edge as warm golden light catches the brushed aluminum chamfer and the lid smoothly lifts.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, smooth subtle arc to a three-quarter front hero angle with the laptop resting open at 110 degrees.

## Main Production Prompt

### A. Video Objective
Highlight ultra-thin unibody aluminum craftsmanship and effortless one-finger hinge balance.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 16:9 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Ultra-thin anodized-silver unibody aluminum laptop with matte black keyboard and clean dark unlit glass display.

### D. Environment, Physical Geography & Prop Continuity
Minimalist sunlit travertine stone desk against a warm cream architectural wall with soft morning window shadow stripes. Fixed spatial positions throughout.

### E. Cinematography
50mm full-frame cinema lens, smooth motorized arc slider, natural 24fps motion.

### F. Lighting
Low-angle warm morning sunlight from camera-left casting crisp architectural shadow lines and sleek metallic highlights.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low-angle 50mm side-profile shot of the closed laptop edge as warm golden light catches the brushed aluminum chamfer and the lid smoothly lifts.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, smooth subtle arc to a three-quarter front hero angle with the laptop resting open at 110 degrees.

### H. Audio
Minimalist studio sound design: ultra-faint precision hinge whisper and quiet morning room tone. No dialogue, no music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid garbled OS text on the laptop screen, warped keyboard keys, bending aluminum lid, or stray power cables.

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

- **Formula:** `[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 16:9
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-30; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

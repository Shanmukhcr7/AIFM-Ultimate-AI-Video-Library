# SE-078: The Minimalist Matte-Glass Espresso Scale Extraction

Category: Smartphone and Electronics Advertisements
Subcategory: Smart Kitchen & Lifestyle Tech
Concept ID: SE-078
Target Audience: Home baristas and specialty coffee lovers aged 22–48
Recommended Platform: Instagram Reels / TikTok / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On the brushed stainless drip tray of a home espresso machine (`@LOCATION_REFERENCE`), a matte-black smart espresso scale (`@PRODUCT_REFERENCE`) supports a stoneware demitasse cup as rich golden espresso streams steadily from a naked portafilter.

## Creative Objective

Showcase ultra-slim drip-tray fit and water-resistant matte-glass craft.

## Why This Concept Works

Naked portafilter espresso pulls paired with sleek matte scales dominate specialty coffee social feeds.

## Visual Hook

Thick golden-tiger-striped espresso crema pours steadily into a warm ceramic cup perched atop an ultra-slim matte-black glass scale.

## Required References

- `@PRODUCT_REFERENCE`: Ultra-slim waterproof matte-black glass smart espresso scale (`@PRODUCT_REFERENCE`) resting cleanly on a stainless espresso drip tray beneath a ceramic demitasse cup.
- `@LOCATION_REFERENCE`: Brushed stainless-steel home espresso bar (`@LOCATION_REFERENCE`) with warm morning kitchen light streaming across the portafilter.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Brushed stainless-steel home espresso bar (`@LOCATION_REFERENCE`) with warm morning kitchen light streaming across the portafilter)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-slim waterproof matte-black glass smart espresso scale (`@PRODUCT_REFERENCE`) resting cleanly on a stainless espresso drip tray beneath a ceramic demitasse cup)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm macro on the bottomless portafilter and `@PRODUCT_REFERENCE` as rich amber espresso begins dripping into a thick golden stream.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the steady espresso stream fills the stoneware cup cleanly above the slim matte-black glass scale with zero splash.

## Main Production Prompt

### A. Video Objective
Showcase ultra-slim drip-tray fit and water-resistant matte-glass craft.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Ultra-slim waterproof matte-black glass smart espresso scale (`@PRODUCT_REFERENCE`) resting cleanly on a stainless espresso drip tray beneath a ceramic demitasse cup.

### D. Environment, Physical Geography & Prop Continuity
Brushed stainless-steel home espresso bar (`@LOCATION_REFERENCE`) with warm morning kitchen light streaming across the portafilter. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked at drip-tray eye-level, 24fps, crisp shallow bokeh.

### F. Lighting
Warm morning window side-light (4500K) catching rich golden espresso crema and brushed steel reflections.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm macro on the bottomless portafilter and `@PRODUCT_REFERENCE` as rich amber espresso begins dripping into a thick golden stream.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the steady espresso stream fills the stoneware cup cleanly above the slim matte-black glass scale with zero splash.

### H. Audio
Warm espresso machine pump hum, rich velvety crema pour sound, and quiet morning kitchen tone. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid garbled LED gram numbers on scale, messy overflowing coffee, crooked cup, or plastic toy reflections.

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

- **Aspect Ratio:** 9:16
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

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

# SE-073: The Matte-Pebble Nursery Smart Camera Wooden Shelf

Category: Smartphone and Electronics Advertisements
Subcategory: Smart Home & Family Tech
Concept ID: SE-073
Target Audience: Expecting parents and modern families aged 25–42
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Perched calmly on a floating oak nursery shelf (`@LOCATION_REFERENCE`), a matte-oatmeal pebble smart camera (`@PRODUCT_REFERENCE`) swivels silently by 15 degrees on its beechwood magnetic base in warm afternoon light.

## Creative Objective

Show calm, non-intrusive nursery camera design free of harsh security-cam aesthetics.

## Why This Concept Works

Parents want warm, soft nursery aesthetics rather than cold black surveillance domes.

## Visual Hook

Soft golden nursery sunlight glides across a turned beechwood pedestal and warm oatmeal pebble camera that blends gently into children's decor.

## Required References

- `@PRODUCT_REFERENCE`: Soft matte-oatmeal pebble-shaped nursery smart camera (`@PRODUCT_REFERENCE`) on a turned beechwood magnetic pedestal with recessed dark glass lens.
- `@LOCATION_REFERENCE`: Calm Scandinavian nursery floating oak wall shelf (`@LOCATION_REFERENCE`) beside stacked linen storybooks in warm late-afternoon light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Calm Scandinavian nursery floating oak wall shelf (`@LOCATION_REFERENCE`) beside stacked linen storybooks in warm late-afternoon light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Soft matte-oatmeal pebble-shaped nursery smart camera (`@PRODUCT_REFERENCE`) on a turned beechwood magnetic pedestal with recessed dark glass lens)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Gentle 50mm lateral glide across linen storybooks toward `@PRODUCT_REFERENCE` resting calmly on the oak shelf.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the pebble head of `@PRODUCT_REFERENCE` pans silently by 15 degrees on its beechwood pedestal and settles calmly.

## Main Production Prompt

### A. Video Objective
Show calm, non-intrusive nursery camera design free of harsh security-cam aesthetics.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Soft matte-oatmeal pebble-shaped nursery smart camera (`@PRODUCT_REFERENCE`) on a turned beechwood magnetic pedestal with recessed dark glass lens.

### D. Environment, Physical Geography & Prop Continuity
Calm Scandinavian nursery floating oak wall shelf (`@LOCATION_REFERENCE`) beside stacked linen storybooks in warm late-afternoon light. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema prime on gentle lateral slider, 24fps, soft creamy bokeh.

### F. Lighting
Warm late-afternoon nursery window light (4300K) casting soft leaf shadows across oak and oatmeal matte finish.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Gentle 50mm lateral glide across linen storybooks toward `@PRODUCT_REFERENCE` resting calmly on the oak shelf.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the pebble head of `@PRODUCT_REFERENCE` pans silently by 15 degrees on its beechwood pedestal and settles calmly.

### H. Audio
Near-silent pan stillness and gentle distant afternoon breeze. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh blinking red/blue LEDs, scary robotic lens eyes, garbled book titles, or crooked shelf.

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

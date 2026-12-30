# LB-100: The Heritage Maison Candlelit Courtyard Evening Finale

Category: Luxury Brand Commercials
Subcategory: Maison Brand Cinema
Concept ID: LB-100
Target Audience: Global luxury connoisseurs, collectors, and heritage patrons aged 25–65
Recommended Platform: Instagram Reels / YouTube (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Closing Category 05 inside a serene historic Parisian courtyard at blue-hour twilight (`@LOCATION_REFERENCE`), warm beeswax hurricane lanterns (`@PRODUCT_REFERENCE`) line the wet limestone cobblestones while tall arched atelier windows glow peacefully above.

## Creative Objective

Leave viewers with timeless architectural reverence for craft, heritage, and unhurried luxury.

## Why This Concept Works

A quiet candlelit Parisian limestone courtyard at blue hour encapsulates centuries of artisanal maison heritage.

## Visual Hook

Dozens of warm beeswax hurricane lanterns flicker softly across historic blue-hour limestone as tall atelier windows glow like amber jewels.

## Required References

- `@PRODUCT_REFERENCE`: Grand limestone Parisian maison courtyard (`@PRODUCT_REFERENCE`) lined with dozens of warm beeswax glass hurricane lanterns glowing softly against blue-hour stone.
- `@LOCATION_REFERENCE`: Historic quiet Parisian limestone heritage courtyard at blue-hour twilight (`@LOCATION_REFERENCE`) with tall arched atelier windows glowing warmly.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (object/architecture-focused luxury commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Historic quiet Parisian limestone heritage courtyard at blue-hour twilight (`@LOCATION_REFERENCE`) with tall arched atelier windows glowing warmly)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Grand limestone Parisian maison courtyard (`@PRODUCT_REFERENCE`) lined with dozens of warm beeswax glass hurricane lanterns glowing softly against blue-hour stone)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 35mm gimbal glide moving calmly down the wet cobblestone courtyard flanked by warm glowing beeswax hurricane lanterns (`@PRODUCT_REFERENCE`).
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera rises gently toward the tall glowing arched atelier windows holding serene evening symmetry.

## Main Production Prompt

### A. Video Objective
Leave viewers with timeless architectural reverence for craft, heritage, and unhurried luxury.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Grand limestone Parisian maison courtyard (`@PRODUCT_REFERENCE`) lined with dozens of warm beeswax glass hurricane lanterns glowing softly against blue-hour stone.

### D. Environment, Physical Geography & Prop Continuity
Historic quiet Parisian limestone heritage courtyard at blue-hour twilight (`@LOCATION_REFERENCE`) with tall arched atelier windows glowing warmly. Fixed spatial positions throughout.

### E. Cinematography
35mm stabilized gimbal gliding slowly forward down the lantern-lined courtyard center, 24fps.

### F. Lighting
Deep cool blue-hour twilight sky (6400K) balanced richly against 2700K golden hurricane lanterns and warm atelier windows.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 35mm gimbal glide moving calmly down the wet cobblestone courtyard flanked by warm glowing beeswax hurricane lanterns (`@PRODUCT_REFERENCE`).
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera rises gently toward the tall glowing arched atelier windows holding serene evening symmetry.

### H. Audio
Serene quiet evening courtyard stillness and faint distant soft breeze. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid crowded noisy fashion-week paparazzi, garbled neon storefront signs, crooked stone arches, or harsh floodlights.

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
- **Why separate sheets first?** Locking fine materials (gold, crystal, cashmere, bridle leather) and architectural light before video generation prevents texture shimmer.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 15 seconds
- **Camera Motion:** Ultra-smooth motorized slider or stabilized gimbal
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across maison campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form quiet-luxury & heritage maison commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

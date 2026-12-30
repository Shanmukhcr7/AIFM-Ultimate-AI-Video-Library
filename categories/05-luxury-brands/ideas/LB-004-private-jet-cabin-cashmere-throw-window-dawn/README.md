# LB-004: The Bespoke Aviation Cabin Cashmere Throw Sunrise

Category: Luxury Brand Commercials
Subcategory: Private Aviation & Travel
Concept ID: LB-004
Target Audience: Ultra-high-net-worth travelers and bespoke interior designers aged 32–65
Recommended Platform: Instagram Reels / YouTube (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Cruising peacefully above a golden sunrise cloud sea (`@LOCATION_REFERENCE`), a bespoke almond-leather club seat (`@PRODUCT_REFERENCE`) is bathed in warm high-altitude light as a delicate crystal water glass catches subtle cabin reflection.

## Creative Objective

Sell serene high-altitude sanctuary without flashy champagne-pop clichés.

## Why This Concept Works

Restrained almond leather + camel cashmere + quiet sunrise clouds defines modern ultra-luxury.

## Visual Hook

Golden sunrise above a tranquil sea of clouds spills gently through an oval window onto hand-stitched almond leather and camel cashmere.

## Required References

- `@PRODUCT_REFERENCE`: Hand-stitched cream-almond perforated club leather aviation lounge seat (`@PRODUCT_REFERENCE`) draped with a folded camel cashmere throw beside an oval window.
- `@LOCATION_REFERENCE`: Serene private jet cabin above golden-pink sunrise cloud sea (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (object/architecture-focused luxury commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Serene private jet cabin above golden-pink sunrise cloud sea (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-stitched cream-almond perforated club leather aviation lounge seat (`@PRODUCT_REFERENCE`) draped with a folded camel cashmere throw beside an oval window)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm interior glide from the glowing oval window clouds onto the folded camel cashmere throw on `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle camera settle reveals the hand-stitched almond leather headrest glowing softly in golden morning light.

## Main Production Prompt

### A. Video Objective
Sell serene high-altitude sanctuary without flashy champagne-pop clichés.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Hand-stitched cream-almond perforated club leather aviation lounge seat (`@PRODUCT_REFERENCE`) draped with a folded camel cashmere throw beside an oval window.

### D. Environment, Physical Geography & Prop Continuity
Serene private jet cabin above golden-pink sunrise cloud sea (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm interior cinema slider gliding gently past the oval window toward the seat, 24fps.

### F. Lighting
Warm 4100K high-altitude sunrise streaming cleanly through the oval cabin window.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm interior glide from the glowing oval window clouds onto the folded camel cashmere throw on `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle camera settle reveals the hand-stitched almond leather headrest glowing softly in golden morning light.

### H. Audio
Soft whisper-quiet high-altitude cabin air hush and serene stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid garbled tablet screens, messy party clutter, crooked oval window, or harsh neon cabin LEDs.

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
- **Duration:** 10 seconds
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

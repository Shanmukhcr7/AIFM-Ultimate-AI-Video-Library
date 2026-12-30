# LB-060: The Minimalist Honed Limestone Hearth Flame Glow

Category: Luxury Brand Commercials
Subcategory: Architectural Living & Estates
Concept ID: LB-060
Target Audience: Luxury residential buyers and interior architects aged 30–65
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a serene twilight estate salon (`@LOCATION_REFERENCE`), warm golden wood flames dance gently inside a monolithic honed French limestone hearth (`@PRODUCT_REFERENCE`), casting soft living shadows across blackened steel and bouclé upholstery.

## Creative Objective

Showcase architectural warmth and timeless natural-stone fireplace proportions.

## Why This Concept Works

Calm hearth flames washing across pale honed limestone feel grounding and deeply aspirational.

## Visual Hook

Warm dancing hearth firelight washes gently across pale honed French limestone and blackened steel in tranquil twilight stillness.

## Required References

- `@PRODUCT_REFERENCE`: Architectural floor-to-ceiling honed French limestone fireplace surround (`@PRODUCT_REFERENCE`) framing a calm golden wood fire behind blackened steel hearth.
- `@LOCATION_REFERENCE`: Quiet twilight minimalist estate living salon (`@LOCATION_REFERENCE`) with low bouclé lounge chairs.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (object/architecture-focused luxury commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet twilight minimalist estate living salon (`@LOCATION_REFERENCE`) with low bouclé lounge chairs)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Architectural floor-to-ceiling honed French limestone fireplace surround (`@PRODUCT_REFERENCE`) framing a calm golden wood fire behind blackened steel hearth)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 35mm architectural push-in across low bouclé lounge chairs toward `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, warm amber hearth flames lick steadily over stacked oak logs, washing soft golden light across honed limestone.

## Main Production Prompt

### A. Video Objective
Showcase architectural warmth and timeless natural-stone fireplace proportions.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Architectural floor-to-ceiling honed French limestone fireplace surround (`@PRODUCT_REFERENCE`) framing a calm golden wood fire behind blackened steel hearth.

### D. Environment, Physical Geography & Prop Continuity
Quiet twilight minimalist estate living salon (`@LOCATION_REFERENCE`) with low bouclé lounge chairs. Fixed spatial positions throughout.

### E. Cinematography
35mm architectural tripod shot pushing gently closer to the hearth, 24fps.

### F. Lighting
Cool blue twilight window ambient (6200K) warmed richly by 2400K dancing wood-fire light.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 35mm architectural push-in across low bouclé lounge chairs toward `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, warm amber hearth flames lick steadily over stacked oak logs, washing soft golden light across honed limestone.

### H. Audio
Gentle crackling dry oak wood fire and serene quiet evening estate stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid roaring blazing inferno, messy ash piles, garbled TV screen mounted above, or flickering camera exposure.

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

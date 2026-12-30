# FB-063: The Ruby Blood Orange Spritz & Citrus Mist

Category: Food and Beverage Commercials
Subcategory: Craft Mocktails & Refreshers
Concept ID: FB-063
Target Audience: Beverage buyers and zero-proof lifestyle audiences aged 21–50
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a golden-hour patio bar (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` twists a fresh blood orange peel over a glowing ruby spritz (`@PRODUCT_REFERENCE`), catching fine citrus oil mist in backlight.

## Creative Objective

Capture backlit citrus oil mist, sparkling fizz, and jewel-toned refreshment.

## Why This Concept Works

Backlit citrus oil spray over ruby fizz instantly reads as premium craft mixology.

## Visual Hook

A quick pinch of blood orange peel releases a fine sunlit citrus mist—raining across a glowing ruby spritz.

## Required References

- `@PERSON_REFERENCE`: Bartender's hand (`@PERSON_REFERENCE`) expressing a fresh blood orange peel twist.
- `@PRODUCT_REFERENCE`: Crystal highball glass (`@PRODUCT_REFERENCE`) filled with glowing ruby blood orange spritz, clear ice sphere, and sparkling effervescence.
- `@LOCATION_REFERENCE`: Sunlit terracotta patio bar top (`@LOCATION_REFERENCE`) in golden-hour light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Bartender's hand (`@PERSON_REFERENCE`) expressing a fresh blood orange peel twist)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit terracotta patio bar top (`@LOCATION_REFERENCE`) in golden-hour light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Crystal highball glass (`@PRODUCT_REFERENCE`) filled with glowing ruby blood orange spritz, clear ice sphere, and sparkling effervescence)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 100mm shot of glowing ruby spritz (`@PRODUCT_REFERENCE`) effervescing around crystal ice.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pinches the orange peel cleanly, sending sparkling citrus mist across the rim.

## Main Production Prompt

### A. Video Objective
Capture backlit citrus oil mist, sparkling fizz, and jewel-toned refreshment.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Bartender's hand (`@PERSON_REFERENCE`) expressing a fresh blood orange peel twist preparing/serving Crystal highball glass (`@PRODUCT_REFERENCE`) filled with glowing ruby blood orange spritz, clear ice sphere, and sparkling effervescence.

### D. Environment, Physical Geography & Prop Continuity
Sunlit terracotta patio bar top (`@LOCATION_REFERENCE`) in golden-hour light. Fixed spatial positions throughout.

### E. Cinematography
100mm macro prime at rim height, 24fps.

### F. Lighting
Warm 3800K golden-hour backlight igniting microscopic citrus oil mist and ruby bubbles.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 100mm shot of glowing ruby spritz (`@PRODUCT_REFERENCE`) effervescing around crystal ice.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pinches the orange peel cleanly, sending sparkling citrus mist across the rim.

### H. Audio
Crisp sparkling fizz and subtle peel snap in warm evening air. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cloudy murky punch, plastic cups, messy ice chunks, or distorted fingers.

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

- **Formula:** `[CHARACTER/DISH SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking appetizing food texture, crust/liquid viscosity, and tableware geometry before video generation prevents morphing artifacts.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 8 seconds
- **Camera Motion:** Locked macro tripod or smooth tabletop slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the food/character and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across seasonal menu variations for instant visual consistency.
- Add menu typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form culinary ASMR & specialty food commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

# FB-085: The Deep-Purple Açaí Bowl Nut-Butter Drizzle

Category: Food and Beverage Commercials
Subcategory: Juices & Wellness Drinks
Concept ID: FB-085
Target Audience: Wellness foodies and café breakfast buyers aged 18–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit driftwood table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` drizzling creamy almond butter cleanly across a vibrant purple açaí bowl (`@PRODUCT_REFERENCE`) topped with berries and granola.

## Creative Objective

Show thick frosty smoothie texture and vibrant fresh fruit color.

## Why This Concept Works

Jewel-toned purple açaí + golden almond butter ribbons read crisp and energizing.

## Visual Hook

Creamy golden almond butter ribbons cleanly over frosty deep-purple açaí, fresh blueberries, and crunchy toasted granola.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) drizzling creamy almond butter from a small spoon.
- `@PRODUCT_REFERENCE`: Matte stoneware bowl (`@PRODUCT_REFERENCE`) of thick frosty purple açaí topped neatly with sliced bananas, blueberries, toasted granola, and almond butter.
- `@LOCATION_REFERENCE`: Sunlit pale driftwood coastal café table (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) drizzling creamy almond butter from a small spoon)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit pale driftwood coastal café table (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte stoneware bowl (`@PRODUCT_REFERENCE`) of thick frosty purple açaí topped neatly with sliced bananas, blueberries, toasted granola, and almond butter)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of frosty deep-purple açaí bowl (`@PRODUCT_REFERENCE`) arranged neatly with sliced fruit and granola.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sweeps a smooth golden ribbon of almond butter across the berries.

## Main Production Prompt

### A. Video Objective
Show thick frosty smoothie texture and vibrant fresh fruit color.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) drizzling creamy almond butter from a small spoon preparing/serving Matte stoneware bowl (`@PRODUCT_REFERENCE`) of thick frosty purple açaí topped neatly with sliced bananas, blueberries, toasted granola, and almond butter.

### D. Environment, Physical Geography & Prop Continuity
Sunlit pale driftwood coastal café table (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at 35-degree tilt, 24fps.

### F. Lighting
Bright 5000K coastal morning sunlight catching fresh berries and creamy drizzle.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of frosty deep-purple açaí bowl (`@PRODUCT_REFERENCE`) arranged neatly with sliced fruit and granola.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sweeps a smooth golden ribbon of almond butter across the berries.

### H. Audio
Soft quiet coastal morning breeze and subtle bowl stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid melted soupy purple puddle, brown bruised bananas, plastic bowls, or distorted fingers.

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

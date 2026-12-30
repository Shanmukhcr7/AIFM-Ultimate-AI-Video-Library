# FB-015: The Double-Shot Espresso Over Iced Citrus Tonic

Category: Food and Beverage Commercials
Subcategory: Specialty Coffee & Mocktails
Concept ID: FB-015
Target Audience: Specialty coffee lovers and summer café buyers aged 20–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit café marble counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours a fresh double shot of espresso gently over crystal-clear iced tonic water (`@PRODUCT_REFERENCE`), creating dramatic layered crema clouds.

## Creative Objective

Show refreshing two-tone espresso-tonic layering and crisp effervescence.

## Why This Concept Works

Espresso hitting sparkling tonic water creates hypnotic foaming swirl physics.

## Visual Hook

Rich tiger-striped espresso pours slowly over sparkling iced tonic—blooming in dramatic golden-brown marbled foam clouds.

## Required References

- `@PERSON_REFERENCE`: Barista's hand (`@PERSON_REFERENCE`) wearing a clean black linen apron cuff.
- `@PRODUCT_REFERENCE`: Tall crystal highball glass (`@PRODUCT_REFERENCE`) filled with sparkling clear tonic water, crystal ice cubes, and a fresh rosemary-orange peel twist receiving rich crema espresso.
- `@LOCATION_REFERENCE`: Sunlit minimalist café marble counter (`@LOCATION_REFERENCE`) in crisp afternoon light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Barista's hand (`@PERSON_REFERENCE`) wearing a clean black linen apron cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist café marble counter (`@LOCATION_REFERENCE`) in crisp afternoon light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tall crystal highball glass (`@PRODUCT_REFERENCE`) filled with sparkling clear tonic water, crystal ice cubes, and a fresh rosemary-orange peel twist receiving rich crema espresso)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up of crystal-clear sparkling tonic and ice cubes inside `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, rich espresso pours slowly over top ice cubes, cascading downward in golden-mahogany effervescent clouds.

## Main Production Prompt

### A. Video Objective
Show refreshing two-tone espresso-tonic layering and crisp effervescence.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Barista's hand (`@PERSON_REFERENCE`) wearing a clean black linen apron cuff preparing/serving Tall crystal highball glass (`@PRODUCT_REFERENCE`) filled with sparkling clear tonic water, crystal ice cubes, and a fresh rosemary-orange peel twist receiving rich crema espresso.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist café marble counter (`@LOCATION_REFERENCE`) in crisp afternoon light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked at glass rim height, 24fps.

### F. Lighting
Bright crisp afternoon café window light (4900K) illuminating sparkling tonic and golden crema.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up of crystal-clear sparkling tonic and ice cubes inside `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, rich espresso pours slowly over top ice cubes, cascading downward in golden-mahogany effervescent clouds.

### H. Audio
Crisp tonic effervescence fizz, gentle glass pour, and quiet afternoon café ambiance. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid overflowing foaming mess erupting onto counter, plastic cup, garbled glass logos, or distorted fingers.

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
- **Duration:** 10 seconds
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

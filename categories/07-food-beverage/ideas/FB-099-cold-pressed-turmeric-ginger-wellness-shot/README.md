# FB-099: The Luminous Golden Turmeric-Ginger Shot Morning Pour

Category: Food and Beverage Commercials
Subcategory: Juices & Wellness Drinks
Concept ID: FB-099
Target Audience: Health-conscious consumers aged 22–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit limestone counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours vivid golden-orange turmeric-ginger wellness juice into a heavy-base glass (`@PRODUCT_REFERENCE`).

## Creative Objective

Highlight vibrant natural golden pigment and crisp morning energy.

## Why This Concept Works

Luminous saffron-orange liquid glowing in morning light pops on wellness feeds.

## Visual Hook

Vivid liquid gold pours into heavy crystal—glowing brilliantly with fresh-pressed turmeric, ginger zing, and morning sun.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) pouring from a clear apothecary glass bottle.
- `@PRODUCT_REFERENCE`: Small heavy-base shot glass (`@PRODUCT_REFERENCE`) filling with luminous vivid saffron-orange pressed turmeric, ginger, and black pepper.
- `@LOCATION_REFERENCE`: Sunlit pale limestone morning counter (`@LOCATION_REFERENCE`) with fresh turmeric root.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) pouring from a clear apothecary glass bottle)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit pale limestone morning counter (`@LOCATION_REFERENCE`) with fresh turmeric root)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Small heavy-base shot glass (`@PRODUCT_REFERENCE`) filling with luminous vivid saffron-orange pressed turmeric, ginger, and black pepper)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 100mm macro close-up of empty crystal glass beside sliced fresh turmeric and ginger root.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours luminous golden-orange `@PRODUCT_REFERENCE` cleanly up to the rim.

## Main Production Prompt

### A. Video Objective
Highlight vibrant natural golden pigment and crisp morning energy.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) pouring from a clear apothecary glass bottle preparing/serving Small heavy-base shot glass (`@PRODUCT_REFERENCE`) filling with luminous vivid saffron-orange pressed turmeric, ginger, and black pepper.

### D. Environment, Physical Geography & Prop Continuity
Sunlit pale limestone morning counter (`@LOCATION_REFERENCE`) with fresh turmeric root. Fixed spatial positions throughout.

### E. Cinematography
100mm macro prime at glass height, 24fps.

### F. Lighting
Crisp 5000K morning sunbeam igniting vivid golden-orange juice.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 100mm macro close-up of empty crystal glass beside sliced fresh turmeric and ginger root.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours luminous golden-orange `@PRODUCT_REFERENCE` cleanly up to the rim.

### H. Audio
Crisp refreshing glass pour in quiet morning sunlight. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid chalky brown mud sediment, plastic shot cups, garbled labels, or distorted fingers.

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

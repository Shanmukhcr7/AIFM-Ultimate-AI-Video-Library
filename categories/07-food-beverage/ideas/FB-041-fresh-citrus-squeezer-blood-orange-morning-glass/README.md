# FB-041: The Fresh-Pressed Blood-Orange Morning Juice Pour

Category: Food and Beverage Commercials
Subcategory: Fresh Juices & Morning
Concept ID: FB-041
Target Audience: Breakfast & wellness buyers aged 20–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit marble breakfast counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours freshly pressed ruby-orange blood-orange juice (`@PRODUCT_REFERENCE`) smoothly into a short fluted glass beside halved citrus.

## Creative Objective

Showcase vibrant natural vitamin-rich freshness without artificial dyes.

## Why This Concept Works

Ruby-orange juice glowing through fluted glass in morning sun feels instantly energizing.

## Visual Hook

Luminous ruby-tangerine blood-orange juice streams cleanly into fluted glass bathed in golden morning sunbeams.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) wearing a clean rolled linen sleeve.
- `@PRODUCT_REFERENCE`: Vibrant ruby-orange fresh-pressed blood-orange juice (`@PRODUCT_REFERENCE`) pouring smoothly into a short fluted glass beside halved blood oranges.
- `@LOCATION_REFERENCE`: Sunlit marble breakfast counter (`@LOCATION_REFERENCE`) in crisp morning sunlight.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) wearing a clean rolled linen sleeve)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit marble breakfast counter (`@LOCATION_REFERENCE`) in crisp morning sunlight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Vibrant ruby-orange fresh-pressed blood-orange juice (`@PRODUCT_REFERENCE`) pouring smoothly into a short fluted glass beside halved blood oranges)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of the empty fluted glass beside halved ruby blood oranges on marble.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, vibrant ruby-orange juice (`@PRODUCT_REFERENCE`) fills the fluted glass cleanly catching bright morning sun.

## Main Production Prompt

### A. Video Objective
Showcase vibrant natural vitamin-rich freshness without artificial dyes.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) wearing a clean rolled linen sleeve preparing/serving Vibrant ruby-orange fresh-pressed blood-orange juice (`@PRODUCT_REFERENCE`) pouring smoothly into a short fluted glass beside halved blood oranges.

### D. Environment, Physical Geography & Prop Continuity
Sunlit marble breakfast counter (`@LOCATION_REFERENCE`) in crisp morning sunlight. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at glass height, 24fps.

### F. Lighting
Warm 4700K morning sunbeams backlighting translucent ruby-tangerine juice.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of the empty fluted glass beside halved ruby blood oranges on marble.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, vibrant ruby-orange juice (`@PRODUCT_REFERENCE`) fills the fluted glass cleanly catching bright morning sun.

### H. Audio
Fresh refreshing cold juice pour and peaceful morning birdsong. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid pale watery orangeade, plastic juice jug, garbled glass text, or distorted fingers.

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

# FB-029: The Crisp Artisan Granola & Almond Milk Breakfast Pour

Category: Food and Beverage Commercials
Subcategory: Healthy Breakfast & Granola
Concept ID: FB-029
Target Audience: Wellness & busy morning buyers aged 18–50
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit oak breakfast table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours chilled creamy almond milk from a stoneware pitcher smoothly over golden toasted granola clusters and fresh berries (`@PRODUCT_REFERENCE`).

## Creative Objective

Make wholesome crunchy morning granola look fresh, bright, and inviting.

## Why This Concept Works

Slow milk pours over colorful berries and crunchy oat clusters win consistent morning engagement.

## Visual Hook

Creamy chilled almond milk pours smoothly over toasted golden pecan granola clusters and fresh morning berries.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) wearing a clean cream knit sleeve holding a small stoneware milk pitcher.
- `@PRODUCT_REFERENCE`: Toasted maple-pecan oat granola clusters (`@PRODUCT_REFERENCE`) topped with fresh blueberries and sliced strawberries inside a matte stoneware bowl receiving creamy almond milk.
- `@LOCATION_REFERENCE`: Sunlit Scandinavian oak breakfast table (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) wearing a clean cream knit sleeve holding a small stoneware milk pitcher)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit Scandinavian oak breakfast table (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Toasted maple-pecan oat granola clusters (`@PRODUCT_REFERENCE`) topped with fresh blueberries and sliced strawberries inside a matte stoneware bowl receiving creamy almond milk)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up framing toasted golden oat clusters, blueberries, and strawberries inside `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, chilled creamy almond milk pours smoothly over the berries and crunchy clusters.

## Main Production Prompt

### A. Video Objective
Make wholesome crunchy morning granola look fresh, bright, and inviting.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) wearing a clean cream knit sleeve holding a small stoneware milk pitcher preparing/serving Toasted maple-pecan oat granola clusters (`@PRODUCT_REFERENCE`) topped with fresh blueberries and sliced strawberries inside a matte stoneware bowl receiving creamy almond milk.

### D. Environment, Physical Geography & Prop Continuity
Sunlit Scandinavian oak breakfast table (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at bowl rim height, 24fps.

### F. Lighting
Bright crisp morning window light (4900K) catching glossy berries and poured almond milk.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up framing toasted golden oat clusters, blueberries, and strawberries inside `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, chilled creamy almond milk pours smoothly over the berries and crunchy clusters.

### H. Audio
Crisp dry toasted oat crackle as milk hits, smooth liquid pour, and peaceful morning birdsong. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid soggy brown mush, plastic cereal box, garbled pitcher logos, or distorted fingers.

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

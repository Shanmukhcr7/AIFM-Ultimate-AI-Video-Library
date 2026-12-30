# FB-013: The Raw Comb Honey & Thick Greek Yogurt Morning Bowl

Category: Food and Beverage Commercials
Subcategory: Healthy Breakfast & Dairy
Concept ID: FB-013
Target Audience: Health-conscious foodies and breakfast creators aged 20–50
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit wooden breakfast table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` twirls a wooden honey dipper above thick snow-white Greek yogurt (`@PRODUCT_REFERENCE`), letting a glassy golden ribbon pool gently over raw honeycomb and toasted walnuts.

## Creative Objective

Show pure natural morning nourishment with jewel-like golden honey viscosity.

## Why This Concept Works

Slow wooden-dipper honey ribbons over thick yogurt and walnuts are classic morning Reels gold.

## Visual Hook

Golden wildflower honey ribbons slowly from a wooden dipper onto thick snow-white Greek yogurt and raw honeycomb.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) wearing a clean oatmeal linen cuff holding a wooden honey dipper.
- `@PRODUCT_REFERENCE`: Thick snow-white strained Greek yogurt (`@PRODUCT_REFERENCE`) swirled inside a handmade stoneware bowl topped with raw golden honeycomb chunk and toasted walnuts.
- `@LOCATION_REFERENCE`: Sunlit Mediterranean wooden breakfast table (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) wearing a clean oatmeal linen cuff holding a wooden honey dipper)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit Mediterranean wooden breakfast table (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Thick snow-white strained Greek yogurt (`@PRODUCT_REFERENCE`) swirled inside a handmade stoneware bowl topped with raw golden honeycomb chunk and toasted walnuts)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` lifts the wooden honey dipper cleanly above `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a thick glossy ribbon of golden honey pools smoothly across the raw honeycomb and snow-white yogurt.

## Main Production Prompt

### A. Video Objective
Show pure natural morning nourishment with jewel-like golden honey viscosity.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) wearing a clean oatmeal linen cuff holding a wooden honey dipper preparing/serving Thick snow-white strained Greek yogurt (`@PRODUCT_REFERENCE`) swirled inside a handmade stoneware bowl topped with raw golden honeycomb chunk and toasted walnuts.

### D. Environment, Physical Geography & Prop Continuity
Sunlit Mediterranean wooden breakfast table (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at bowl rim height, 24fps.

### F. Lighting
Warm crisp morning sunlight (4700K) backlighting translucent golden honey ribbon.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` lifts the wooden honey dipper cleanly above `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a thick glossy ribbon of golden honey pools smoothly across the raw honeycomb and snow-white yogurt.

### H. Audio
Soft serene morning birdsong and quiet sunlit breakfast table stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid runny watery milk soup, plastic squeeze bear bottle, garbled bowl logos, or distorted fingers.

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

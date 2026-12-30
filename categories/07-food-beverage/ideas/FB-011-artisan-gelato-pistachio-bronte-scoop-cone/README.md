# FB-011: The Roasted Bronte Pistachio Gelato Spatula Scoop

Category: Food and Beverage Commercials
Subcategory: Artisan Gelato & Frozen Treats
Concept ID: FB-011
Target Audience: Dessert lovers and café travelers aged 18–50
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit Italian gelateria counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` paddles silky natural olive-green pistachio gelato (`@PRODUCT_REFERENCE`) smoothly with a stainless spade and seats a sculpted curl cleanly atop a crisp waffle cone.

## Creative Objective

Show authentic dense natural-nut gelato texture (never neon artificial green).

## Why This Concept Works

True muted-olive roasted pistachio texture paddled with a flat spade immediately signals artisanal quality.

## Visual Hook

A stainless gelato spade folds dense, velvety natural-green Bronte pistachio gelato smoothly onto a crisp waffle cone.

## Required References

- `@PERSON_REFERENCE`: Gelato maker's hand (`@PERSON_REFERENCE`) wearing a clean cream linen apron cuff.
- `@PRODUCT_REFERENCE`: Silky natural muted-olive-green roasted Bronte pistachio gelato (`@PRODUCT_REFERENCE`) paddled smoothly into a crisp waffle cone with a stainless gelato spade.
- `@LOCATION_REFERENCE`: Sunlit Italian gelateria marble counter (`@LOCATION_REFERENCE`) in crisp afternoon light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Gelato maker's hand (`@PERSON_REFERENCE`) wearing a clean cream linen apron cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit Italian gelateria marble counter (`@LOCATION_REFERENCE`) in crisp afternoon light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Silky natural muted-olive-green roasted Bronte pistachio gelato (`@PRODUCT_REFERENCE`) paddled smoothly into a crisp waffle cone with a stainless gelato spade)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as the stainless spade scoops and folds dense muted-olive pistachio gelato (`@PRODUCT_REFERENCE`).
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` curves the velvety gelato ribbon neatly onto the golden waffle cone.

## Main Production Prompt

### A. Video Objective
Show authentic dense natural-nut gelato texture (never neon artificial green).

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Gelato maker's hand (`@PERSON_REFERENCE`) wearing a clean cream linen apron cuff preparing/serving Silky natural muted-olive-green roasted Bronte pistachio gelato (`@PRODUCT_REFERENCE`) paddled smoothly into a crisp waffle cone with a stainless gelato spade.

### D. Environment, Physical Geography & Prop Continuity
Sunlit Italian gelateria marble counter (`@LOCATION_REFERENCE`) in crisp afternoon light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at cone-top height, 24fps.

### F. Lighting
Warm crisp afternoon window light (4800K) catching velvety gelato curl and crisp waffle grid.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as the stainless spade scoops and folds dense muted-olive pistachio gelato (`@PRODUCT_REFERENCE`).
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` curves the velvety gelato ribbon neatly onto the golden waffle cone.

### H. Audio
Soft dense gelato spade scrape and quiet afternoon gelateria stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid radioactive neon-green ice cream, dripping melted soup puddle, garbled cone paper sleeve, or distorted fingers.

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

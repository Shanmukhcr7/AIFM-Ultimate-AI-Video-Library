# FB-098: The Silky French Butter Omelette Fold & Chive Dusting

Category: Food and Beverage Commercials
Subcategory: Breakfast & Brunch
Concept ID: FB-098
Target Audience: Culinary enthusiasts and brunch cooks aged 22–58
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit bistro counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` rolls a velvety pale-gold French omelette (`@PRODUCT_REFERENCE`) cleanly onto warm white porcelain and finishes with chives.

## Creative Objective

Showcase seamless pale-gold curd delicacy with zero brown scorching.

## Why This Concept Works

The seamless French omelette roll is a widely admired culinary benchmark.

## Visual Hook

A seamless pale-gold French omelette rolls effortlessly onto warm porcelain—glistening softly with cultured butter and bright chives.

## Required References

- `@PERSON_REFERENCE`: Chef's hand (`@PERSON_REFERENCE`) rolling the omelette gently onto warm white porcelain.
- `@PRODUCT_REFERENCE`: Pale-gold seamless velvety French omelette (`@PRODUCT_REFERENCE`) brushed with warm butter and finished with finely snipped green chives.
- `@LOCATION_REFERENCE`: Warm sunlit bistro breakfast counter (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Chef's hand (`@PERSON_REFERENCE`) rolling the omelette gently onto warm white porcelain)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit bistro breakfast counter (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Pale-gold seamless velvety French omelette (`@PRODUCT_REFERENCE`) brushed with warm butter and finished with finely snipped green chives)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` rolls `@PRODUCT_REFERENCE` cleanly from skillet edge onto warm white plate.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, warm butter glazes the seamless gold surface before fine green chives scatter gently on top.

## Main Production Prompt

### A. Video Objective
Showcase seamless pale-gold curd delicacy with zero brown scorching.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Chef's hand (`@PERSON_REFERENCE`) rolling the omelette gently onto warm white porcelain preparing/serving Pale-gold seamless velvety French omelette (`@PRODUCT_REFERENCE`) brushed with warm butter and finished with finely snipped green chives.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit bistro breakfast counter (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at plate height, 24fps.

### F. Lighting
Soft 4800K morning daylight highlighting smooth buttery egg sheen.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` rolls `@PRODUCT_REFERENCE` cleanly from skillet edge onto warm white plate.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, warm butter glazes the seamless gold surface before fine green chives scatter gently on top.

### H. Audio
Soft delicate pan slide and quiet morning bistro stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid brown scorched rubbery skin, broken torn scraps, messy spills, or distorted fingers.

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

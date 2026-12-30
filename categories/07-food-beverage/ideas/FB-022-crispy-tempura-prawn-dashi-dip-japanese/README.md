# FB-022: The Lace-Batter Ebi Tempura Crisp Crunch Dip

Category: Food and Beverage Commercials
Subcategory: Japanese Gastronomy
Concept ID: FB-022
Target Audience: Fine dining & Japanese cuisine fans aged 20–55
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a serene hinoki tempura counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lifts a crisp pale-golden lace-battered ebi tempura (`@PRODUCT_REFERENCE`) with ebony chopsticks and dips the tip gently into warm amber tentsuyu broth.

## Creative Objective

Showcase airy delicate tempura flower batter rather than heavy greasy breading.

## Why This Concept Works

Lacy pale-golden tempura batter dipping into clear amber dashi looks ultra-refined.

## Visual Hook

Macro close-up of featherlight, lacy golden tempura batter dipping gently into warm amber tentsuyu dashi.

## Required References

- `@PERSON_REFERENCE`: Diner's hand (`@PERSON_REFERENCE`) holding fine dark-ebony chopsticks.
- `@PRODUCT_REFERENCE`: Featherlight pale-golden lace-battered prawn ebi tempura (`@PRODUCT_REFERENCE`) lifted cleanly over handmade ceramic dipping bowl of warm amber tentsuyu broth.
- `@LOCATION_REFERENCE`: Quiet sunlit Japanese hinoki-wood tempura counter (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Diner's hand (`@PERSON_REFERENCE`) holding fine dark-ebony chopsticks)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet sunlit Japanese hinoki-wood tempura counter (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Featherlight pale-golden lace-battered prawn ebi tempura (`@PRODUCT_REFERENCE`) lifted cleanly over handmade ceramic dipping bowl of warm amber tentsuyu broth)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` holds crisp lacy `@PRODUCT_REFERENCE` cleanly above the dark ceramic tentsuyu bowl.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the golden lacy tip dips smoothly into warm amber broth, releasing subtle crispy steam.

## Main Production Prompt

### A. Video Objective
Showcase airy delicate tempura flower batter rather than heavy greasy breading.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Diner's hand (`@PERSON_REFERENCE`) holding fine dark-ebony chopsticks preparing/serving Featherlight pale-golden lace-battered prawn ebi tempura (`@PRODUCT_REFERENCE`) lifted cleanly over handmade ceramic dipping bowl of warm amber tentsuyu broth.

### D. Environment, Physical Geography & Prop Continuity
Quiet sunlit Japanese hinoki-wood tempura counter (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at dipping-bowl rim height, 24fps.

### F. Lighting
Soft warm hinoki-counter light (4800K) catching delicate lacy golden batter flakes.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` holds crisp lacy `@PRODUCT_REFERENCE` cleanly above the dark ceramic tentsuyu bowl.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the golden lacy tip dips smoothly into warm amber broth, releasing subtle crispy steam.

### H. Audio
Subtle crisp dry batter sizzle-hiss on broth touch and quiet serene counter stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid thick dark soggy corn-dog batter, messy oil puddles, garbled menu signs, or distorted fingers.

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

# FB-046: The Raw Golden Apiary Honeycomb Frame Knife Slice

Category: Food and Beverage Commercials
Subcategory: Artisan Honey & Farm-to-Table
Concept ID: FB-046
Target Audience: Gourmet foodies and organic pantry buyers aged 24–60
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit farmhouse oak table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` presses a slim steel blade smoothly through a natural hexagonal honeycomb frame (`@PRODUCT_REFERENCE`), releasing pure golden wildflower honey across oak.

## Creative Objective

Show pure unprocessed raw comb honey provenance.

## Why This Concept Works

Slicing straight through hexagonal beeswax comb releasing liquid gold is timeless nature-to-table ASMR.

## Visual Hook

A slim steel blade slices effortlessly through crisp hexagonal beeswax cells—releasing a slow golden wave of pure raw wildflower honey.

## Required References

- `@PERSON_REFERENCE`: Beekeeper's hand (`@PERSON_REFERENCE`) wearing a clean rolled linen sleeve holding a stainless chef knife.
- `@PRODUCT_REFERENCE`: Natural hexagonal beeswax honeycomb frame (`@PRODUCT_REFERENCE`) brimming with translucent golden wildflower honey.
- `@LOCATION_REFERENCE`: Sunlit rustic oak farmhouse table (`@LOCATION_REFERENCE`) in crisp morning sunlight.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Beekeeper's hand (`@PERSON_REFERENCE`) wearing a clean rolled linen sleeve holding a stainless chef knife)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit rustic oak farmhouse table (`@LOCATION_REFERENCE`) in crisp morning sunlight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Natural hexagonal beeswax honeycomb frame (`@PRODUCT_REFERENCE`) brimming with translucent golden wildflower honey)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` touches the sharp steel blade cleanly onto the hexagonal wax comb of `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the blade glides smoothly downward, parting hexagonal cells as luminous golden honey pools out.

## Main Production Prompt

### A. Video Objective
Show pure unprocessed raw comb honey provenance.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Beekeeper's hand (`@PERSON_REFERENCE`) wearing a clean rolled linen sleeve holding a stainless chef knife preparing/serving Natural hexagonal beeswax honeycomb frame (`@PRODUCT_REFERENCE`) brimming with translucent golden wildflower honey.

### D. Environment, Physical Geography & Prop Continuity
Sunlit rustic oak farmhouse table (`@LOCATION_REFERENCE`) in crisp morning sunlight. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked on the honeycomb cells, 24fps.

### F. Lighting
Warm 4500K morning sunbeams backlighting translucent golden honey cells.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` touches the sharp steel blade cleanly onto the hexagonal wax comb of `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the blade glides smoothly downward, parting hexagonal cells as luminous golden honey pools out.

### H. Audio
Soft delicate crisp wax-cell slice crunch and serene quiet morning farmhouse stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid buzzing swarming bees indoors, plastic fake honey bear, garbled farm labels, or distorted fingers.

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

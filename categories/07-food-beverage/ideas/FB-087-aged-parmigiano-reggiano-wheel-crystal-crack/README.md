# FB-087: The Aged Parmigiano-Reggiano Wedge Break & Tyrosine Crystals

Category: Food and Beverage Commercials
Subcategory: Artisan Cheese & Charcuterie
Concept ID: FB-087
Target Audience: Gourmet foodies and specialty cheese buyers aged 25–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On an olive-wood board (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` twists a traditional almond blade into an aged Parmigiano-Reggiano wedge (`@PRODUCT_REFERENCE`), fracturing crisp crystalline chunks.

## Creative Objective

Show authentic crystalline flake fracture rather than smooth rubbery slicing.

## Why This Concept Works

Hard-cheese crystalline breaks convey craft aging and nutty umami.

## Visual Hook

An almond-shaped cheese blade twists gently—fracturing aged Parmigiano-Reggiano into natural crystalline ivory flakes.

## Required References

- `@PERSON_REFERENCE`: Cheesemonger's hands (`@PERSON_REFERENCE`) gripping an almond-shaped Parmesan knife.
- `@PRODUCT_REFERENCE`: Flaky pale-gold aged Parmigiano-Reggiano wedge (`@PRODUCT_REFERENCE`) fracturing cleanly to expose granular crunchy tyrosine crystals.
- `@LOCATION_REFERENCE`: Rustic olive-wood cheese board (`@LOCATION_REFERENCE`) in crisp afternoon light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Cheesemonger's hands (`@PERSON_REFERENCE`) gripping an almond-shaped Parmesan knife)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Rustic olive-wood cheese board (`@LOCATION_REFERENCE`) in crisp afternoon light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Flaky pale-gold aged Parmigiano-Reggiano wedge (`@PRODUCT_REFERENCE`) fracturing cleanly to expose granular crunchy tyrosine crystals)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as almond blade tip wedges into pale-gold `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` twists gently, breaking off a crisp flaky crystalline chunk.

## Main Production Prompt

### A. Video Objective
Show authentic crystalline flake fracture rather than smooth rubbery slicing.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Cheesemonger's hands (`@PERSON_REFERENCE`) gripping an almond-shaped Parmesan knife preparing/serving Flaky pale-gold aged Parmigiano-Reggiano wedge (`@PRODUCT_REFERENCE`) fracturing cleanly to expose granular crunchy tyrosine crystals.

### D. Environment, Physical Geography & Prop Continuity
Rustic olive-wood cheese board (`@LOCATION_REFERENCE`) in crisp afternoon light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at board height, 24fps.

### F. Lighting
Crisp 4600K side window light catching rough crystalline ridges.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as almond blade tip wedges into pale-gold `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` twists gently, breaking off a crisp flaky crystalline chunk.

### H. Audio
Dry crisp crystalline cheese fracture in quiet cheesemonger room. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid smooth plastic cheddar slices, crumbly dry dust mess, garbled rinds, or distorted fingers.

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

# FB-072: The Crisp Belgian Waffle Pockets Filling With Amber Maple

Category: Food and Beverage Commercials
Subcategory: Breakfast & Brunch
Concept ID: FB-072
Target Audience: Brunch diners and maple/breakfast brands aged 18–55
Recommended Platform: Instagram Reels / Pinterest Video (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit oak breakfast table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours pure amber maple syrup over melting butter into deep golden pockets of a crisp Belgian waffle (`@PRODUCT_REFERENCE`).

## Creative Objective

Show crisp golden waffle squares filling symmetrically with amber syrup.

## Why This Concept Works

Deep waffle squares filling sequentially with syrup is deeply satisfying.

## Visual Hook

Pure amber maple syrup floods into deep golden waffle pockets one square at a time—glistening in morning sun.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) pouring from a clear glass maple carafe.
- `@PRODUCT_REFERENCE`: Deep-pocketed crisp golden Belgian waffle (`@PRODUCT_REFERENCE`) crowned with melting curled butter and pure amber maple syrup.
- `@LOCATION_REFERENCE`: Sunlit brushed oak breakfast table (`@LOCATION_REFERENCE`) in crisp morning sun.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) pouring from a clear glass maple carafe)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit brushed oak breakfast table (`@LOCATION_REFERENCE`) in crisp morning sun)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Deep-pocketed crisp golden Belgian waffle (`@PRODUCT_REFERENCE`) crowned with melting curled butter and pure amber maple syrup)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of crisp deep-pocketed Belgian waffle (`@PRODUCT_REFERENCE`) with butter beginning to melt.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours a steady amber syrup ribbon filling square after square cleanly.

## Main Production Prompt

### A. Video Objective
Show crisp golden waffle squares filling symmetrically with amber syrup.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) pouring from a clear glass maple carafe preparing/serving Deep-pocketed crisp golden Belgian waffle (`@PRODUCT_REFERENCE`) crowned with melting curled butter and pure amber maple syrup.

### D. Environment, Physical Geography & Prop Continuity
Sunlit brushed oak breakfast table (`@LOCATION_REFERENCE`) in crisp morning sun. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at 35-degree angle, 24fps.

### F. Lighting
Warm 4500K morning window backlight glistening across liquid amber pools.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of crisp deep-pocketed Belgian waffle (`@PRODUCT_REFERENCE`) with butter beginning to melt.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours a steady amber syrup ribbon filling square after square cleanly.

### H. Audio
Soft warm syrup pour and quiet morning breakfast room tone. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid soggy limp pale batter, artificial corn syrup gloop, cluttered plates, or distorted fingers.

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

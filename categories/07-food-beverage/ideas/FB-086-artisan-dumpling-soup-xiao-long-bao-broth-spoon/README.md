# FB-086: The Delicate Xiao Long Bao Soup Dumpling Broth Reveal

Category: Food and Beverage Commercials
Subcategory: Dim Sum & Asian Craft
Concept ID: FB-086
Target Audience: Foodies and dumpling lovers aged 18–52
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a dim sum table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` places a steamed xiao long bao (`@PRODUCT_REFERENCE`) on a white porcelain spoon and parts the delicate skin to release golden broth.

## Creative Objective

Show paper-thin translucent wrapper tension and clear rich broth.

## Why This Concept Works

The soup dumpling broth spill onto a white spoon is an iconic culinary macro.

## Visual Hook

Chopsticks gently nick a translucent 18-pleat dumpling wrapper—releasing hot, shimmering golden soup onto a white porcelain spoon.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) holding natural chopsticks and a white porcelain soup spoon.
- `@PRODUCT_REFERENCE`: Translucent pleated xiao long bao soup dumpling (`@PRODUCT_REFERENCE`) releasing steaming golden savory broth onto a porcelain spoon.
- `@LOCATION_REFERENCE`: Warm bamboo steamer resting on dark slate dim sum table (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) holding natural chopsticks and a white porcelain soup spoon)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm bamboo steamer resting on dark slate dim sum table (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Translucent pleated xiao long bao soup dumpling (`@PRODUCT_REFERENCE`) releasing steaming golden savory broth onto a porcelain spoon)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 100mm macro of delicate pleated dumpling (`@PRODUCT_REFERENCE`) resting gently inside white porcelain spoon.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, chopstick tip parts the delicate skin cleanly, spilling shimmering golden broth into the spoon.

## Main Production Prompt

### A. Video Objective
Show paper-thin translucent wrapper tension and clear rich broth.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) holding natural chopsticks and a white porcelain soup spoon preparing/serving Translucent pleated xiao long bao soup dumpling (`@PRODUCT_REFERENCE`) releasing steaming golden savory broth onto a porcelain spoon.

### D. Environment, Physical Geography & Prop Continuity
Warm bamboo steamer resting on dark slate dim sum table (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
100mm macro prime at spoon rim height, 24fps.

### F. Lighting
Warm 4000K side light illuminating translucent wrapper pleats and rising steam.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 100mm macro of delicate pleated dumpling (`@PRODUCT_REFERENCE`) resting gently inside white porcelain spoon.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, chopstick tip parts the delicate skin cleanly, spilling shimmering golden broth into the spoon.

### H. Audio
Gentle broth release and quiet dim sum dining room. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid thick doughy torn lump, cloudy gray grease, plastic spoons, or distorted fingers.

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

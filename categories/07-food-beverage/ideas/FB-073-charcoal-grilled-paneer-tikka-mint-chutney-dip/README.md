# FB-073: The Charred Tandoori Paneer Tikka & Emerald Mint Dip

Category: Food and Beverage Commercials
Subcategory: Regional & Heritage Cuisine
Concept ID: FB-073
Target Audience: Foodies and Indian grill restaurant buyers aged 18–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a dark slate dining table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` dips a smoky charred tandoori paneer tikka cube (`@PRODUCT_REFERENCE`) smoothly into bright emerald mint-cilantro chutney.

## Creative Objective

Highlight smoky orange-red tandoor char against cool bright green chutney.

## Why This Concept Works

Color contrast between spiced orange char and vibrant green chutney pops immediately.

## Visual Hook

A smoky, blistered tandoori paneer cube dips cleanly into vibrant emerald mint chutney—coated in cool herb sheen.

## Required References

- `@PERSON_REFERENCE`: Diner's hand (`@PERSON_REFERENCE`) lifting a skewered charred paneer cube.
- `@PRODUCT_REFERENCE`: Smoky spiced tandoori paneer tikka cube (`@PRODUCT_REFERENCE`) with charred bell pepper edges dipping into vibrant emerald mint-cilantro chutney.
- `@LOCATION_REFERENCE`: Warm dark slate restaurant table (`@LOCATION_REFERENCE`) with hammered copper bowl.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Diner's hand (`@PERSON_REFERENCE`) lifting a skewered charred paneer cube)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm dark slate restaurant table (`@LOCATION_REFERENCE`) with hammered copper bowl)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Smoky spiced tandoori paneer tikka cube (`@PRODUCT_REFERENCE`) with charred bell pepper edges dipping into vibrant emerald mint-cilantro chutney)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of vibrant emerald mint chutney resting in hammered copper beside steaming paneer tikka.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` dips `@PRODUCT_REFERENCE` smoothly into the chutney and lifts it cleanly.

## Main Production Prompt

### A. Video Objective
Highlight smoky orange-red tandoor char against cool bright green chutney.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Diner's hand (`@PERSON_REFERENCE`) lifting a skewered charred paneer cube preparing/serving Smoky spiced tandoori paneer tikka cube (`@PRODUCT_REFERENCE`) with charred bell pepper edges dipping into vibrant emerald mint-cilantro chutney.

### D. Environment, Physical Geography & Prop Continuity
Warm dark slate restaurant table (`@LOCATION_REFERENCE`) with hammered copper bowl. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at table level, 24fps.

### F. Lighting
Warm 3700K bistro key light highlighting glossy spiced marinade and fresh chutney.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of vibrant emerald mint chutney resting in hammered copper beside steaming paneer tikka.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` dips `@PRODUCT_REFERENCE` smoothly into the chutney and lifts it cleanly.

### H. Audio
Soft creamy dip swirl and quiet evening dining ambiance. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid dry rubbery white blocks, watery dark brown dip, plastic bowls, or distorted fingers.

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

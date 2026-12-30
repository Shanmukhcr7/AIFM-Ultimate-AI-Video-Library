# FB-067: The Cast-Iron Garlic Butter Herb Prawn Sizzle

Category: Food and Beverage Commercials
Subcategory: Seafood & Gourmet Grill
Concept ID: FB-067
Target Audience: Seafood lovers and home cooks aged 22–58
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In a sizzling cast-iron skillet (`@PRODUCT_REFERENCE`) on dark soapstone (`@LOCATION_REFERENCE`), plump prawns bubble in garlic parsley butter as `@PERSON_REFERENCE` squeezes fresh lemon juice across them.

## Creative Objective

Capture vibrant coral-on-black contrast, active butter foam, and citrus hiss.

## Why This Concept Works

Sizzling garlic butter + fresh lemon squeeze creates instant sensory hunger.

## Visual Hook

Plump coral prawns bubble wildly in golden garlic-herb butter—as fresh lemon juice hits the hot cast iron in a fragrant hiss.

## Required References

- `@PERSON_REFERENCE`: Chef's hand (`@PERSON_REFERENCE`) squeezing a fresh halved charred lemon.
- `@PRODUCT_REFERENCE`: Black seasoned cast-iron skillet (`@PRODUCT_REFERENCE`) brimming with plump coral-pink prawns bubbling in garlic herb butter and chili flakes.
- `@LOCATION_REFERENCE`: Dark soapstone bistro pass (`@LOCATION_REFERENCE`) in warm evening light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Chef's hand (`@PERSON_REFERENCE`) squeezing a fresh halved charred lemon)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark soapstone bistro pass (`@LOCATION_REFERENCE`) in warm evening light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Black seasoned cast-iron skillet (`@PRODUCT_REFERENCE`) brimming with plump coral-pink prawns bubbling in garlic herb butter and chili flakes)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up of garlic butter foaming actively around coral-pink prawns in `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` squeezes fresh lemon juice cleanly across the skillet, raising aromatic steam.

## Main Production Prompt

### A. Video Objective
Capture vibrant coral-on-black contrast, active butter foam, and citrus hiss.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Chef's hand (`@PERSON_REFERENCE`) squeezing a fresh halved charred lemon preparing/serving Black seasoned cast-iron skillet (`@PRODUCT_REFERENCE`) brimming with plump coral-pink prawns bubbling in garlic herb butter and chili flakes.

### D. Environment, Physical Geography & Prop Continuity
Dark soapstone bistro pass (`@LOCATION_REFERENCE`) in warm evening light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime angled over skillet rim, 24fps.

### F. Lighting
Warm 3600K bistro lamp catching active butter bubbles and glossy coral shells.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up of garlic butter foaming actively around coral-pink prawns in `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` squeezes fresh lemon juice cleanly across the skillet, raising aromatic steam.

### H. Audio
Lively garlic butter sizzle and bright citrus hiss on hot cast iron. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid gray overcooked mushy shrimp, greasy smoke fog, garbled bottles, or distorted fingers.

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
- **Duration:** 10 seconds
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

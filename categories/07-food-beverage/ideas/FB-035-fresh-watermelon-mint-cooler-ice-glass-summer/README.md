# FB-035: The Pressed Watermelon & Mint Crystal Ice Cooler

Category: Food and Beverage Commercials
Subcategory: Summer Juices & Refreshers
Concept ID: FB-035
Target Audience: Summer wellness & hospitality audiences aged 18–48
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit poolside table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours vibrant coral-pink pressed watermelon juice (`@PRODUCT_REFERENCE`) smoothly from a glass carafe over crystal ice and fresh garden mint.

## Creative Objective

Sell pure un-dyed summer fruit hydration and vibrant visual refreshment.

## Why This Concept Works

Coral-pink watermelon juice splashing over bright green mint in clear poolside light screams summer.

## Visual Hook

Vibrant coral-pink cold-pressed watermelon juice cascades over crystal ice and fresh green mint leaves in bright poolside sun.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) wearing a clean white linen sleeve holding a clear glass carafe.
- `@PRODUCT_REFERENCE`: Vibrant coral-pink cold-pressed fresh watermelon juice (`@PRODUCT_REFERENCE`) pouring cleanly over crystal ice cubes and bruised fresh green mint leaves.
- `@LOCATION_REFERENCE`: Sunlit white limestone poolside patio table (`@LOCATION_REFERENCE`) in bright summer sun.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) wearing a clean white linen sleeve holding a clear glass carafe)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit white limestone poolside patio table (`@LOCATION_REFERENCE`) in bright summer sun)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Vibrant coral-pink cold-pressed fresh watermelon juice (`@PRODUCT_REFERENCE`) pouring cleanly over crystal ice cubes and bruised fresh green mint leaves)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of crystal ice and bright green mint leaves inside the clear glass.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, vibrant coral-pink watermelon juice (`@PRODUCT_REFERENCE`) pours smoothly over the ice, swirling mint leaves gently.

## Main Production Prompt

### A. Video Objective
Sell pure un-dyed summer fruit hydration and vibrant visual refreshment.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) wearing a clean white linen sleeve holding a clear glass carafe preparing/serving Vibrant coral-pink cold-pressed fresh watermelon juice (`@PRODUCT_REFERENCE`) pouring cleanly over crystal ice cubes and bruised fresh green mint leaves.

### D. Environment, Physical Geography & Prop Continuity
Sunlit white limestone poolside patio table (`@LOCATION_REFERENCE`) in bright summer sun. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at glass height, 24fps.

### F. Lighting
Bright crisp summer sun (5000K) backlighting translucent coral-pink juice and ice.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of crystal ice and bright green mint leaves inside the clear glass.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, vibrant coral-pink watermelon juice (`@PRODUCT_REFERENCE`) pours smoothly over the ice, swirling mint leaves gently.

### H. Audio
Crisp ice crackle-clink, refreshing cold juice pour, and gentle poolside water ambiance. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid neon artificial Kool-Aid pink, plastic cups, garbled bottle labels, or distorted fingers.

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

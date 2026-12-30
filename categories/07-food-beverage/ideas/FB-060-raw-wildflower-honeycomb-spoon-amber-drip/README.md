# FB-060: The Raw Golden Honeycomb Press & Slow Amber Drip

Category: Food and Beverage Commercials
Subcategory: Natural Sweeteners & Honey
Concept ID: FB-060
Target Audience: Organic food buyers and wellness consumers aged 22–60
Recommended Platform: Instagram Reels / Pinterest Video (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit cedar table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` presses an olive-wood spoon gently into fresh capped honeycomb (`@PRODUCT_REFERENCE`), drawing a slow glossy amber honey drip.

## Creative Objective

Show raw unprocessed purity, wax cell geometry, and slow golden viscosity.

## Why This Concept Works

Backlit honeycombs satisfy both natural-food buyers and visual ASMR viewers.

## Visual Hook

An olive-wood spoon presses gently into capped golden beeswax—releasing thick, sun-lit ribbons of raw wildflower honey.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) holding a smooth natural olive-wood honey spoon.
- `@PRODUCT_REFERENCE`: Fresh capped golden wildflower honeycomb frame (`@PRODUCT_REFERENCE`) releasing thick translucent amber honey ribbons.
- `@LOCATION_REFERENCE`: Warm rustic cedar farmhouse table (`@LOCATION_REFERENCE`) bathed in golden morning sun.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) holding a smooth natural olive-wood honey spoon)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm rustic cedar farmhouse table (`@LOCATION_REFERENCE`) bathed in golden morning sun)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Fresh capped golden wildflower honeycomb frame (`@PRODUCT_REFERENCE`) releasing thick translucent amber honey ribbons)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 100mm macro of geometric golden beeswax cells (`@PRODUCT_REFERENCE`) glowing in morning light.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` presses gently and lifts the spoon, stretching a slow glossy amber ribbon.

## Main Production Prompt

### A. Video Objective
Show raw unprocessed purity, wax cell geometry, and slow golden viscosity.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) holding a smooth natural olive-wood honey spoon preparing/serving Fresh capped golden wildflower honeycomb frame (`@PRODUCT_REFERENCE`) releasing thick translucent amber honey ribbons.

### D. Environment, Physical Geography & Prop Continuity
Warm rustic cedar farmhouse table (`@LOCATION_REFERENCE`) bathed in golden morning sun. Fixed spatial positions throughout.

### E. Cinematography
100mm macro prime at table eye-level, 24fps.

### F. Lighting
Warm 4000K morning sunbeams backlighting translucent amber honey droplets.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 100mm macro of geometric golden beeswax cells (`@PRODUCT_REFERENCE`) glowing in morning light.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` presses gently and lifts the spoon, stretching a slow glossy amber ribbon.

### H. Audio
Soft delicate wax crunch and quiet sunlit farmhouse stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid runny sugar water, plastic bear bottles, buzzing swarm chaos, or distorted fingers.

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

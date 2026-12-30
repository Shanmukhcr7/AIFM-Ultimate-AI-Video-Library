# FB-042: The Brown-Butter Chocolate Chunk Cookie Pull

Category: Food and Beverage Commercials
Subcategory: Artisan Cookies & Bakery
Concept ID: FB-042
Target Audience: Cookie lovers and bakery shoppers aged 16–48
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Over a sunlit oak counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pulls a warm flaky-salt brown-butter chocolate chunk cookie (`@PRODUCT_REFERENCE`) gently apart, stretching glossy molten dark chocolate pools in warm light.

## Creative Objective

Showcase gooey molten-center contrast against crisp golden brown-butter edges.

## Why This Concept Works

Molten dark-chocolate cookie pulls are undefeated dessert conversion visuals.

## Visual Hook

Warm golden cookie edges snap softly as fingertips pull apart pools of glossy molten 70% dark chocolate.

## Required References

- `@PERSON_REFERENCE`: Baker's hands (`@PERSON_REFERENCE`) with natural skin texture over parchment.
- `@PRODUCT_REFERENCE`: Warm golden-edged brown-butter dark-chocolate chunk cookie (`@PRODUCT_REFERENCE`) topped with flaky sea salt breaking open to stretch molten dark chocolate pools.
- `@LOCATION_REFERENCE`: Sunlit bakery oak counter (`@LOCATION_REFERENCE`) in warm afternoon light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Baker's hands (`@PERSON_REFERENCE`) with natural skin texture over parchment)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit bakery oak counter (`@LOCATION_REFERENCE`) in warm afternoon light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Warm golden-edged brown-butter dark-chocolate chunk cookie (`@PRODUCT_REFERENCE`) topped with flaky sea salt breaking open to stretch molten dark chocolate pools)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of `@PRODUCT_REFERENCE` speckled with glistening sea salt flakes.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` breaks `@PRODUCT_REFERENCE` softly open, stretching rich glossy molten chocolate strands.

## Main Production Prompt

### A. Video Objective
Showcase gooey molten-center contrast against crisp golden brown-butter edges.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Baker's hands (`@PERSON_REFERENCE`) with natural skin texture over parchment preparing/serving Warm golden-edged brown-butter dark-chocolate chunk cookie (`@PRODUCT_REFERENCE`) topped with flaky sea salt breaking open to stretch molten dark chocolate pools.

### D. Environment, Physical Geography & Prop Continuity
Sunlit bakery oak counter (`@LOCATION_REFERENCE`) in warm afternoon light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked on the cookie break, 24fps.

### F. Lighting
Warm 4500K afternoon window light catching glossy melted chocolate pools and flaky sea salt.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of `@PRODUCT_REFERENCE` speckled with glistening sea salt flakes.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` breaks `@PRODUCT_REFERENCE` softly open, stretching rich glossy molten chocolate strands.

### H. Audio
Soft delicate crisp-edge cookie break and quiet afternoon bakery stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid dry chalky store-bought biscuit, burnt black edges, messy flour blobs, or distorted fingers.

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

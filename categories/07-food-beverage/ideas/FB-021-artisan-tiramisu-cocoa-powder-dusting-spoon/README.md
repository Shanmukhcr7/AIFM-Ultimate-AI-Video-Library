# FB-021: The Classic Italian Tiramisu Cocoa Dust & Spoon Scoop

Category: Food and Beverage Commercials
Subcategory: Classic Desserts & Italian
Concept ID: FB-021
Target Audience: Dessert lovers and Italian dining patrons aged 20–58
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a warm evening marble table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` taps a fine mesh sieve dusting dark cocoa powder evenly over creamy mascarpone tiramisu (`@PRODUCT_REFERENCE`), then sinks a brushed-brass spoon cleanly through the layers.

## Creative Objective

Showcase airy mascarpone lightness and crisp espresso-cocoa layering.

## Why This Concept Works

Cocoa dusting followed immediately by a clean layered spoon scoop is undefeated dessert theater.

## Visual Hook

A fine snowstorm of dark cocoa powder dusts velvety ivory mascarpone—followed by one effortless brass spoon scoop.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) wearing a clean charcoal shirt cuff holding a brushed brass spoon.
- `@PRODUCT_REFERENCE`: Velvety layered mascarpone & espresso-soaked savoiardi tiramisu (`@PRODUCT_REFERENCE`) dusted freshly with dark Valrhona cocoa powder through a fine mesh sieve.
- `@LOCATION_REFERENCE`: Warm evening marble Italian restaurant table (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) wearing a clean charcoal shirt cuff holding a brushed brass spoon)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm evening marble Italian restaurant table (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Velvety layered mascarpone & espresso-soaked savoiardi tiramisu (`@PRODUCT_REFERENCE`) dusted freshly with dark Valrhona cocoa powder through a fine mesh sieve)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` taps a fine sieve, dusting velvety dark cocoa powder evenly over `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` presses a brushed-brass spoon cleanly down through mascarpone and espresso sponge.

## Main Production Prompt

### A. Video Objective
Showcase airy mascarpone lightness and crisp espresso-cocoa layering.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) wearing a clean charcoal shirt cuff holding a brushed brass spoon preparing/serving Velvety layered mascarpone & espresso-soaked savoiardi tiramisu (`@PRODUCT_REFERENCE`) dusted freshly with dark Valrhona cocoa powder through a fine mesh sieve.

### D. Environment, Physical Geography & Prop Continuity
Warm evening marble Italian restaurant table (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at dish height, 24fps.

### F. Lighting
Warm 3500K evening trattoria light catching falling dark cocoa mist and glossy mascarpone.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` taps a fine sieve, dusting velvety dark cocoa powder evenly over `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` presses a brushed-brass spoon cleanly down through mascarpone and espresso sponge.

### H. Audio
Soft delicate sieve tap, creamy spoon scoop sound, and quiet cozy evening dining stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid watery collapsed puddle, garbled restaurant plate logos, extra spoons, or distorted fingers.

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

# FB-080: The Double-Fried Crispy Chicken & Glossy Gochujang Glaze Toss

Category: Food and Beverage Commercials
Subcategory: Street Food & Comfort Bites
Concept ID: FB-080
Target Audience: Street food and crispy snack fans aged 16–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a clean stainless kitchen pass (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` tosses crisp golden chicken (`@PRODUCT_REFERENCE`) in glossy crimson gochujang sauce and sesame seeds.

## Creative Objective

Show shatteringly crisp crust holding glossy ruby-red glaze.

## Why This Concept Works

The crisp-to-glossy glaze toss is one of street food's strongest motion hooks.

## Visual Hook

Shatteringly crisp golden chicken tumbles into glossy crimson gochujang glaze—coated evenly with toasted white sesame.

## Required References

- `@PERSON_REFERENCE`: Chef's hand (`@PERSON_REFERENCE`) tossing a brushed stainless mixing bowl.
- `@PRODUCT_REFERENCE`: Extra-crisp golden double-fried chicken bites (`@PRODUCT_REFERENCE`) glazing cleanly in glossy ruby-crimson sweet-spicy gochujang sauce with toasted sesame.
- `@LOCATION_REFERENCE`: Clean stainless street-kitchen pass (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Chef's hand (`@PERSON_REFERENCE`) tossing a brushed stainless mixing bowl)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean stainless street-kitchen pass (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Extra-crisp golden double-fried chicken bites (`@PRODUCT_REFERENCE`) glazing cleanly in glossy ruby-crimson sweet-spicy gochujang sauce with toasted sesame)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 50mm close-up of golden extra-crisp chicken pieces resting over crimson glaze inside steel bowl.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` flicks the bowl cleanly, tossing `@PRODUCT_REFERENCE` in glossy ruby sauce and sesame.

## Main Production Prompt

### A. Video Objective
Show shatteringly crisp crust holding glossy ruby-red glaze.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Chef's hand (`@PERSON_REFERENCE`) tossing a brushed stainless mixing bowl preparing/serving Extra-crisp golden double-fried chicken bites (`@PRODUCT_REFERENCE`) glazing cleanly in glossy ruby-crimson sweet-spicy gochujang sauce with toasted sesame.

### D. Environment, Physical Geography & Prop Continuity
Clean stainless street-kitchen pass (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm prime at bowl rim height, 24fps.

### F. Lighting
Crisp 4400K overhead kitchen light glinting off ruby gochujang glaze.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 50mm close-up of golden extra-crisp chicken pieces resting over crimson glaze inside steel bowl.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` flicks the bowl cleanly, tossing `@PRODUCT_REFERENCE` in glossy ruby sauce and sesame.

### H. Audio
Crisp crunchy tumble and glossy sauce coat. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid soggy limp skin, burnt black glaze, messy spilled sauce, or distorted fingers.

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

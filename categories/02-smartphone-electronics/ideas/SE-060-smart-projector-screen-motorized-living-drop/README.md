# SE-060: The Recessed Ceiling Cinema Screen Dusk Descent

Category: Smartphone and Electronics Advertisements
Subcategory: Home Cinema & Displays
Concept ID: SE-060
Target Audience: Home-theater builders and modern apartment owners aged 28–55
Recommended Platform: Instagram Reels / YouTube (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a calm modern living room at twilight (`@LOCATION_REFERENCE`), a concealed ceiling housing (`@PRODUCT_REFERENCE`) lowers a taut matte-grey ambient-light-rejecting cinema screen smoothly into position as warm sconce light dims slightly.

## Creative Objective

Showcase disappearing home theater architecture that preserves minimalist daytime living spaces.

## Why This Concept Works

Hiding giant screens inside the ceiling until movie time solves the biggest interior design objection.

## Visual Hook

A nearly invisible ceiling slot opens silently at dusk as a tensioned cinema screen glides smoothly downward behind a linen sofa.

## Required References

- `@PRODUCT_REFERENCE`: Ultra-slim recessed matte-white architectural ceiling slot (`@PRODUCT_REFERENCE`) lowering a tensioned ambient-light-rejecting cinema screen.
- `@LOCATION_REFERENCE`: Minimalist oak-and-plaster modern living room at dusk (`@LOCATION_REFERENCE`) with low linen sofa and warm floor lamp.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist oak-and-plaster modern living room at dusk (`@LOCATION_REFERENCE`) with low linen sofa and warm floor lamp)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-slim recessed matte-white architectural ceiling slot (`@PRODUCT_REFERENCE`) lowering a tensioned ambient-light-rejecting cinema screen)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Wide architectural 28mm shot looking across the minimalist living room as the tensioned matte screen begins gliding smoothly down from `@PRODUCT_REFERENCE`.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the bottom weighted aluminum bar settles cleanly level above the walnut media console in silent symmetry.

## Main Production Prompt

### A. Video Objective
Showcase disappearing home theater architecture that preserves minimalist daytime living spaces.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Ultra-slim recessed matte-white architectural ceiling slot (`@PRODUCT_REFERENCE`) lowering a tensioned ambient-light-rejecting cinema screen.

### D. Environment, Physical Geography & Prop Continuity
Minimalist oak-and-plaster modern living room at dusk (`@LOCATION_REFERENCE`) with low linen sofa and warm floor lamp. Fixed spatial positions throughout.

### E. Cinematography
28mm wide architectural cinema lens on slow tripod tilt-down, 24fps.

### F. Lighting
Cool twilight window ambient (6200K) balanced with warm 2900K living-room floor lamp.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Wide architectural 28mm shot looking across the minimalist living room as the tensioned matte screen begins gliding smoothly down from `@PRODUCT_REFERENCE`.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the bottom weighted aluminum bar settles cleanly level above the walnut media console in silent symmetry.

### H. Audio
Whisper-quiet tubular motor hum and calm evening room ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid wrinkled wavy screen fabric, crooked weighted bar, garbled fake movie image on screen, or flickering lamp.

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

- **Formula:** `[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 15 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

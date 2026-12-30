# SE-059: The Sub-1kg Magnesium Laptop One-Finger Lid Lift

Category: Smartphone and Electronics Advertisements
Subcategory: Laptops & Ultrabooks
Concept ID: SE-059
Target Audience: Business travelers, writers, and university students aged 18–45
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Resting cleanly on a pale ash-wood desk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` hooks a single index finger beneath the front notch of a matte-white ultrabook (`@PRODUCT_REFERENCE`) and opens the lid effortlessly with zero base lift.

## Creative Objective

Prove precision hinge weight distribution and featherweight build quality in 10 seconds.

## Why This Concept Works

The 'one-finger lid test' is the gold standard proof of laptop hinge calibration among tech buyers.

## Visual Hook

One single index finger lifts the ultrabook lid smoothly to 120 degrees while the ultra-light base stays planted rock-steady on the desk.

## Required References

- `@PERSON_REFERENCE`: Designer's hand (`@PERSON_REFERENCE`) wearing a crisp white poplin shirt cuff.
- `@PRODUCT_REFERENCE`: Featherweight matte-ceramic-white magnesium ultrabook (`@PRODUCT_REFERENCE`) with precision-balanced front lip notch and dark unlit display.
- `@LOCATION_REFERENCE`: Minimalist pale ash-wood studio desk (`@LOCATION_REFERENCE`) bathed in soft morning window light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Designer's hand (`@PERSON_REFERENCE`) wearing a crisp white poplin shirt cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist pale ash-wood studio desk (`@LOCATION_REFERENCE`) bathed in soft morning window light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Featherweight matte-ceramic-white magnesium ultrabook (`@PRODUCT_REFERENCE`) with precision-balanced front lip notch and dark unlit display)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm three-quarter shot of `@PRODUCT_REFERENCE` closed on the pale ash desk as `@PERSON_REFERENCE` places one index finger beneath the front lip.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the lid glides smoothly upward to 120 degrees while the bottom chassis remains completely planted on the desk.

## Main Production Prompt

### A. Video Objective
Prove precision hinge weight distribution and featherweight build quality in 10 seconds.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Designer's hand (`@PERSON_REFERENCE`) wearing a crisp white poplin shirt cuff interacting naturally with Featherweight matte-ceramic-white magnesium ultrabook (`@PRODUCT_REFERENCE`) with precision-balanced front lip notch and dark unlit display.

### D. Environment, Physical Geography & Prop Continuity
Minimalist pale ash-wood studio desk (`@LOCATION_REFERENCE`) bathed in soft morning window light. Fixed spatial positions throughout.

### E. Cinematography
50mm side-three-quarter cinema lens locked on tripod slider, 24fps.

### F. Lighting
Soft morning daylight (5200K) grazing pale ash wood grain and matte ceramic-white magnesium finish.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm three-quarter shot of `@PRODUCT_REFERENCE` closed on the pale ash desk as `@PERSON_REFERENCE` places one index finger beneath the front lip.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the lid glides smoothly upward to 120 degrees while the bottom chassis remains completely planted on the desk.

### H. Audio
Silky damped hinge whisper and calm quiet studio morning room tone. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid base lifting off desk, wobbly screen hinge, garbled keyboard legends, or extra fingers.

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
- **Duration:** 10 seconds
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

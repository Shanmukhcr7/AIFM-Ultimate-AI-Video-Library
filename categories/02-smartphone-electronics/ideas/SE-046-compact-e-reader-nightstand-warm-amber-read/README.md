# SE-046: The Pocket 6-Inch E-Reader Warm-Amber Nightstand

Category: Smartphone and Electronics Advertisements
Subcategory: E-Readers & Digital Paper
Concept ID: SE-046
Target Audience: Nighttime readers and minimalist commuters aged 20–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Beside a softly lit linen bedside lamp (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lifts a compact matte-sage 6-inch E-Reader (`@PRODUCT_REFERENCE`) from the walnut nightstand and taps the side bezel gently.

## Creative Objective

Sell calm, eye-friendly bedtime reading free of blue-light smartphone distraction.

## Why This Concept Works

Contrasting warm paper-like calm against late-night doomscrolling hits a universal evening habit.

## Visual Hook

Fingertips lift a featherweight 6-inch E-Reader off a warm walnut nightstand—no harsh blue phone glare, just gentle warm paper light.

## Required References

- `@PERSON_REFERENCE`: Reader's hands (`@PERSON_REFERENCE`) wearing a soft charcoal knit pajama cuff.
- `@PRODUCT_REFERENCE`: Palm-sized 6-inch matte-sage E-Reader (`@PRODUCT_REFERENCE`) with subtle warm paper-like frontlight and recessed flush bezel.
- `@LOCATION_REFERENCE`: Cozy walnut bedroom nightstand at night (`@LOCATION_REFERENCE`) beside a soft linen bedside lamp and linen duvet corner.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Reader's hands (`@PERSON_REFERENCE`) wearing a soft charcoal knit pajama cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Cozy walnut bedroom nightstand at night (`@LOCATION_REFERENCE`) beside a soft linen bedside lamp and linen duvet corner)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Palm-sized 6-inch matte-sage E-Reader (`@PRODUCT_REFERENCE`) with subtle warm paper-like frontlight and recessed flush bezel)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Intimate 50mm close-up as `@PERSON_REFERENCE` reaches gently onto the walnut nightstand and picks up `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` cradles `@PRODUCT_REFERENCE` effortlessly in one hand against the soft linen duvet glow.

## Main Production Prompt

### A. Video Objective
Sell calm, eye-friendly bedtime reading free of blue-light smartphone distraction.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Reader's hands (`@PERSON_REFERENCE`) wearing a soft charcoal knit pajama cuff interacting naturally with Palm-sized 6-inch matte-sage E-Reader (`@PRODUCT_REFERENCE`) with subtle warm paper-like frontlight and recessed flush bezel.

### D. Environment, Physical Geography & Prop Continuity
Cozy walnut bedroom nightstand at night (`@LOCATION_REFERENCE`) beside a soft linen bedside lamp and linen duvet corner. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema prime at 24fps, gentle intimate handheld-stabilized motion.

### F. Lighting
Warm 2800K linen bedside lamp key + soft cozy bedroom shadow falloff.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Intimate 50mm close-up as `@PERSON_REFERENCE` reaches gently onto the walnut nightstand and picks up `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` cradles `@PRODUCT_REFERENCE` effortlessly in one hand against the soft linen duvet glow.

### H. Audio
Soft wood lift tap, gentle linen bedding rustle, and quiet nighttime bedroom stillness. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh blue-white LCD glare, garbled tiny page text, extra fingers, or shifting lamp.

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

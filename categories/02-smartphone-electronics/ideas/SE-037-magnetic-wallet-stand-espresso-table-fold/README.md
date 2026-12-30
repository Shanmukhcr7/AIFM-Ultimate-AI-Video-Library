# SE-037: The Magnetic Vegan-Leather Phone Stand Café Fold

Category: Smartphone and Electronics Advertisements
Subcategory: Mobile Accessories
Concept ID: SE-037
Target Audience: Everyday smartphone buyers and remote workers aged 20–42
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit bistro marble table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` flips open an ultra-slim saddle-tan magnetic wallet stand (`@PRODUCT_REFERENCE`) on the back of their phone and sets it upright at a crisp 60-degree viewing angle.

## Creative Objective

Show effortless one-second origami stand conversion without bulk.

## Why This Concept Works

Everyday café functionality demonstrated in one smooth flip is immediately relatable and save-worthy.

## Visual Hook

One fingertip flick unfolds a razor-thin magnetic leather wallet into a sturdy 60-degree hands-free desk stand.

## Required References

- `@PERSON_REFERENCE`: Remote creative (`@PERSON_REFERENCE`) wearing a soft sand linen shirt cuff.
- `@PRODUCT_REFERENCE`: Ultra-slim saddle-tan pebble-grain magnetic origami wallet stand (`@PRODUCT_REFERENCE`) snapped onto the back of a matte-black smartphone.
- `@LOCATION_REFERENCE`: Sunlit outdoor bistro marble table (`@LOCATION_REFERENCE`) beside an iced latte glass and soft morning leaf shadows.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Remote creative (`@PERSON_REFERENCE`) wearing a soft sand linen shirt cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit outdoor bistro marble table (`@LOCATION_REFERENCE`) beside an iced latte glass and soft morning leaf shadows)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-slim saddle-tan pebble-grain magnetic origami wallet stand (`@PRODUCT_REFERENCE`) snapped onto the back of a matte-black smartphone)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tabletop 50mm close-up as `@PERSON_REFERENCE` unfolds the hinged triangle panel of `@PRODUCT_REFERENCE` smoothly behind the matte-black phone.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rests the angled phone cleanly upright onto the marble table and withdraws their hand.

## Main Production Prompt

### A. Video Objective
Show effortless one-second origami stand conversion without bulk.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Remote creative (`@PERSON_REFERENCE`) wearing a soft sand linen shirt cuff interacting naturally with Ultra-slim saddle-tan pebble-grain magnetic origami wallet stand (`@PRODUCT_REFERENCE`) snapped onto the back of a matte-black smartphone.

### D. Environment, Physical Geography & Prop Continuity
Sunlit outdoor bistro marble table (`@LOCATION_REFERENCE`) beside an iced latte glass and soft morning leaf shadows. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at tabletop eye-level, 24fps, smooth slight dolly settle.

### F. Lighting
Warm morning sunbeams (4700K) dappled gently across veined white marble and pebble leather grain.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tabletop 50mm close-up as `@PERSON_REFERENCE` unfolds the hinged triangle panel of `@PRODUCT_REFERENCE` smoothly behind the matte-black phone.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rests the angled phone cleanly upright onto the marble table and withdraws their hand.

### H. Audio
Crisp leather hinge snap, soft marble placement tap, and quiet morning patio breeze. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid collapsing stand, floating phone, garbled screen UI, or extra wallet flaps.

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

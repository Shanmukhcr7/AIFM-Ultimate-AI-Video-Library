# SE-050: The Pebble-Leather Wireless Valet Tray Bedside Drop

Category: Smartphone and Electronics Advertisements
Subcategory: Power & Charging
Concept ID: SE-050
Target Audience: Design-conscious phone & earbud owners aged 24–50
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a warm smoked-oak entryway console (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` rests a matte smartphone and earbuds case cleanly onto a charcoal pebble-leather wireless valet tray (`@PRODUCT_REFERENCE`), lighting a tiny pin LED.

## Creative Objective

Position wireless charging as a calm end-of-day home organization ritual.

## Why This Concept Works

Every viewer relates to coming home and emptying pockets; pairing leather craft with effortless charging sells lifestyle order.

## Visual Hook

Evening pocket dump turned into one calm tactile ritual—keys, earbuds, and smartphone landing cleanly onto pebble leather.

## Required References

- `@PERSON_REFERENCE`: Homeowner's hand (`@PERSON_REFERENCE`) wearing a soft heather-slate sweater cuff.
- `@PRODUCT_REFERENCE`: Dual-zone charcoal pebble-leather wireless charging valet tray (`@PRODUCT_REFERENCE`) with brushed-aluminum rim and recessed watch/earbuds catchall.
- `@LOCATION_REFERENCE`: Warm smoked-oak entryway console (`@LOCATION_REFERENCE`) in soft golden evening hallway light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Homeowner's hand (`@PERSON_REFERENCE`) wearing a soft heather-slate sweater cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm smoked-oak entryway console (`@LOCATION_REFERENCE`) in soft golden evening hallway light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Dual-zone charcoal pebble-leather wireless charging valet tray (`@PRODUCT_REFERENCE`) with brushed-aluminum rim and recessed watch/earbuds catchall)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm console shot as `@PERSON_REFERENCE` sets the matte-black smartphone gently onto the left charging pad of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` places the earbuds case cleanly into the catchall recess as a tiny subtle warm-white edge LED illuminates.

## Main Production Prompt

### A. Video Objective
Position wireless charging as a calm end-of-day home organization ritual.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Homeowner's hand (`@PERSON_REFERENCE`) wearing a soft heather-slate sweater cuff interacting naturally with Dual-zone charcoal pebble-leather wireless charging valet tray (`@PRODUCT_REFERENCE`) with brushed-aluminum rim and recessed watch/earbuds catchall.

### D. Environment, Physical Geography & Prop Continuity
Warm smoked-oak entryway console (`@LOCATION_REFERENCE`) in soft golden evening hallway light. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at 45-degree overhead console angle, 24fps, gentle slider settle.

### F. Lighting
Warm 3200K entryway sconce key light + soft ambient shadow falloff across oak grain.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm console shot as `@PERSON_REFERENCE` sets the matte-black smartphone gently onto the left charging pad of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` places the earbuds case cleanly into the catchall recess as a tiny subtle warm-white edge LED illuminates.

### H. Audio
Soft leather thud, crisp quiet home entryway ambiance, and gentle subtle fabric rustle. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid tangled visible wires, warped tray edges, garbled phone lockscreen text, or extra devices.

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

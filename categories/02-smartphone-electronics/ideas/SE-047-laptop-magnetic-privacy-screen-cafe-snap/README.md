# SE-047: The Magnetic Laptop Privacy Filter Coffee-Shop Snap

Category: Smartphone and Electronics Advertisements
Subcategory: Laptops & Work Accessories
Concept ID: SE-047
Target Audience: Remote consultants, executives, and frequent flyers aged 24–52
Recommended Platform: YouTube Shorts / LinkedIn Video / Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit corner café table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lifts an ultra-thin magnetic privacy screen and snaps it cleanly into place across the bezel of their aluminum laptop (`@PRODUCT_REFERENCE`).

## Creative Objective

Show instant visual privacy setup for remote workers in public cafés and flights.

## Why This Concept Works

One clean magnetic snap solves public-work shoulder-surfing instantly.

## Visual Hook

Fingertips align a razor-thin magnetic privacy sheet onto a laptop screen—snapping flush along the top bezel in half a second.

## Required References

- `@PERSON_REFERENCE`: Remote consultant (`@PERSON_REFERENCE`) wearing a tailored navy blazer over a crisp white tee.
- `@PRODUCT_REFERENCE`: Sleek space-black 14-inch aluminum laptop (`@PRODUCT_REFERENCE`, screen dark/off) with ultra-thin magnetic micro-louver privacy filter aligning cleanly onto the top bezel.
- `@LOCATION_REFERENCE`: Warm sunlit corner café wooden table (`@LOCATION_REFERENCE`) with soft blurred patrons far in background.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Remote consultant (`@PERSON_REFERENCE`) wearing a tailored navy blazer over a crisp white tee)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit corner café wooden table (`@LOCATION_REFERENCE`) with soft blurred patrons far in background)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek space-black 14-inch aluminum laptop (`@PRODUCT_REFERENCE`, screen dark/off) with ultra-thin magnetic micro-louver privacy filter aligning cleanly onto the top bezel)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Three-quarter 50mm shot as `@PERSON_REFERENCE` holds the thin privacy filter edges lightly above the open laptop (`@PRODUCT_REFERENCE`).
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the filter snaps cleanly flush onto the top magnetic bezel strip as `@PERSON_REFERENCE` rests hands calmly on the palm rest.

## Main Production Prompt

### A. Video Objective
Show instant visual privacy setup for remote workers in public cafés and flights.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Remote consultant (`@PERSON_REFERENCE`) wearing a tailored navy blazer over a crisp white tee interacting naturally with Sleek space-black 14-inch aluminum laptop (`@PRODUCT_REFERENCE`, screen dark/off) with ultra-thin magnetic micro-louver privacy filter aligning cleanly onto the top bezel.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit corner café wooden table (`@LOCATION_REFERENCE`) with soft blurred patrons far in background. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at 45-degree side angle, 24fps, crisp slight push-in.

### F. Lighting
Soft warm café window daylight (4900K) catching metallic aluminum chamfer and matte filter sheen.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Three-quarter 50mm shot as `@PERSON_REFERENCE` holds the thin privacy filter edges lightly above the open laptop (`@PRODUCT_REFERENCE`).
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the filter snaps cleanly flush onto the top magnetic bezel strip as `@PERSON_REFERENCE` rests hands calmly on the palm rest.

### H. Audio
Crisp magnetic bezel snap, gentle café ambient murmur, and soft ceramic cup clink in distance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid bent plastic film ripples, garbled laptop screen UI, extra laptop keys, or distorted hands.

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

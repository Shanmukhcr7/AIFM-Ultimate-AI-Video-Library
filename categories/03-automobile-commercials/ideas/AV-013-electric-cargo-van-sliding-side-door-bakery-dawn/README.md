# AV-013: The Matte-White Electric Delivery Van Dawn Bakery Load

Category: Automobile and Vehicle Commercials
Subcategory: Commercial & Fleet EVs
Concept ID: AV-013
Target Audience: Small business owners, fleet managers, and artisan merchants aged 26–55
Recommended Platform: LinkedIn Video / YouTube Shorts / Reels (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Outside a warm-lit neighborhood bakery at dawn (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` carries a wooden crate of crusty loaves to a matte-white electric delivery van (`@PRODUCT_REFERENCE`) and slides the crate effortlessly onto its low flat cargo floor.

## Creative Objective

Show zero-emission dawn neighborhood quietness and effortless low-step commercial loading.

## Why This Concept Works

Local business owners value silent early-morning deliveries that never wake residential streets.

## Visual Hook

At 5:30 AM on a silent cobblestone alley, a wide electric van door glides open with zero diesel clatter—ready for warm wooden bread crates.

## Required References

- `@PERSON_REFERENCE`: Artisan baker (`@PERSON_REFERENCE`) wearing a clean linen apron over a charcoal sweater holding a wooden bread crate.
- `@PRODUCT_REFERENCE`: Clean geometric matte-white commercial electric delivery van (`@PRODUCT_REFERENCE`) with low-step flat cargo floor and wide sliding side door.
- `@LOCATION_REFERENCE`: Quiet cobblestone neighborhood bakery alley at warm golden dawn (`@LOCATION_REFERENCE`) with warm shopfront glow.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Artisan baker (`@PERSON_REFERENCE`) wearing a clean linen apron over a charcoal sweater holding a wooden bread crate)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet cobblestone neighborhood bakery alley at warm golden dawn (`@LOCATION_REFERENCE`) with warm shopfront glow)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clean geometric matte-white commercial electric delivery van (`@PRODUCT_REFERENCE`) with low-step flat cargo floor and wide sliding side door)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Medium 35mm shot as `@PERSON_REFERENCE` walks calmly out of the glowing bakery carrying a wooden bread crate toward `@PRODUCT_REFERENCE`.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` steps smoothly onto the low curb-height floor of `@PRODUCT_REFERENCE` and slides the crate neatly into place.

## Main Production Prompt

### A. Video Objective
Show zero-emission dawn neighborhood quietness and effortless low-step commercial loading.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Artisan baker (`@PERSON_REFERENCE`) wearing a clean linen apron over a charcoal sweater holding a wooden bread crate interacting naturally with Clean geometric matte-white commercial electric delivery van (`@PRODUCT_REFERENCE`) with low-step flat cargo floor and wide sliding side door.

### D. Environment, Physical Geography & Prop Continuity
Quiet cobblestone neighborhood bakery alley at warm golden dawn (`@LOCATION_REFERENCE`) with warm shopfront glow. Fixed spatial positions throughout.

### E. Cinematography
35mm cinema lens on gentle side dolly, 24fps, warm dawn intimacy.

### F. Lighting
Warm 3200K bakery doorway spill contrasting against cool 6000K dawn cobblestone sky.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Medium 35mm shot as `@PERSON_REFERENCE` walks calmly out of the glowing bakery carrying a wooden bread crate toward `@PRODUCT_REFERENCE`.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` steps smoothly onto the low curb-height floor of `@PRODUCT_REFERENCE` and slides the crate neatly into place.

### H. Audio
Soft footsteps on cobblestones, crisp wooden crate slide on rubberized cargo floor, and peaceful dawn birdsong. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid garbled van fleet logos, crooked sliding door, warped bread shapes, or distorted hands.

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
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and vehicle warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 15 seconds
- **Camera Motion:** Locked tripod, tracking rig, or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/vehicle and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & automotive commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

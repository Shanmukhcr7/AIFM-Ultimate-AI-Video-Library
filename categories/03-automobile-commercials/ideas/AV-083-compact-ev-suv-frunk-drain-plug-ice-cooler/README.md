# AV-083: The Washable Drain-Plug EV Frunk Tailgate Ice Cooler

Category: Automobile and Vehicle Commercials
Subcategory: EV Practicality & Tailgating
Concept ID: AV-083
Target Audience: Weekend tailgaters, beachgoers, and active EV families aged 24–50
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Parked at a golden coastal bluff (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` reaches into the ice-filled waterproof front trunk (`@PRODUCT_REFERENCE`) of an electric SUV and lifts out a frosty condensation-beaded glass bottle.

## Creative Objective

Show fun, washable drain-plug frunk versatility for weekends and beach trips.

## Why This Concept Works

Using a front trunk as a built-in ice chest surprises non-EV viewers and delights outdoor buyers.

## Visual Hook

Lift the hood of an electric SUV—and instead of a hot engine, pull a chilled glass drink straight out of a built-in ice-filled frunk cooler.

## Required References

- `@PERSON_REFERENCE`: Host's hands (`@PERSON_REFERENCE`) wearing a clean casual olive linen sleeve cuff.
- `@PRODUCT_REFERENCE`: Molded matte-charcoal waterproof EV front-trunk tub (`@PRODUCT_REFERENCE`) filled cleanly with sparkling crushed ice and chilled glass sparkling-water bottles.
- `@LOCATION_REFERENCE`: Sunlit coastal picnic bluff grass overlook (`@LOCATION_REFERENCE`) at golden late afternoon.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Host's hands (`@PERSON_REFERENCE`) wearing a clean casual olive linen sleeve cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit coastal picnic bluff grass overlook (`@LOCATION_REFERENCE`) at golden late afternoon)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Molded matte-charcoal waterproof EV front-trunk tub (`@PRODUCT_REFERENCE`) filled cleanly with sparkling crushed ice and chilled glass sparkling-water bottles)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm shot looking into the sparkling crushed-ice-filled tub of `@PRODUCT_REFERENCE` beneath the open EV hood.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` reaches in and pulls out a frosty chilled glass bottle cleanly as crushed ice shifts crisply.

## Main Production Prompt

### A. Video Objective
Show fun, washable drain-plug frunk versatility for weekends and beach trips.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Host's hands (`@PERSON_REFERENCE`) wearing a clean casual olive linen sleeve cuff interacting naturally with Molded matte-charcoal waterproof EV front-trunk tub (`@PRODUCT_REFERENCE`) filled cleanly with sparkling crushed ice and chilled glass sparkling-water bottles.

### D. Environment, Physical Geography & Prop Continuity
Sunlit coastal picnic bluff grass overlook (`@LOCATION_REFERENCE`) at golden late afternoon. Fixed spatial positions throughout.

### E. Cinematography
50mm front-three-quarter cinema lens angled into the open frunk tub, 24fps.

### F. Lighting
Warm 4300K coastal afternoon sun sparkling cleanly through crushed ice cubes and glass bottle.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm shot looking into the sparkling crushed-ice-filled tub of `@PRODUCT_REFERENCE` beneath the open EV hood.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` reaches in and pulls out a frosty chilled glass bottle cleanly as crushed ice shifts crisply.

### H. Audio
Crisp shifting crushed ice crunch, wet glass bottle lift, and gentle coastal ocean breeze. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid combustion engine hoses, garbled bottle label text, melting warped hood, or distorted fingers.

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
- **Duration:** 10 seconds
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

# AV-074: The Restomod Heritage Pickup Bed Oak Timber Load

Category: Automobile and Vehicle Commercials
Subcategory: Restomods & Classic Trucks
Concept ID: AV-074
Target Audience: Classic truck builders, woodworkers, and heritage vehicle fans aged 26–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit timber mill courtyard (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` rests two freshly planed golden oak planks cleanly onto the varnished oak-and-stainless bed of a restored forest-green pickup (`@PRODUCT_REFERENCE`).

## Creative Objective

Celebrate timeless truck craftsmanship pairing restored metal with real timber.

## Why This Concept Works

Varnished oak bed slats and stainless wear strips catching morning sun appeal deeply to makers and truck purists.

## Visual Hook

Freshly planed oak planks slide smoothly across polished stainless bed strips inside a restored forest-green heritage pickup.

## Required References

- `@PERSON_REFERENCE`: Woodworker (`@PERSON_REFERENCE`) wearing a clean waxed-canvas apron over a henley shirt.
- `@PRODUCT_REFERENCE`: Restored forest-green 1970s restomod pickup truck (`@PRODUCT_REFERENCE`) with varnished oak-slat bed floor and brushed stainless wear strips.
- `@LOCATION_REFERENCE`: Sunlit artisan timber mill courtyard (`@LOCATION_REFERENCE`) stacked with fresh golden oak planks.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woodworker (`@PERSON_REFERENCE`) wearing a clean waxed-canvas apron over a henley shirt)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit artisan timber mill courtyard (`@LOCATION_REFERENCE`) stacked with fresh golden oak planks)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Restored forest-green 1970s restomod pickup truck (`@PRODUCT_REFERENCE`) with varnished oak-slat bed floor and brushed stainless wear strips)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm rear-quarter shot framing the varnished oak bed and stainless strips of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slides two golden oak planks smoothly into the bed and latches the painted steel tailgate cleanly.

## Main Production Prompt

### A. Video Objective
Celebrate timeless truck craftsmanship pairing restored metal with real timber.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Woodworker (`@PERSON_REFERENCE`) wearing a clean waxed-canvas apron over a henley shirt interacting naturally with Restored forest-green 1970s restomod pickup truck (`@PRODUCT_REFERENCE`) with varnished oak-slat bed floor and brushed stainless wear strips.

### D. Environment, Physical Geography & Prop Continuity
Sunlit artisan timber mill courtyard (`@LOCATION_REFERENCE`) stacked with fresh golden oak planks. Fixed spatial positions throughout.

### E. Cinematography
50mm rear-quarter slider at tailgate height, 24fps.

### F. Lighting
Warm crisp morning courtyard sunlight (4600K) grazing varnished oak slats and forest-green lacquer.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm rear-quarter shot framing the varnished oak bed and stainless strips of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slides two golden oak planks smoothly into the bed and latches the painted steel tailgate cleanly.

### H. Audio
Crisp wood-on-stainless slide whisper, solid steel tailgate latch clank, and quiet morning courtyard birdsong. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid rusted rotting wood, crooked tailgate chains, garbled farm decals, or distorted hands.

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

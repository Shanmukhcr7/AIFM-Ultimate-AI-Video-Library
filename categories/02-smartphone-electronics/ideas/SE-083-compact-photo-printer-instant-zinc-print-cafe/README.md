# SE-083: The Pocket Matte Instant Photo Printer Café Slide-Out

Category: Smartphone and Electronics Advertisements
Subcategory: Mobile Accessories & Imaging
Concept ID: SE-083
Target Audience: Travelers, scrapbookers, and Gen-Z creators aged 16–32
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit café table (`@LOCATION_REFERENCE`), a pocket wireless photo printer (`@PRODUCT_REFERENCE`) glides a warm instant print smoothly out of its front slot while `@PERSON_REFERENCE` picks it up gently by the edges.

## Creative Objective

Showcase tangible instant-print joy paired with smartphone minimalism.

## Why This Concept Works

Watching a real physical print emerge slowly from a sleek pocket device triggers immediate tactile nostalgia.

## Visual Hook

A palm-sized cream pocket printer hums softly on a sunlit café table as a crisp borderless instant photo glides smoothly out of its front slot.

## Required References

- `@PERSON_REFERENCE`: Young creator (`@PERSON_REFERENCE`) wearing a warm sage corduroy overshirt.
- `@PRODUCT_REFERENCE`: Palm-sized rounded matte-cream wireless pocket photo printer (`@PRODUCT_REFERENCE`) with brushed-brass trim slot.
- `@LOCATION_REFERENCE`: Sunlit corner café wooden table (`@LOCATION_REFERENCE`) beside a ceramic latte cup and linen travel journal.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Young creator (`@PERSON_REFERENCE`) wearing a warm sage corduroy overshirt)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit corner café wooden table (`@LOCATION_REFERENCE`) beside a ceramic latte cup and linen travel journal)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Palm-sized rounded matte-cream wireless pocket photo printer (`@PRODUCT_REFERENCE`) with brushed-brass trim slot)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm close-up of `@PRODUCT_REFERENCE` resting calmly beside a latte cup as a crisp physical photo paper edge emerges smoothly from the front slot.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the print finishes gliding out cleanly and `@PERSON_REFERENCE` lifts it gently by the corners.

## Main Production Prompt

### A. Video Objective
Showcase tangible instant-print joy paired with smartphone minimalism.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Young creator (`@PERSON_REFERENCE`) wearing a warm sage corduroy overshirt interacting naturally with Palm-sized rounded matte-cream wireless pocket photo printer (`@PRODUCT_REFERENCE`) with brushed-brass trim slot.

### D. Environment, Physical Geography & Prop Continuity
Sunlit corner café wooden table (`@LOCATION_REFERENCE`) beside a ceramic latte cup and linen travel journal. Fixed spatial positions throughout.

### E. Cinematography
50mm tabletop cinema lens at 24fps, smooth slight push-in.

### F. Lighting
Warm morning café sunlight (4700K) dappled gently across wooden tabletop and matte cream housing.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm close-up of `@PRODUCT_REFERENCE` resting calmly beside a latte cup as a crisp physical photo paper edge emerges smoothly from the front slot.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the print finishes gliding out cleanly and `@PERSON_REFERENCE` lifts it gently by the corners.

### H. Audio
Soft rhythmic micro-stepper print hum, gentle paper slide whisper, and quiet café ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid garbled text on printed photo, jammed crumpled paper, extra paper slots, or distorted fingers.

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

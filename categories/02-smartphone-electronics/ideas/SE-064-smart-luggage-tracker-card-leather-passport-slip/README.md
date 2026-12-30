# SE-064: The Credit-Card-Thin Aluminum Tracker Passport Slip

Category: Smartphone and Electronics Advertisements
Subcategory: Travel Tech & Smart Tags
Concept ID: SE-064
Target Audience: International travelers and daily commuters aged 22–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a walnut entryway console (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slides a 1.6mm ultra-thin smart tracker card (`@PRODUCT_REFERENCE`) cleanly into a navy leather passport cover, closing it completely flat.

## Creative Objective

Show credit-card thinness compared to bulky coin-shaped trackers.

## Why This Concept Works

Flat passport closure visually proves zero pocket bulge in under 10 seconds.

## Visual Hook

Fingertips slide a razor-thin 1.6mm graphite tracker card effortlessly into a slim leather passport sleeve with zero bulge.

## Required References

- `@PERSON_REFERENCE`: Traveler's hands (`@PERSON_REFERENCE`) wearing a clean sand trench coat cuff.
- `@PRODUCT_REFERENCE`: 1.6mm ultra-thin brushed-graphite smart tracker card (`@PRODUCT_REFERENCE`) with recessed corner button and zero protruding thickness.
- `@LOCATION_REFERENCE`: Warm walnut home entryway console (`@LOCATION_REFERENCE`) beside a navy leather passport cover and brass house key.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Traveler's hands (`@PERSON_REFERENCE`) wearing a clean sand trench coat cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm walnut home entryway console (`@LOCATION_REFERENCE`) beside a navy leather passport cover and brass house key)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (1.6mm ultra-thin brushed-graphite smart tracker card (`@PRODUCT_REFERENCE`) with recessed corner button and zero protruding thickness)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` aligns the razor-thin edge of `@PRODUCT_REFERENCE` with the inner slot of the navy leather passport cover.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slides `@PRODUCT_REFERENCE` all the way inside and closes the leather cover completely flat.

## Main Production Prompt

### A. Video Objective
Show credit-card thinness compared to bulky coin-shaped trackers.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Traveler's hands (`@PERSON_REFERENCE`) wearing a clean sand trench coat cuff interacting naturally with 1.6mm ultra-thin brushed-graphite smart tracker card (`@PRODUCT_REFERENCE`) with recessed corner button and zero protruding thickness.

### D. Environment, Physical Geography & Prop Continuity
Warm walnut home entryway console (`@LOCATION_REFERENCE`) beside a navy leather passport cover and brass house key. Fixed spatial positions throughout.

### E. Cinematography
85mm macro tabletop shot at 24fps, crisp focus on card edge and leather stitching.

### F. Lighting
Warm morning window side-light (4800K) catching fine leather grain and brushed graphite chamfer.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` aligns the razor-thin edge of `@PRODUCT_REFERENCE` with the inner slot of the navy leather passport cover.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slides `@PRODUCT_REFERENCE` all the way inside and closes the leather cover completely flat.

### H. Audio
Crisp leather slot slide whisper, soft cover closure pat, and quiet morning hallway tone. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid chunky thick plastic cards, garbled passport cover text, extra cards, or distorted fingers.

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

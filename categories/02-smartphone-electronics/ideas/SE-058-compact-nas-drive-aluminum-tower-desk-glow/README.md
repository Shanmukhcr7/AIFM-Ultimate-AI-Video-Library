# SE-058: The Whisper-Quiet 4-Bay Aluminum Creator NAS Tower

Category: Smartphone and Electronics Advertisements
Subcategory: Storage & Creator Hardware
Concept ID: SE-058
Target Audience: Video production teams, photographers, and home-lab builders aged 24–50
Recommended Platform: YouTube / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On an oak post-production credenza (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slides one anodized NVMe/HDD drive sled cleanly into a sleek aluminum 4-bay NAS tower (`@PRODUCT_REFERENCE`) and snaps the magnetic front face flush.

## Creative Objective

Make high-capacity studio backup hardware feel sleek, silent, and tool-free.

## Why This Concept Works

Tool-free magnetic drive sleds turn intimidating server tech into clean industrial design.

## Visual Hook

Fingertips pull off a seamless magnetic front cover to reveal four precision-aligned anodized drive sleds clicking home.

## Required References

- `@PERSON_REFERENCE`: Studio editor's hand (`@PERSON_REFERENCE`) wearing a clean charcoal knit sweater cuff.
- `@PRODUCT_REFERENCE`: Minimalist bead-blasted silver aluminum 4-bay desktop NAS enclosure (`@PRODUCT_REFERENCE`) with magnetic dark-slate front drive cover and subtle pin LEDs.
- `@LOCATION_REFERENCE`: Warm oak post-production studio credenza (`@LOCATION_REFERENCE`) beside stacked cinema drive cases.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Studio editor's hand (`@PERSON_REFERENCE`) wearing a clean charcoal knit sweater cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm oak post-production studio credenza (`@LOCATION_REFERENCE`) beside stacked cinema drive cases)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Minimalist bead-blasted silver aluminum 4-bay desktop NAS enclosure (`@PRODUCT_REFERENCE`) with magnetic dark-slate front drive cover and subtle pin LEDs)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Three-quarter 50mm close-up as `@PERSON_REFERENCE` slides the top aluminum drive sled smoothly into `@PRODUCT_REFERENCE` until its latch clicks flush.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` aligns the magnetic dark-slate front cover onto `@PRODUCT_REFERENCE`, snapping it cleanly into seamless silence.

## Main Production Prompt

### A. Video Objective
Make high-capacity studio backup hardware feel sleek, silent, and tool-free.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Studio editor's hand (`@PERSON_REFERENCE`) wearing a clean charcoal knit sweater cuff interacting naturally with Minimalist bead-blasted silver aluminum 4-bay desktop NAS enclosure (`@PRODUCT_REFERENCE`) with magnetic dark-slate front drive cover and subtle pin LEDs.

### D. Environment, Physical Geography & Prop Continuity
Warm oak post-production studio credenza (`@LOCATION_REFERENCE`) beside stacked cinema drive cases. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens on smooth slider at 24fps, crisp mechanical alignment.

### F. Lighting
Warm 4200K studio window side-light + cool overhead soft fill tracing brushed aluminum slots.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Three-quarter 50mm close-up as `@PERSON_REFERENCE` slides the top aluminum drive sled smoothly into `@PRODUCT_REFERENCE` until its latch clicks flush.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` aligns the magnetic dark-slate front cover onto `@PRODUCT_REFERENCE`, snapping it cleanly into seamless silence.

### H. Audio
Crisp machined aluminum rail slide, solid latch click, magnetic cover snap, and near-silent studio room tone. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid crooked drive bays, extra blinking red lights, garbled tiny drive labels, or warped chassis.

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
- **Duration:** 15 seconds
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

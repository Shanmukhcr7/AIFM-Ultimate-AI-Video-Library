# AV-077: The Carbon Commuter E-Scooter One-Click Stem Fold

Category: Automobile and Vehicle Commercials
Subcategory: Last-Mile Micromobility
Concept ID: AV-077
Target Audience: Train commuters, students, and city dwellers aged 18–40
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Stopping smoothly at the base of sunlit metro plaza steps (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` flicks the anodized collar latch of a matte-carbon e-scooter (`@PRODUCT_REFERENCE`), folds the stem down until it clicks onto the rear fender, and lifts it effortlessly.

## Creative Objective

Show featherweight 12kg last-mile portability for seamless train-to-office transfers.

## Why This Concept Works

Every transit commuter judges an e-scooter by how fast it folds and carries up station stairs.

## Visual Hook

One boot tap unlatches a sleek carbon commuter scooter stem—folding it flat into a one-handed carry package before metro stairs.

## Required References

- `@PERSON_REFERENCE`: City commuter (`@PERSON_REFERENCE`) wearing tailored charcoal chinos, clean white sneakers, and a minimalist backpack.
- `@PRODUCT_REFERENCE`: Featherweight matte-carbon folding electric commuter scooter (`@PRODUCT_REFERENCE`) with concealed downtube battery and anodized latch collar.
- `@LOCATION_REFERENCE`: Sunlit modern architectural metro station granite plaza steps (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — City commuter (`@PERSON_REFERENCE`) wearing tailored charcoal chinos, clean white sneakers, and a minimalist backpack)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit modern architectural metro station granite plaza steps (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Featherweight matte-carbon folding electric commuter scooter (`@PRODUCT_REFERENCE`) with concealed downtube battery and anodized latch collar)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm side shot as `@PERSON_REFERENCE` steps off `@PRODUCT_REFERENCE` and flips the anodized stem latch cleanly open.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the carbon stem swings smoothly down to clip onto the rear fender hook as `@PERSON_REFERENCE` lifts it effortlessly in one hand.

## Main Production Prompt

### A. Video Objective
Show featherweight 12kg last-mile portability for seamless train-to-office transfers.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
City commuter (`@PERSON_REFERENCE`) wearing tailored charcoal chinos, clean white sneakers, and a minimalist backpack interacting naturally with Featherweight matte-carbon folding electric commuter scooter (`@PRODUCT_REFERENCE`) with concealed downtube battery and anodized latch collar.

### D. Environment, Physical Geography & Prop Continuity
Sunlit modern architectural metro station granite plaza steps (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm low-to-mid cinema lens at step level, 24fps, crisp mechanical fold focus.

### F. Lighting
Bright morning urban plaza sunlight (5200K) grazing woven carbon stem and granite steps.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm side shot as `@PERSON_REFERENCE` steps off `@PRODUCT_REFERENCE` and flips the anodized stem latch cleanly open.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the carbon stem swings smoothly down to clip onto the rear fender hook as `@PERSON_REFERENCE` lifts it effortlessly in one hand.

### H. Audio
Crisp anodized latch release click, solid fender-hook lock snap, and gentle morning city plaza footsteps. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid wobbly broken stem, dangling brake wires, extra wheels, or distorted sneakers.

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

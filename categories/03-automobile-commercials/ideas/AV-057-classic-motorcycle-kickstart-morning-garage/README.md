# AV-057: The Heritage Single-Cylinder Bike Morning Kickstart

Category: Automobile and Vehicle Commercials
Subcategory: Classic Motorcycles
Concept ID: AV-057
Target Audience: Vintage moto enthusiasts and weekend wrenchers aged 24–60
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing beside a sunlit timber barn doorway (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` flips out the steel kickstarter on a restored classic scrambler (`@PRODUCT_REFERENCE`) and kicks cleanly downward as the engine settles into a steady rhythmic thump.

## Creative Objective

Celebrate pure analog mechanical ritual and timeless steel-and-chrome craft.

## Why This Concept Works

Kickstarting a classic single in sunlit barn dust is pure mechanical poetry.

## Visual Hook

An oiled leather boot folds out a steel kickstarter lever in sunlit barn dust—firing a classic single-cylinder thumper cleanly to life.

## Required References

- `@PERSON_REFERENCE`: Rider (`@PERSON_REFERENCE`) wearing raw selvedge denim jeans and oiled brown leather work boots.
- `@PRODUCT_REFERENCE`: Restored brushed-chrome & British-green classic single-cylinder scrambler motorcycle (`@PRODUCT_REFERENCE`) with ribbed leather bench seat and steel kickstarter lever.
- `@LOCATION_REFERENCE`: Warm sunlit timber barn workshop doorway (`@LOCATION_REFERENCE`) opening onto misty green morning meadow.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Rider (`@PERSON_REFERENCE`) wearing raw selvedge denim jeans and oiled brown leather work boots)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit timber barn workshop doorway (`@LOCATION_REFERENCE`) opening onto misty green morning meadow)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Restored brushed-chrome & British-green classic single-cylinder scrambler motorcycle (`@PRODUCT_REFERENCE`) with ribbed leather bench seat and steel kickstarter lever)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm close-up as `@PERSON_REFERENCE`'s leather boot folds out the chrome kickstarter lever of `@PRODUCT_REFERENCE` and finds compression.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` kicks firmly downward as `@PRODUCT_REFERENCE` settles into a crisp, rhythmic steady idle.

## Main Production Prompt

### A. Video Objective
Celebrate pure analog mechanical ritual and timeless steel-and-chrome craft.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Rider (`@PERSON_REFERENCE`) wearing raw selvedge denim jeans and oiled brown leather work boots interacting naturally with Restored brushed-chrome & British-green classic single-cylinder scrambler motorcycle (`@PRODUCT_REFERENCE`) with ribbed leather bench seat and steel kickstarter lever.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit timber barn workshop doorway (`@LOCATION_REFERENCE`) opening onto misty green morning meadow. Fixed spatial positions throughout.

### E. Cinematography
50mm low boot-and-engine-case angle at 24fps, crisp mechanical motion.

### F. Lighting
Warm golden morning sunbeams (4400K) slicing diagonally through open barn doors.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm close-up as `@PERSON_REFERENCE`'s leather boot folds out the chrome kickstarter lever of `@PRODUCT_REFERENCE` and finds compression.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` kicks firmly downward as `@PRODUCT_REFERENCE` settles into a crisp, rhythmic steady idle.

### H. Audio
Crisp mechanical ratchet pawl click, solid kick compression whoosh, and classic rhythmic single-cylinder thump-thump idle. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant smoky exhaust clouds, extra wheels, crooked engine fins, or distorted boot.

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

# AV-046: The Matte-Blue Family SUV Foot-Sweep Power Liftgate

Category: Automobile and Vehicle Commercials
Subcategory: Family SUVs & Practicality
Concept ID: AV-046
Target Audience: Busy parents and family crossover buyers aged 28–52
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking up to a matte-slate-blue family SUV (`@PRODUCT_REFERENCE`) in a sunlit driveway (`@LOCATION_REFERENCE`) with both arms full of paper grocery bags, `@PERSON_REFERENCE` sweeps one sneaker smoothly under the rear bumper to trigger the power liftgate.

## Creative Objective

Show hands-free everyday family convenience in a relatable 10-second moment.

## Why This Concept Works

Every parent has juggled grocery bags while hunting for car keys; one clean foot sweep solves it instantly.

## Visual Hook

Both arms full of paper groceries—one effortless foot sweep beneath the rear bumper opens the power tailgate smoothly.

## Required References

- `@PERSON_REFERENCE`: Parent (`@PERSON_REFERENCE`) wearing a clean cream knit cardigan carrying two paper grocery bags in both arms.
- `@PRODUCT_REFERENCE`: Sleek matte-slate-blue three-row family SUV (`@PRODUCT_REFERENCE`) with flush lower bumper sensor and power-opening rear tailgate.
- `@LOCATION_REFERENCE`: Sunlit modern suburban driveway (`@LOCATION_REFERENCE`) bordered by trimmed green hedges.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Parent (`@PERSON_REFERENCE`) wearing a clean cream knit cardigan carrying two paper grocery bags in both arms)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit modern suburban driveway (`@LOCATION_REFERENCE`) bordered by trimmed green hedges)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek matte-slate-blue three-row family SUV (`@PRODUCT_REFERENCE`) with flush lower bumper sensor and power-opening rear tailgate)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low-to-mid 35mm shot as `@PERSON_REFERENCE` approaches `@PRODUCT_REFERENCE` holding two paper grocery bags and sweeps one foot smoothly beneath the rear bumper.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the rear taillights blink once and the power liftgate glides smoothly upward to clear headroom.

## Main Production Prompt

### A. Video Objective
Show hands-free everyday family convenience in a relatable 10-second moment.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Parent (`@PERSON_REFERENCE`) wearing a clean cream knit cardigan carrying two paper grocery bags in both arms interacting naturally with Sleek matte-slate-blue three-row family SUV (`@PRODUCT_REFERENCE`) with flush lower bumper sensor and power-opening rear tailgate.

### D. Environment, Physical Geography & Prop Continuity
Sunlit modern suburban driveway (`@LOCATION_REFERENCE`) bordered by trimmed green hedges. Fixed spatial positions throughout.

### E. Cinematography
35mm low rear-bumper-to-medium shot, 24fps, smooth slight upward tilt as liftgate rises.

### F. Lighting
Bright pleasant afternoon driveway sunlight (5000K) catching matte-slate-blue paint and clean hedges.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low-to-mid 35mm shot as `@PERSON_REFERENCE` approaches `@PRODUCT_REFERENCE` holding two paper grocery bags and sweeps one foot smoothly beneath the rear bumper.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the rear taillights blink once and the power liftgate glides smoothly upward to clear headroom.

### H. Audio
Soft sneaker-on-concrete brush, subtle double courtesy chime pip, and whisper-quiet power liftgate motor. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid dropping groceries, crooked rising liftgate, garbled license plate text, or distorted legs.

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

# AV-009: The Matte-Slate Pickup Truck Damped Tailgate Drop

Category: Automobile and Vehicle Commercials
Subcategory: Trucks & Utility Vehicles
Concept ID: AV-009
Target Audience: Contractors, builders, and weekend makers aged 25–58
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit timber cabin clearing (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` clicks the tailgate release of a matte-slate pickup (`@PRODUCT_REFERENCE`) and steps back as the damped tailgate lowers smoothly on its own with zero slam.

## Creative Objective

Show thoughtful damped utility engineering built for real daily work.

## Why This Concept Works

Every truck owner knows the loud bang of an undamped tailgate; watching it lower silently in one finger tap sells refinement.

## Visual Hook

One gloved fingertip taps a tailgate latch—releasing a heavy steel-and-aluminum tailgate that glides downward in silky hydraulic slow motion.

## Required References

- `@PERSON_REFERENCE`: Builder (`@PERSON_REFERENCE`) wearing a clean weathered canvas work jacket and leather work gloves.
- `@PRODUCT_REFERENCE`: Rugged matte-slate crew-cab pickup truck (`@PRODUCT_REFERENCE`) with hydraulic damped aluminum tailgate and spray-in bedliner.
- `@LOCATION_REFERENCE`: Sunlit timber-frame cabin construction clearing (`@LOCATION_REFERENCE`) surrounded by tall morning pines.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Builder (`@PERSON_REFERENCE`) wearing a clean weathered canvas work jacket and leather work gloves)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit timber-frame cabin construction clearing (`@LOCATION_REFERENCE`) surrounded by tall morning pines)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Rugged matte-slate crew-cab pickup truck (`@PRODUCT_REFERENCE`) with hydraulic damped aluminum tailgate and spray-in bedliner)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Medium 50mm shot as `@PERSON_REFERENCE` pulls the tailgate handle cleanly on `@PRODUCT_REFERENCE` and releases immediately.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the tailgate glides smoothly downward under hydraulic damping and settles gently horizontal without bouncing.

## Main Production Prompt

### A. Video Objective
Show thoughtful damped utility engineering built for real daily work.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Builder (`@PERSON_REFERENCE`) wearing a clean weathered canvas work jacket and leather work gloves interacting naturally with Rugged matte-slate crew-cab pickup truck (`@PRODUCT_REFERENCE`) with hydraulic damped aluminum tailgate and spray-in bedliner.

### D. Environment, Physical Geography & Prop Continuity
Sunlit timber-frame cabin construction clearing (`@LOCATION_REFERENCE`) surrounded by tall morning pines. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at tailgate corner height, 24fps, slight smooth arc.

### F. Lighting
Warm crisp morning pine sunlight (4800K) catching matte-slate paint and textured bedliner.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Medium 50mm shot as `@PERSON_REFERENCE` pulls the tailgate handle cleanly on `@PRODUCT_REFERENCE` and releases immediately.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the tailgate glides smoothly downward under hydraulic damping and settles gently horizontal without bouncing.

### H. Audio
Crisp mechanical latch click, soft hydraulic damper hiss, and quiet morning pine clearing ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid slamming bouncing tailgate, broken support cables, garbled tailgate letters, or distorted gloves.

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

- Observed Format: Viral short-form creator & commercial showcase patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

# AV-018: The Matte-Olive Electric Urban Scooter Espresso Stop

Category: Automobile and Vehicle Commercials
Subcategory: Urban Micromobility & Scooters
Concept ID: AV-018
Target Audience: City commuters, students, and design-minded riders aged 20–42
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Rolling silently onto a sunlit stone sidewalk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` parks a matte-olive electric urban scooter (`@PRODUCT_REFERENCE`), flips down the side stand with one smooth foot tap, and unbuckles their helmet.

## Creative Objective

Show chic, whisper-quiet daily city mobility replacing noisy traffic.

## Why This Concept Works

Retro-modern matte styling in morning café light turns practical commuting into lifestyle aspiration.

## Visual Hook

Silent urban arrival—a matte-olive electric scooter glides up to a sunny espresso terrace and settles effortlessly onto its center stand.

## Required References

- `@PERSON_REFERENCE`: Urban rider (`@PERSON_REFERENCE`) wearing a clean cream canvas chore jacket and matte-white jet helmet.
- `@PRODUCT_REFERENCE`: Minimalist retro-modern matte-olive electric step-through urban scooter (`@PRODUCT_REFERENCE`) with tan stitched seat and round LED headlamp.
- `@LOCATION_REFERENCE`: Sunlit corner espresso bar terrace (`@LOCATION_REFERENCE`) with terracotta planters and warm stone sidewalk.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Urban rider (`@PERSON_REFERENCE`) wearing a clean cream canvas chore jacket and matte-white jet helmet)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit corner espresso bar terrace (`@LOCATION_REFERENCE`) with terracotta planters and warm stone sidewalk)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Minimalist retro-modern matte-olive electric step-through urban scooter (`@PRODUCT_REFERENCE`) with tan stitched seat and round LED headlamp)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm side shot as `@PERSON_REFERENCE` coasts `@PRODUCT_REFERENCE` silently up to the sunlit café terrace curb and comes to a gentle stop.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` flicks the side stand down cleanly with one boot tap and leans `@PRODUCT_REFERENCE` securely onto it.

## Main Production Prompt

### A. Video Objective
Show chic, whisper-quiet daily city mobility replacing noisy traffic.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Urban rider (`@PERSON_REFERENCE`) wearing a clean cream canvas chore jacket and matte-white jet helmet interacting naturally with Minimalist retro-modern matte-olive electric step-through urban scooter (`@PRODUCT_REFERENCE`) with tan stitched seat and round LED headlamp.

### D. Environment, Physical Geography & Prop Continuity
Sunlit corner espresso bar terrace (`@LOCATION_REFERENCE`) with terracotta planters and warm stone sidewalk. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens on gentle curb-level dolly, 24fps.

### F. Lighting
Warm crisp morning street sunlight (4800K) casting soft dappled planter shadows across stone.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm side shot as `@PERSON_REFERENCE` coasts `@PRODUCT_REFERENCE` silently up to the sunlit café terrace curb and comes to a gentle stop.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` flicks the side stand down cleanly with one boot tap and leans `@PRODUCT_REFERENCE` securely onto it.

### H. Audio
Soft rubber tire roll on stone, crisp metal side-stand clack, and gentle morning café clink ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid noisy exhaust pipes, wobbling falling scooter, garbled café signs, or extra wheels.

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

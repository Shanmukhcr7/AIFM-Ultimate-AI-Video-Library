# SE-076: The Brushed-Aluminum Digital Luggage Scale Pre-Flight

Category: Smartphone and Electronics Advertisements
Subcategory: Travel Tech & Accessories
Concept ID: SE-076
Target Audience: Frequent international flyers and carry-on travelers aged 24–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In a sunlit apartment entryway (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` clips the woven strap of a sleek brushed-aluminum luggage scale (`@PRODUCT_REFERENCE`) around a matte-slate suitcase handle and lifts it smoothly off the oak floor.

## Creative Objective

Show stress-free pre-flight weight checks with refined travel hardware.

## Why This Concept Works

Every traveler dreads overweight baggage fees; sleek aluminum hardware upgrades a practical travel essential.

## Visual Hook

Fingertips loop a compact woven strap around a hardshell suitcase handle and lift smoothly—zero airport check-in surprises.

## Required References

- `@PERSON_REFERENCE`: Traveler (`@PERSON_REFERENCE`) wearing a clean navy wool coat beside a matte-slate hardshell suitcase.
- `@PRODUCT_REFERENCE`: Ergonomic T-shaped brushed-aluminum digital luggage scale (`@PRODUCT_REFERENCE`) with woven nylon strap and brass hook clasp.
- `@LOCATION_REFERENCE`: Minimalist sunlit apartment hardwood entryway (`@LOCATION_REFERENCE`) beside front door and leather weekender bag.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Traveler (`@PERSON_REFERENCE`) wearing a clean navy wool coat beside a matte-slate hardshell suitcase)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist sunlit apartment hardwood entryway (`@LOCATION_REFERENCE`) beside front door and leather weekender bag)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ergonomic T-shaped brushed-aluminum digital luggage scale (`@PRODUCT_REFERENCE`) with woven nylon strap and brass hook clasp)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Close medium 50mm shot as `@PERSON_REFERENCE` loops the woven nylon strap of `@PRODUCT_REFERENCE` cleanly around the suitcase top handle and clicks the clasp.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` smoothly upward, hoisting the suitcase cleanly two inches off the oak floorboards.

## Main Production Prompt

### A. Video Objective
Show stress-free pre-flight weight checks with refined travel hardware.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Traveler (`@PERSON_REFERENCE`) wearing a clean navy wool coat beside a matte-slate hardshell suitcase interacting naturally with Ergonomic T-shaped brushed-aluminum digital luggage scale (`@PRODUCT_REFERENCE`) with woven nylon strap and brass hook clasp.

### D. Environment, Physical Geography & Prop Continuity
Minimalist sunlit apartment hardwood entryway (`@LOCATION_REFERENCE`) beside front door and leather weekender bag. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at low-to-mid entryway angle, 24fps, slight smooth upward tilt.

### F. Lighting
Soft morning hallway window light (5000K) catching brushed aluminum and matte polycarbonate suitcase ridges.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Close medium 50mm shot as `@PERSON_REFERENCE` loops the woven nylon strap of `@PRODUCT_REFERENCE` cleanly around the suitcase top handle and clicks the clasp.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` smoothly upward, hoisting the suitcase cleanly two inches off the oak floorboards.

### H. Audio
Crisp metal clasp click, taut nylon strap tension sound, and gentle floorboard settle. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid garbled digital LCD numbers, snapping strap, extra suitcase handles, or distorted fingers.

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

# AV-039: The Wide-Body AWD Rally Hatch Gravel Hairpin Drift

Category: Automobile and Vehicle Commercials
Subcategory: Rally & Motorsport
Concept ID: AV-039
Target Audience: Rally fans, hot-hatch buyers, and motorsport creators aged 18–45
Recommended Platform: TikTok / YouTube Shorts / Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Charging cleanly into a sunlit pine-forest gravel hairpin (`@LOCATION_REFERENCE`), a wide-body pearl-white AWD rally hot hatch (`@PRODUCT_REFERENCE`) pitches gracefully sideways, counter-steers smoothly through the apex, and powers forward.

## Creative Objective

Showcase playful all-wheel-drive mechanical balance and authentic rally pedigree.

## Why This Concept Works

Backlit golden gravel dust behind forged gold rally wheels is pure motorsport eye candy.

## Visual Hook

Forged gold rally wheels pitch sideways into a sunlit forest gravel hairpin—throwing clean golden backlit dust arcs.

## Required References

- `@PRODUCT_REFERENCE`: Aggressive wide-body pearl-white AWD rally hot hatch (`@PRODUCT_REFERENCE`) with forged gold rally wheels, mudflaps, and roof scoop.
- `@LOCATION_REFERENCE`: Sunlit dusty pine-forest gravel hairpin corner (`@LOCATION_REFERENCE`) with golden afternoon sunbeams slicing through trees.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit dusty pine-forest gravel hairpin corner (`@LOCATION_REFERENCE`) with golden afternoon sunbeams slicing through trees)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Aggressive wide-body pearl-white AWD rally hot hatch (`@PRODUCT_REFERENCE`) with forged gold rally wheels, mudflaps, and roof scoop)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm roadside shot as `@PRODUCT_REFERENCE` enters the gravel hairpin briskly, front wheels turning sharply inward.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` counter-steers cleanly through the apex, kicking golden gravel dust from all four mudflaps as it rockets out.

## Main Production Prompt

### A. Video Objective
Showcase playful all-wheel-drive mechanical balance and authentic rally pedigree.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Aggressive wide-body pearl-white AWD rally hot hatch (`@PRODUCT_REFERENCE`) with forged gold rally wheels, mudflaps, and roof scoop.

### D. Environment, Physical Geography & Prop Continuity
Sunlit dusty pine-forest gravel hairpin corner (`@LOCATION_REFERENCE`) with golden afternoon sunbeams slicing through trees. Fixed spatial positions throughout.

### E. Cinematography
50mm low roadside tripod pan tracking the car cleanly through the hairpin apex, 24fps.

### F. Lighting
Warm 4100K golden late-afternoon sunbeams backlighting crisp gravel dust plumes through pine trunks.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm roadside shot as `@PRODUCT_REFERENCE` enters the gravel hairpin briskly, front wheels turning sharply inward.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` counter-steers cleanly through the apex, kicking golden gravel dust from all four mudflaps as it rockets out.

### H. Audio
Crisp gravel spray pelting aluminum skidplates and wheel arches, turbo wastegate flutter, and raspy rally exhaust bark. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant opaque smoke clouds obscuring the car, warped gold wheels, garbled race numbers, or floating chassis.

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

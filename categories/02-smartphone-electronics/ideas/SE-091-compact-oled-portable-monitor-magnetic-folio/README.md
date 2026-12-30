# SE-091: The 15.6-Inch 4K Portable OLED Monitor Cafe Folio Snap

Category: Smartphone and Electronics Advertisements
Subcategory: Displays & Mobile Workstations
Concept ID: SE-091
Target Audience: Digital nomads, traders, and mobile video editors aged 22–48
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit coworking oak table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` folds back the magnetic origami cover of an ultra-thin portable OLED monitor (`@PRODUCT_REFERENCE`) beside their laptop and plugs in one single right-angle USB-C cable.

## Creative Objective

Show effortless dual-screen mobile productivity in a slim backpack-ready package.

## Why This Concept Works

Every remote worker misses dual monitors on the road; watching a 4mm OLED stand up cleanly sells mobile freedom.

## Visual Hook

An ultra-thin 4mm portable OLED panel unfolds cleanly from a flat folio cover and stands rock-steady beside a laptop with one single cable.

## Required References

- `@PERSON_REFERENCE`: Digital nomad (`@PERSON_REFERENCE`) wearing a clean navy merino knit sweater.
- `@PRODUCT_REFERENCE`: Ultra-thin 4mm brushed-aluminum 15.6-inch portable OLED monitor (`@PRODUCT_REFERENCE`, dark/off screen) with charcoal origami magnetic kickstand folio and single right-angle USB-C cable.
- `@LOCATION_REFERENCE`: Sunlit minimalist coworking oak table (`@LOCATION_REFERENCE`) beside an open aluminum laptop.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Digital nomad (`@PERSON_REFERENCE`) wearing a clean navy merino knit sweater)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist coworking oak table (`@LOCATION_REFERENCE`) beside an open aluminum laptop)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-thin 4mm brushed-aluminum 15.6-inch portable OLED monitor (`@PRODUCT_REFERENCE`, dark/off screen) with charcoal origami magnetic kickstand folio and single right-angle USB-C cable)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 50mm tabletop shot as `@PERSON_REFERENCE` folds the magnetic charcoal folio of `@PRODUCT_REFERENCE` into a stable triangular kickstand beside the laptop.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` seats a single short right-angle USB-C cable cleanly into the side port of `@PRODUCT_REFERENCE`.

## Main Production Prompt

### A. Video Objective
Show effortless dual-screen mobile productivity in a slim backpack-ready package.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Digital nomad (`@PERSON_REFERENCE`) wearing a clean navy merino knit sweater interacting naturally with Ultra-thin 4mm brushed-aluminum 15.6-inch portable OLED monitor (`@PRODUCT_REFERENCE`, dark/off screen) with charcoal origami magnetic kickstand folio and single right-angle USB-C cable.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist coworking oak table (`@LOCATION_REFERENCE`) beside an open aluminum laptop. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens on smooth lateral slider, 24fps, crisp coworking depth.

### F. Lighting
Bright soft coworking window daylight (5200K) catching brushed aluminum bezels and oak table grain.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 50mm tabletop shot as `@PERSON_REFERENCE` folds the magnetic charcoal folio of `@PRODUCT_REFERENCE` into a stable triangular kickstand beside the laptop.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` seats a single short right-angle USB-C cable cleanly into the side port of `@PRODUCT_REFERENCE`.

### H. Audio
Soft woven folio fold tap, crisp right-angle USB-C click, and quiet sunlit coworking room tone. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid wobbling falling monitor, garbled fake dual-screen UI text, extra tangled cords, or distorted fingers.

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

# AV-016: The Slate All-Wheel-Drive Estate Alpine Snow Glide

Category: Automobile and Vehicle Commercials
Subcategory: Family Wagons & All-Weather
Concept ID: AV-016
Target Audience: Ski families, European estate buyers, and winter commuters aged 28–55
Recommended Platform: YouTube / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Climbing a freshly plowed alpine forest pass (`@LOCATION_REFERENCE`), a matte-slate all-wheel-drive estate wagon (`@PRODUCT_REFERENCE`) topped with a flush ski box glides smoothly around a snow-banked bend with zero wheel slip.

## Creative Objective

Show planted all-wheel-drive winter poise and practical touring elegance.

## Why This Concept Works

A sleek wagon with a flush ski box carving through pine snow embodies winter capability without bulky SUV proportions.

## Visual Hook

Fresh winter snow swirls cleanly behind a sleek slate estate wagon carving effortlessly up a pine-lined alpine pass.

## Required References

- `@PRODUCT_REFERENCE`: Sleek matte-slate all-wheel-drive touring estate wagon (`@PRODUCT_REFERENCE`) with flush aerodynamic roof ski box and warm amber fog lamps.
- `@LOCATION_REFERENCE`: Freshly plowed winding alpine pine forest pass during light golden-hour snowfall (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Freshly plowed winding alpine pine forest pass during light golden-hour snowfall (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek matte-slate all-wheel-drive touring estate wagon (`@PRODUCT_REFERENCE`) with flush aerodynamic roof ski box and warm amber fog lamps)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Low three-quarter 50mm tracking shot as `@PRODUCT_REFERENCE` approaches smoothly around a snow-banked pine curve with warm fog lamps cutting light snowfall.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` accelerates smoothly past camera as fine powder snow swirls cleanly behind the rear diffuser.

## Main Production Prompt

### A. Video Objective
Show planted all-wheel-drive winter poise and practical touring elegance.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Sleek matte-slate all-wheel-drive touring estate wagon (`@PRODUCT_REFERENCE`) with flush aerodynamic roof ski box and warm amber fog lamps.

### D. Environment, Physical Geography & Prop Continuity
Freshly plowed winding alpine pine forest pass during light golden-hour snowfall (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm stabilized tracking shot gliding smoothly ahead and beside the front quarter, 24fps.

### F. Lighting
Cool alpine overcast snow light (6200K) warmed by crisp amber lower fog lamps.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Low three-quarter 50mm tracking shot as `@PRODUCT_REFERENCE` approaches smoothly around a snow-banked pine curve with warm fog lamps cutting light snowfall.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` accelerates smoothly past camera as fine powder snow swirls cleanly behind the rear diffuser.

### H. Audio
Crisp winter-tire bite on packed snow, muffled cabin tire hush, and soft alpine wind. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid skidding sideways out of control, warped ski box, extra roof racks, or garbled plates.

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
- **Duration:** 15 seconds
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

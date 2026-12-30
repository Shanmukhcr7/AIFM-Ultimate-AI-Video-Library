# AV-032: The Two-Seat Urban Micro-EV Perpendicular Curb Dock

Category: Automobile and Vehicle Commercials
Subcategory: Urban Micromobility
Concept ID: AV-032
Target Audience: Dense-city commuters and eco-conscious urbanites aged 20–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Rolling smoothly down a sunlit cobblestone street (`@LOCATION_REFERENCE`), a two-seat matte-alabaster micro-EV (`@PRODUCT_REFERENCE`) turns perpendicular and noses cleanly into a tiny curb pocket between two bollards.

## Creative Objective

Highlight city-friendly micro-footprint convenience and effortless parking.

## Why This Concept Works

Every city driver envies perpendicular parking between bollards—showing it physically solves urban parking stress.

## Visual Hook

An ultra-short two-seat electric microcar nose-docks cleanly into a half-length curb pocket where no full sedan could ever fit.

## Required References

- `@PRODUCT_REFERENCE`: Ultra-short two-seat matte-alabaster & slate urban micro-EV (`@PRODUCT_REFERENCE`) with wide glass doors and corner-mounted wheels.
- `@LOCATION_REFERENCE`: Sunlit narrow European pedestrian-edge cobblestone parking pocket (`@LOCATION_REFERENCE`) between two café bollards.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit narrow European pedestrian-edge cobblestone parking pocket (`@LOCATION_REFERENCE`) between two café bollards)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-short two-seat matte-alabaster & slate urban micro-EV (`@PRODUCT_REFERENCE`) with wide glass doors and corner-mounted wheels)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Elevated 35mm sidewalk angle as `@PRODUCT_REFERENCE` turns sharply toward the tiny cobblestone pocket between bollards.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` stops cleanly flush with the curb line with generous clearance on both sides.

## Main Production Prompt

### A. Video Objective
Highlight city-friendly micro-footprint convenience and effortless parking.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Ultra-short two-seat matte-alabaster & slate urban micro-EV (`@PRODUCT_REFERENCE`) with wide glass doors and corner-mounted wheels.

### D. Environment, Physical Geography & Prop Continuity
Sunlit narrow European pedestrian-edge cobblestone parking pocket (`@LOCATION_REFERENCE`) between two café bollards. Fixed spatial positions throughout.

### E. Cinematography
35mm elevated sidewalk cinema lens at 24fps, smooth slight pan.

### F. Lighting
Bright crisp morning street sunlight (5000K) casting clean café tree shadows across cobbles.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Elevated 35mm sidewalk angle as `@PRODUCT_REFERENCE` turns sharply toward the tiny cobblestone pocket between bollards.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` stops cleanly flush with the curb line with generous clearance on both sides.

### H. Audio
Soft rubber tire scrub on cobbles, quiet pedestrian-chime EV hum, and calm morning café ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid hitting bollards, warped corner wheels, garbled plates, or crooked doors.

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

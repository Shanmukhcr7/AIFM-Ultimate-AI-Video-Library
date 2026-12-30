# AV-072: The Matte-Burgundy Sport Hatch Amber Tunnel Glide

Category: Automobile and Vehicle Commercials
Subcategory: Sport Hatchbacks & Night Cinema
Concept ID: AV-072
Target Audience: Young urban drivers and hot-hatch fans aged 18–38
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Cruising smoothly through a curved urban concrete underpass (`@LOCATION_REFERENCE`), a matte-burgundy hot hatchback (`@PRODUCT_REFERENCE`) catches rhythmic warm amber overhead light bands across its sculpted fenders and satin-bronze wheels.

## Creative Objective

Create hypnotic nocturnal urban motion highlighting compact hot-hatch stance.

## Why This Concept Works

Rhythmic overhead tunnel lights gliding across matte burgundy paint deliver instant visual momentum.

## Visual Hook

Rhythmic warm amber tunnel reflections sweep smoothly across a sculpted matte-burgundy hot-hatch flank in crisp tracking motion.

## Required References

- `@PRODUCT_REFERENCE`: Sculpted matte-burgundy 5-door hot hatchback (`@PRODUCT_REFERENCE`) with satin-black honeycomb grille and dark bronze multi-spoke wheels.
- `@LOCATION_REFERENCE`: Long curved concrete city underpass tunnel lit by rhythmic overhead amber sodium lamps (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Long curved concrete city underpass tunnel lit by rhythmic overhead amber sodium lamps (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted matte-burgundy 5-door hot hatchback (`@PRODUCT_REFERENCE`) with satin-black honeycomb grille and dark bronze multi-spoke wheels)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm side-tracking shot cruising smoothly beside `@PRODUCT_REFERENCE` as warm amber light bands glide across its matte-burgundy flank.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle arc forward reveals the satin-black honeycomb grille and sharp LED lamps cutting cleanly through the tunnel curve.

## Main Production Prompt

### A. Video Objective
Create hypnotic nocturnal urban motion highlighting compact hot-hatch stance.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Sculpted matte-burgundy 5-door hot hatchback (`@PRODUCT_REFERENCE`) with satin-black honeycomb grille and dark bronze multi-spoke wheels.

### D. Environment, Physical Geography & Prop Continuity
Long curved concrete city underpass tunnel lit by rhythmic overhead amber sodium lamps (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm low side-tracking rig moving alongside the front fender, 24fps.

### F. Lighting
Warm 3000K rhythmic overhead tunnel lamps strobing smoothly in reflections against deep tunnel shadow.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm side-tracking shot cruising smoothly beside `@PRODUCT_REFERENCE` as warm amber light bands glide across its matte-burgundy flank.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle arc forward reveals the satin-black honeycomb grille and sharp LED lamps cutting cleanly through the tunnel curve.

### H. Audio
Crisp resonant turbocharged four-cylinder tunnel echo and clean tire roll on concrete. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh chaotic strobe flashes, warped spinning rims, garbled plates, or floating chassis.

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

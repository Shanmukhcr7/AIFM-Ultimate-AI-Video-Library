# AV-066: The Neon-Lit Rain Puddle EV Silhouette Reflection

Category: Automobile and Vehicle Commercials
Subcategory: Urban EV Cinema
Concept ID: AV-066
Target Audience: Young urban drivers and automotive filmmakers aged 20–42
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Skimming inches above a still rainwater puddle (`@LOCATION_REFERENCE`), the camera frames warm blurred downtown reflections before a silent matte-slate electric fastback (`@PRODUCT_REFERENCE`) rolls gently through the shallow water, rippling the light cleanly.

## Creative Objective

Create a moody, shareable urban automotive visual hook with minimal gear.

## Why This Concept Works

Puddle-reflection shots are a beloved automotive cinematography staple that look effortlessly high-budget.

## Visual Hook

Low puddle-skimming macro reflecting warm street bokeh—until a silent matte-slate electric fastback glides smoothly through the frame.

## Required References

- `@PRODUCT_REFERENCE`: Sleek matte-slate futuristic electric fastback (`@PRODUCT_REFERENCE`) with razor-sharp pixel LED lightbar and illuminated wheel-arch accents.
- `@LOCATION_REFERENCE`: Quiet rain-slicked downtown alley after rain (`@LOCATION_REFERENCE`) with a still foreground asphalt puddle reflecting warm café amber signs.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet rain-slicked downtown alley after rain (`@LOCATION_REFERENCE`) with a still foreground asphalt puddle reflecting warm café amber signs)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek matte-slate futuristic electric fastback (`@PRODUCT_REFERENCE`) with razor-sharp pixel LED lightbar and illuminated wheel-arch accents)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm reflection shot looking into the calm dark puddle mirroring warm amber street lights.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the front tire of `@PRODUCT_REFERENCE` rolls silently through the puddle edge, sending clean concentric ripples across the glowing reflection.

## Main Production Prompt

### A. Video Objective
Create a moody, shareable urban automotive visual hook with minimal gear.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Sleek matte-slate futuristic electric fastback (`@PRODUCT_REFERENCE`) with razor-sharp pixel LED lightbar and illuminated wheel-arch accents.

### D. Environment, Physical Geography & Prop Continuity
Quiet rain-slicked downtown alley after rain (`@LOCATION_REFERENCE`) with a still foreground asphalt puddle reflecting warm café amber signs. Fixed spatial positions throughout.

### E. Cinematography
50mm inverted low-slung puddle-level tripod shot, 24fps, razor-thin foreground focus.

### F. Lighting
Warm 3200K street shopfront bokeh reflected in dark wet asphalt + cool 5800K LED lightbar.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm reflection shot looking into the calm dark puddle mirroring warm amber street lights.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the front tire of `@PRODUCT_REFERENCE` rolls silently through the puddle edge, sending clean concentric ripples across the glowing reflection.

### H. Audio
Crisp gentle shallow-puddle tire splash, whisper-quiet EV pedestrian hum, and soft post-rain city drip. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant muddy tidal wave splashes, garbled neon shop signs, warped wheels, or floating car.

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

# AV-054: The Turbine Aero-Wheel Rim Highway Motion Study

Category: Automobile and Vehicle Commercials
Subcategory: EV Design & Wheels
Concept ID: AV-054
Target Audience: Automotive designers and EV efficiency enthusiasts aged 22–50
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Tracked smoothly from a low axle-height camera rig along a coastal highway (`@LOCATION_REFERENCE`), a machined directional turbine aero wheel (`@PRODUCT_REFERENCE`) spins with hypnotic precision as warm sunlight glints off its beveled blades.

## Creative Objective

Highlight aerodynamic wheel craft and planted highway stability.

## Why This Concept Works

Locked wheel-rig shots turn everyday highway cruising into mesmerizing kinetic industrial design.

## Visual Hook

Low axle-height rig shot locking onto a directional turbine aero wheel spinning seamlessly over blurred golden-hour highway asphalt.

## Required References

- `@PRODUCT_REFERENCE`: Precision machined satin-silver & gloss-black directional turbine aero wheel (`@PRODUCT_REFERENCE`) mounted on a matte-slate electric flagship sedan.
- `@LOCATION_REFERENCE`: Smooth dark coastal highway asphalt (`@LOCATION_REFERENCE`) blurring cleanly in golden-hour tracking motion.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Smooth dark coastal highway asphalt (`@LOCATION_REFERENCE`) blurring cleanly in golden-hour tracking motion)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Precision machined satin-silver & gloss-black directional turbine aero wheel (`@PRODUCT_REFERENCE`) mounted on a matte-slate electric flagship sedan)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm axle-level shot as `@PRODUCT_REFERENCE` spins smoothly at steady highway cruise speed above crisp asphalt grain.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle camera tilt glides upward along the sculpted matte-slate fender line catching golden sunset horizon.

## Main Production Prompt

### A. Video Objective
Highlight aerodynamic wheel craft and planted highway stability.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Precision machined satin-silver & gloss-black directional turbine aero wheel (`@PRODUCT_REFERENCE`) mounted on a matte-slate electric flagship sedan.

### D. Environment, Physical Geography & Prop Continuity
Smooth dark coastal highway asphalt (`@LOCATION_REFERENCE`) blurring cleanly in golden-hour tracking motion. Fixed spatial positions throughout.

### E. Cinematography
50mm low axle-mounted tracking rig locked cleanly on the spinning wheel hub, 24fps.

### F. Lighting
Warm 4000K golden-hour coastal sunlight skimming across beveled silver turbine spokes.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm axle-level shot as `@PRODUCT_REFERENCE` spins smoothly at steady highway cruise speed above crisp asphalt grain.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle camera tilt glides upward along the sculpted matte-slate fender line catching golden sunset horizon.

### H. Audio
Clean rhythmic tire-on-asphalt highway hum and gentle aerodynamic wind whisper. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid wobbly oval spinning tire, flickering spokes, garbled tire sidewall letters, or scraping fender.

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

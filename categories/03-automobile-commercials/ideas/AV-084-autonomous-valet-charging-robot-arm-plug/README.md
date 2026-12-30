# AV-084: The Articulated Matte-White EV Robotic Charge Arm

Category: Automobile and Vehicle Commercials
Subcategory: Future Mobility & Robotics
Concept ID: AV-084
Target Audience: EV tech enthusiasts, fleet operators, and robotics viewers aged 24–55
Recommended Platform: LinkedIn Video / YouTube Shorts / Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a spotless architectural charging bay (`@LOCATION_REFERENCE`), a sleek matte-white articulated robotic arm (`@PRODUCT_REFERENCE`) glides smoothly into position and seats the DC fast-charge nozzle cleanly into a parked electric sedan.

## Creative Objective

Visualize calm, effortless hands-free automated fast charging.

## Why This Concept Works

Smooth non-threatening industrial white robotics in clean daylight makes automated charging feel imminent and trustworthy.

## Visual Hook

A sleek white articulated charging arm tracks cleanly into alignment and plugs itself silently into a parked EV's open charge port.

## Required References

- `@PRODUCT_REFERENCE`: Sleek matte-white articulated robotic EV fast-charging arm (`@PRODUCT_REFERENCE`) with optical alignment ring gliding smoothly toward a matte-silver EV charge port.
- `@LOCATION_REFERENCE`: Spotless minimalist architectural future charging bay (`@LOCATION_REFERENCE`) with soft overhead diffused skylight.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Spotless minimalist architectural future charging bay (`@LOCATION_REFERENCE`) with soft overhead diffused skylight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek matte-white articulated robotic EV fast-charging arm (`@PRODUCT_REFERENCE`) with optical alignment ring gliding smoothly toward a matte-silver EV charge port)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm side shot as the articulated arm of `@PRODUCT_REFERENCE` extends gracefully toward the open charge port of the parked EV.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the optical ring aligns cleanly and seats the connector flush into the fender port with a soft cyan status glow.

## Main Production Prompt

### A. Video Objective
Visualize calm, effortless hands-free automated fast charging.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Sleek matte-white articulated robotic EV fast-charging arm (`@PRODUCT_REFERENCE`) with optical alignment ring gliding smoothly toward a matte-silver EV charge port.

### D. Environment, Physical Geography & Prop Continuity
Spotless minimalist architectural future charging bay (`@LOCATION_REFERENCE`) with soft overhead diffused skylight. Fixed spatial positions throughout.

### E. Cinematography
50mm tripod slider tracking the robotic nozzle alignment into the fender port, 24fps.

### F. Lighting
Clean bright architectural skylight (5400K) grazing matte white arm segments and silver bodywork.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm side shot as the articulated arm of `@PRODUCT_REFERENCE` extends gracefully toward the open charge port of the parked EV.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the optical ring aligns cleanly and seats the connector flush into the fender port with a soft cyan status glow.

### H. Audio
Whisper-quiet precision stepper servo glide and solid high-voltage connector lock click. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid scary sci-fi laser beams, electric sparks, crooked disjointed robot arms, or garbled kiosk screens.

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

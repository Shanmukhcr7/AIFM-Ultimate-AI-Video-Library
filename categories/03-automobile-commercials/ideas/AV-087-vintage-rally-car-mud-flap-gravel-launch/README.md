# AV-087: The Heritage Rally Mudflap Gravel Launch Macro

Category: Automobile and Vehicle Commercials
Subcategory: Heritage Motorsport & Rally
Concept ID: AV-087
Target Audience: Rally fans, classic car modifiers, and motorsport photographers aged 18–48
Recommended Platform: TikTok / YouTube Shorts / Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Poised on a damp forest gravel stage (`@LOCATION_REFERENCE`), a classic boxy white rally sedan (`@PRODUCT_REFERENCE`) revs crisply and launches forward, flexing its red rally mudflap as sharp gravel stones spray cleanly backward.

## Creative Objective

Capture raw mechanical gravel-launch energy in a tight kinetic macro.

## Why This Concept Works

Tight mudflap-and-tire gravel launches deliver visceral motorsport impact in under 10 seconds.

## Visual Hook

Low rear-bumper macro locked inches behind a red rally mudflap—until four tires claw gravel cleanly into a furious forest launch.

## Required References

- `@PRODUCT_REFERENCE`: Rear quarter & red rally mudflap (`@PRODUCT_REFERENCE`) of a classic boxy white homologation rally sedan with white turbofan-style wheels.
- `@LOCATION_REFERENCE`: Damp forest gravel stage starting line at crisp morning (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Damp forest gravel stage starting line at crisp morning (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Rear quarter & red rally mudflap (`@PRODUCT_REFERENCE`) of a classic boxy white homologation rally sedan with white turbofan-style wheels)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up of the stationary white wheel and red mudflap of `@PRODUCT_REFERENCE` vibrating gently at stage launch idle.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the tire bites violently into damp gravel, flexing the red mudflap backward as clean stone spray arcs past camera.

## Main Production Prompt

### A. Video Objective
Capture raw mechanical gravel-launch energy in a tight kinetic macro.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Rear quarter & red rally mudflap (`@PRODUCT_REFERENCE`) of a classic boxy white homologation rally sedan with white turbofan-style wheels.

### D. Environment, Physical Geography & Prop Continuity
Damp forest gravel stage starting line at crisp morning (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm low gravel-level tripod shot locked tight behind the rear wheel and red mudflap, 24fps.

### F. Lighting
Crisp cool morning forest daylight (5600K) making the red mudflap and flying pebbles pop against damp grey gravel.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up of the stationary white wheel and red mudflap of `@PRODUCT_REFERENCE` vibrating gently at stage launch idle.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the tire bites violently into damp gravel, flexing the red mudflap backward as clean stone spray arcs past camera.

### H. Audio
Crisp anti-lag turbo pops, explosive gravel stone spray against wheel-arch liner, and raspy rally exhaust roar away. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant billowing dust hiding frame, warped wheel spokes, garbled mudflap logos, or shaky camera.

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

# AV-061: The Brushed-Titanium Valved Exhaust Cold-Start Vapor

Category: Automobile and Vehicle Commercials
Subcategory: Performance Sound & Engineering
Concept ID: AV-061
Target Audience: Sports-car buyers and automotive acoustics enthusiasts aged 18–48
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Parked in a crisp blue-dawn driveway (`@LOCATION_REFERENCE`), the quad burnt-titanium exhaust tips (`@PRODUCT_REFERENCE`) of a matte-obsidian coupe awaken with a crisp cold-start bark and gentle rhythmic morning vapor.

## Creative Objective

Showcase acoustic valve character and heat-tinted titanium metallurgy.

## Why This Concept Works

Cold-start exhaust shorts consistently achieve highest replay rates across automotive social platforms.

## Visual Hook

Low diffuser macro at crisp blue dawn—internal exhaust valves snap open as clean white condensation vapor pulses rhythmically.

## Required References

- `@PRODUCT_REFERENCE`: Quad-tip burnt-titanium valved sport exhaust diffuser (`@PRODUCT_REFERENCE`) integrated into a matte-obsidian rear bumper.
- `@LOCATION_REFERENCE`: Crisp frost-chilled concrete driveway at cool blue dawn (`@LOCATION_REFERENCE`) with clean light condensation mist.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Crisp frost-chilled concrete driveway at cool blue dawn (`@LOCATION_REFERENCE`) with clean light condensation mist)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Quad-tip burnt-titanium valved sport exhaust diffuser (`@PRODUCT_REFERENCE`) integrated into a matte-obsidian rear bumper)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up on the silent quad titanium tips of `@PRODUCT_REFERENCE` in crisp dawn stillness.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, internal butterfly valves click open cleanly and warm white condensation vapor pulses evenly from all four tips.

## Main Production Prompt

### A. Video Objective
Showcase acoustic valve character and heat-tinted titanium metallurgy.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Quad-tip burnt-titanium valved sport exhaust diffuser (`@PRODUCT_REFERENCE`) integrated into a matte-obsidian rear bumper.

### D. Environment, Physical Geography & Prop Continuity
Crisp frost-chilled concrete driveway at cool blue dawn (`@LOCATION_REFERENCE`) with clean light condensation mist. Fixed spatial positions throughout.

### E. Cinematography
85mm low diffuser-level slider pushing gently toward the burnt-blue titanium tips, 24fps.

### F. Lighting
Cool blue-hour dawn ambient (6400K) catching iridescent blue-gold heat tint on brushed titanium.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up on the silent quad titanium tips of `@PRODUCT_REFERENCE` in crisp dawn stillness.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, internal butterfly valves click open cleanly and warm white condensation vapor pulses evenly from all four tips.

### H. Audio
Crisp metallic valve actuator click, explosive resonant cold-start exhaust bark settling into a deep rhythmic burble. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid black dirty soot clouds, melting plastic diffuser, asymmetrical extra tips, or shaky camera.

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

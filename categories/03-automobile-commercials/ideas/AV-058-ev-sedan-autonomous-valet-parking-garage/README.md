# AV-058: The Driverless EV Self-Park Evening Concrete Bay

Category: Automobile and Vehicle Commercials
Subcategory: Autonomous & Smart Mobility
Concept ID: AV-058
Target Audience: Tech-forward car buyers and urban commuters aged 26–52
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a spotless architectural concrete garage (`@LOCATION_REFERENCE`), an empty matte-silver electric sedan (`@PRODUCT_REFERENCE`) glows subtle cyan on its mirror indicators and glides smoothly backward into a marked parking bay.

## Creative Objective

Showcase calm, trustworthy automated valet parking precision.

## Why This Concept Works

Showing the empty driver seat clearly through side glass while the wheels steer smoothly proves self-parking instantly.

## Visual Hook

With zero driver behind the wheel, a sleek silver EV turns its front wheels smoothly and reverses cleanly between crisp white bay lines.

## Required References

- `@PRODUCT_REFERENCE`: Sleek matte-silver flagship electric sedan (`@PRODUCT_REFERENCE`) with soft cyan autonomous-indicator mirror LEDs and empty driver seat.
- `@LOCATION_REFERENCE`: Clean minimalist architectural concrete underground garage (`@LOCATION_REFERENCE`) with crisp white floor markings and warm linear ceiling light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean minimalist architectural concrete underground garage (`@LOCATION_REFERENCE`) with crisp white floor markings and warm linear ceiling light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek matte-silver flagship electric sedan (`@PRODUCT_REFERENCE`) with soft cyan autonomous-indicator mirror LEDs and empty driver seat)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Medium 35mm shot looking clearly through the driver window showing the empty cabin as `@PRODUCT_REFERENCE` turns its front wheels smoothly.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` glides smoothly backward, straightening its wheels cleanly inside the painted white bay and folding its side mirrors.

## Main Production Prompt

### A. Video Objective
Showcase calm, trustworthy automated valet parking precision.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Sleek matte-silver flagship electric sedan (`@PRODUCT_REFERENCE`) with soft cyan autonomous-indicator mirror LEDs and empty driver seat.

### D. Environment, Physical Geography & Prop Continuity
Clean minimalist architectural concrete underground garage (`@LOCATION_REFERENCE`) with crisp white floor markings and warm linear ceiling light. Fixed spatial positions throughout.

### E. Cinematography
35mm tripod slider panning smoothly beside the front quarter and clear side window, 24fps.

### F. Lighting
Clean neutral 5000K overhead linear ceiling fixtures reflecting smoothly across matte silver bodywork.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Medium 35mm shot looking clearly through the driver window showing the empty cabin as `@PRODUCT_REFERENCE` turns its front wheels smoothly.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` glides smoothly backward, straightening its wheels cleanly inside the painted white bay and folding its side mirrors.

### H. Audio
Whisper-quiet electric servo steering hum, soft tire roll on smooth epoxy concrete, and clean mirror-fold whisper. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid phantom ghost driver appearing, hitting concrete pillars, garbled garage wall numbers, or jerky car jump.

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

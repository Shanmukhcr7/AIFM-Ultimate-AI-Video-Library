# AV-100: The Electric Flagship GT Ocean Causeway Sunrise Finale

Category: Automobile and Vehicle Commercials
Subcategory: Flagship Brand Cinema
Concept ID: AV-100
Target Audience: Global automotive enthusiasts and EV flagship buyers aged 24–60
Recommended Platform: YouTube / Instagram Reels / Broadcast (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Closing Category 03 on a grand cinematic scale, a pearl-titanium electric flagship GT (`@PRODUCT_REFERENCE`) glides effortlessly across a sweeping ocean causeway at golden sunrise (`@LOCATION_REFERENCE`), framed by calm sea mist and warm horizon gold.

## Creative Objective

Deliver an iconic flagship grand-touring finale uniting clean electric engineering and timeless coastal cinema.

## Why This Concept Works

An elevated ocean-causeway sunrise glide is the quintessential automotive brand-anthem closing shot.

## Visual Hook

Sweeping low-altitude aerial-style tracking glide ahead of a pearl-titanium flagship GT carving effortlessly across an open ocean sunrise causeway.

## Required References

- `@PRODUCT_REFERENCE`: Flagship pearl-titanium electric grand tourer (`@PRODUCT_REFERENCE`) with sculpted active aero louvers, diamond-cut turbine wheels, and crisp horizontal LED signature.
- `@LOCATION_REFERENCE`: Sweeping elevated concrete ocean causeway bridge (`@LOCATION_REFERENCE`) spanning calm golden-blue sunrise sea toward distant misty islands.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sweeping elevated concrete ocean causeway bridge (`@LOCATION_REFERENCE`) spanning calm golden-blue sunrise sea toward distant misty islands)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Flagship pearl-titanium electric grand tourer (`@PRODUCT_REFERENCE`) with sculpted active aero louvers, diamond-cut turbine wheels, and crisp horizontal LED signature)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Low 35mm front-three-quarter tracking glide ahead of `@PRODUCT_REFERENCE` slicing smoothly across the elevated ocean causeway in crisp morning light.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the camera rises gracefully higher and wider as `@PRODUCT_REFERENCE` glides smoothly toward distant sunlit misty islands.

## Main Production Prompt

### A. Video Objective
Deliver an iconic flagship grand-touring finale uniting clean electric engineering and timeless coastal cinema.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Flagship pearl-titanium electric grand tourer (`@PRODUCT_REFERENCE`) with sculpted active aero louvers, diamond-cut turbine wheels, and crisp horizontal LED signature.

### D. Environment, Physical Geography & Prop Continuity
Sweeping elevated concrete ocean causeway bridge (`@LOCATION_REFERENCE`) spanning calm golden-blue sunrise sea toward distant misty islands. Fixed spatial positions throughout.

### E. Cinematography
35mm stabilized low-altitude tracking arm rising smoothly from bumper height into sweeping causeway vista, 24fps.

### F. Lighting
Warm 4000K golden sunrise horizon glow reflecting off pearl-titanium bodywork and calm morning sea.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Low 35mm front-three-quarter tracking glide ahead of `@PRODUCT_REFERENCE` slicing smoothly across the elevated ocean causeway in crisp morning light.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the camera rises gracefully higher and wider as `@PRODUCT_REFERENCE` glides smoothly toward distant sunlit misty islands.

### H. Audio
Clean aerodynamic ocean-breeze rush, whisper-quiet electric drivetrain hum, and serene distant morning waves. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid warped spinning wheels, crooked bridge guardrails, garbled license plates, or blown-out sun glare.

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

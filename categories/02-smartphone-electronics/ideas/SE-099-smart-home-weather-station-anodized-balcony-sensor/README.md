# SE-099: The Cylindrical Aluminum Outdoor Smart Weather Sensor

Category: Smartphone and Electronics Advertisements
Subcategory: Smart Home & Weather Tech
Concept ID: SE-099
Target Audience: Homeowners, gardeners, and weather enthusiasts aged 28–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Mounted cleanly on a cedar garden deck railing (`@LOCATION_REFERENCE`), an anodized-aluminum smart weather cylinder (`@PRODUCT_REFERENCE`) catches soft morning sunbeams breaking through post-rain pine mist.

## Creative Objective

Show weatherproof architectural build quality and calm outdoor sensor integration.

## Why This Concept Works

Replacing ugly beige plastic backyard gauges with a bead-blasted aluminum cylinder appeals to design-minded homeowners.

## Visual Hook

Fresh morning rain droplets glisten on precision aluminum louver vents of a minimalist wireless outdoor weather cylinder.

## Required References

- `@PRODUCT_REFERENCE`: Sleek cylindrical bead-blasted anodized-aluminum outdoor smart weather sensor (`@PRODUCT_REFERENCE`) with precision louver vents and matte white weatherproof cap.
- `@LOCATION_REFERENCE`: Damp cedar garden deck railing after a fresh morning rain (`@LOCATION_REFERENCE`) overlooking soft misty green pine trees.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/vehicle-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Damp cedar garden deck railing after a fresh morning rain (`@LOCATION_REFERENCE`) overlooking soft misty green pine trees)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek cylindrical bead-blasted anodized-aluminum outdoor smart weather sensor (`@PRODUCT_REFERENCE`) with precision louver vents and matte white weatherproof cap)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 85mm slider glide past wet cedar rail toward the precision louver vents of `@PRODUCT_REFERENCE` beaded with fresh raindrops.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a single clear droplet falls cleanly from the lower aluminum rim as soft sunlight warms the misty pines behind.

## Main Production Prompt

### A. Video Objective
Show weatherproof architectural build quality and calm outdoor sensor integration.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Sleek cylindrical bead-blasted anodized-aluminum outdoor smart weather sensor (`@PRODUCT_REFERENCE`) with precision louver vents and matte white weatherproof cap.

### D. Environment, Physical Geography & Prop Continuity
Damp cedar garden deck railing after a fresh morning rain (`@LOCATION_REFERENCE`) overlooking soft misty green pine trees. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime on slow lateral slider, 24fps, crisp raindrop focus.

### F. Lighting
Fresh post-rain morning sunlight (5200K) breaking through cool pine mist.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 85mm slider glide past wet cedar rail toward the precision louver vents of `@PRODUCT_REFERENCE` beaded with fresh raindrops.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a single clear droplet falls cleanly from the lower aluminum rim as soft sunlight warms the misty pines behind.

### H. Audio
Crisp single water droplet drip onto wet cedar wood and gentle morning garden birdsong. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid spinning plastic wind cups, visible ugly solar wires, garbled brand decals, or distorted louvers.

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
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & commercial showcase patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

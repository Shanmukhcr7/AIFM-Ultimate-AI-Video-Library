# AV-051: The Vehicle-to-Home EV Power Backup Rainy Night

Category: Automobile and Vehicle Commercials
Subcategory: EV Technology & Energy Resilience
Concept ID: AV-051
Target Audience: Homeowners, families, and EV tech buyers aged 28–58
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

During a rainy evening storm outside a modern glass-walled home (`@LOCATION_REFERENCE`), a matte-graphite electric SUV (`@PRODUCT_REFERENCE`) sits calmly connected to its bidirectional wall dock while warm golden living-room lights glow uninterrupted.

## Creative Objective

Communicate real-world vehicle-to-home energy resilience during power outages.

## Why This Concept Works

Turning an EV into a silent whole-home backup battery speaks directly to family security.

## Visual Hook

While wind and rain sweep dark neighborhood trees outside, a plugged-in electric SUV keeps warm golden home lights glowing calmly inside.

## Required References

- `@PRODUCT_REFERENCE`: Matte-graphite flagship electric SUV (`@PRODUCT_REFERENCE`) parked in a modern glass-walled garage connected via sleek bidirectional wall charger.
- `@LOCATION_REFERENCE`: Rain-lashed modern architectural suburban home at night (`@LOCATION_REFERENCE`) with warm golden interior living-room windows glowing steadily.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Rain-lashed modern architectural suburban home at night (`@LOCATION_REFERENCE`) with warm golden interior living-room windows glowing steadily)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-graphite flagship electric SUV (`@PRODUCT_REFERENCE`) parked in a modern glass-walled garage connected via sleek bidirectional wall charger)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Wide 35mm architectural shot in steady evening rain showing `@PRODUCT_REFERENCE` connected cleanly inside the warm-lit glass carport.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle push-in toward the illuminated bidirectional wall charger and warm glowing home windows holding steady through the rain.

## Main Production Prompt

### A. Video Objective
Communicate real-world vehicle-to-home energy resilience during power outages.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Matte-graphite flagship electric SUV (`@PRODUCT_REFERENCE`) parked in a modern glass-walled garage connected via sleek bidirectional wall charger.

### D. Environment, Physical Geography & Prop Continuity
Rain-lashed modern architectural suburban home at night (`@LOCATION_REFERENCE`) with warm golden interior living-room windows glowing steadily. Fixed spatial positions throughout.

### E. Cinematography
35mm architectural exterior tripod shot looking cleanly through rain toward the glowing home and garage, 24fps.

### F. Lighting
Cool stormy blue-grey rain night (6500K) contrasted against warm 2900K home interior glow and subtle charger status bar.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Wide 35mm architectural shot in steady evening rain showing `@PRODUCT_REFERENCE` connected cleanly inside the warm-lit glass carport.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle push-in toward the illuminated bidirectional wall charger and warm glowing home windows holding steady through the rain.

### H. Audio
Steady soothing evening rain patter on glass and leaves with calm home stillness. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid violent lightning explosions, flickering strobe lights, garbled charger screen text, or crooked garage pillars.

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

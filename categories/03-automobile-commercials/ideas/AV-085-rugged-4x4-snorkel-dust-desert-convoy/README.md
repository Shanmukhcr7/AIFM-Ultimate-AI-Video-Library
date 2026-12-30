# AV-085: The Raised-Intake Expedition 4x4 Desert Silt Dust

Category: Automobile and Vehicle Commercials
Subcategory: Expedition & Rally Raid
Concept ID: AV-085
Target Audience: Desert expedition builders and overland adventurers aged 24–55
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Charging steadily across a sun-baked desert playa (`@LOCATION_REFERENCE`), a matte-sand expedition 4x4 (`@PRODUCT_REFERENCE`) with raised A-pillar snorkel slices cleanly through fine golden silt dust with amber rally lamps glowing.

## Creative Objective

Showcase expedition-grade dust filtration and commanding overland endurance.

## Why This Concept Works

Amber rally lamps piercing golden desert silt behind a raised-snorkel 4x4 scream genuine trans-continental capability.

## Visual Hook

Amber grille lamps glow sharply through fine golden desert silt as a raised-snorkel expedition 4x4 powers steadily across an open playa.

## Required References

- `@PRODUCT_REFERENCE`: Expedition-prepped matte-sand 4x4 wagon (`@PRODUCT_REFERENCE`) fitted with satin-black A-pillar raised air-intake snorkel, amber rally grille lamps, and dusty all-terrain tires.
- `@LOCATION_REFERENCE`: Vast sun-baked desert playa trail at late afternoon (`@LOCATION_REFERENCE`) with soft golden silt dust billowing behind.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Vast sun-baked desert playa trail at late afternoon (`@LOCATION_REFERENCE`) with soft golden silt dust billowing behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Expedition-prepped matte-sand 4x4 wagon (`@PRODUCT_REFERENCE`) fitted with satin-black A-pillar raised air-intake snorkel, amber rally grille lamps, and dusty all-terrain tires)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Low 50mm front-three-quarter tracking shot as `@PRODUCT_REFERENCE` powers steadily forward kicking fine golden silt around its dusty all-terrain tires.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle camera rise frames the satin-black A-pillar snorkel and glowing amber grille lamps against vast desert horizon.

## Main Production Prompt

### A. Video Objective
Showcase expedition-grade dust filtration and commanding overland endurance.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Expedition-prepped matte-sand 4x4 wagon (`@PRODUCT_REFERENCE`) fitted with satin-black A-pillar raised air-intake snorkel, amber rally grille lamps, and dusty all-terrain tires.

### D. Environment, Physical Geography & Prop Continuity
Vast sun-baked desert playa trail at late afternoon (`@LOCATION_REFERENCE`) with soft golden silt dust billowing behind. Fixed spatial positions throughout.

### E. Cinematography
50mm low chase-vehicle tracking shot hovering beside the front fender and snorkel, 24fps.

### F. Lighting
Rich warm 4000K late-afternoon desert sun backlighting fine airborne silt dust.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Low 50mm front-three-quarter tracking shot as `@PRODUCT_REFERENCE` powers steadily forward kicking fine golden silt around its dusty all-terrain tires.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle camera rise frames the satin-black A-pillar snorkel and glowing amber grille lamps against vast desert horizon.

### H. Audio
Deep steady expedition diesel/turbo pull, crisp dry silt spray against wheel wells, and sweeping desert wind. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid opaque dust hiding the entire truck, warped spinning rims, garbled sponsor decals, or floating chassis.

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

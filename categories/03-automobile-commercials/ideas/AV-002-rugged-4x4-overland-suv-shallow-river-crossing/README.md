# AV-002: The Matte-Olive 4x4 Overland SUV Glacial River Crossing

Category: Automobile and Vehicle Commercials
Subcategory: Off-Road & 4x4 SUVs
Concept ID: AV-002
Target Audience: Overlanders, adventure families, and rugged SUV buyers aged 26–55
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a misty alpine river ford (`@LOCATION_REFERENCE`), a matte-olive 4x4 overland SUV (`@PRODUCT_REFERENCE`) crawls steadily through crystal-clear shallow water over river cobbles with slow, deliberate suspension articulation.

## Creative Objective

Communicate authentic low-range traction and rugged expedition capability.

## Why This Concept Works

Slow, controlled river-cobble crawling proves real off-road composure far better than chaotic mud spinning.

## Visual Hook

Knobby all-terrain tires drop smoothly into crystal-clear shallow river stone—sending clean backlit water arcs around squared olive fenders.

## Required References

- `@PRODUCT_REFERENCE`: Boxy heritage-inspired matte-olive 4x4 overland SUV (`@PRODUCT_REFERENCE`) with satin-black steel wheels, all-terrain tires, and roof rack.
- `@LOCATION_REFERENCE`: Crystal-clear rocky alpine glacial river ford (`@LOCATION_REFERENCE`) flanked by pine forests and misty morning peaks.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/vehicle-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Crystal-clear rocky alpine glacial river ford (`@LOCATION_REFERENCE`) flanked by pine forests and misty morning peaks)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Boxy heritage-inspired matte-olive 4x4 overland SUV (`@PRODUCT_REFERENCE`) with satin-black steel wheels, all-terrain tires, and roof rack)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Low water-level 50mm shot as the front all-terrain tire of `@PRODUCT_REFERENCE` rolls deliberately off the gravel bank into clear shallow river water.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, smooth three-quarter tracking shot as `@PRODUCT_REFERENCE` pushes a clean symmetrical bow wave through clear sunlit water.

## Main Production Prompt

### A. Video Objective
Communicate authentic low-range traction and rugged expedition capability.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Boxy heritage-inspired matte-olive 4x4 overland SUV (`@PRODUCT_REFERENCE`) with satin-black steel wheels, all-terrain tires, and roof rack.

### D. Environment, Physical Geography & Prop Continuity
Crystal-clear rocky alpine glacial river ford (`@LOCATION_REFERENCE`) flanked by pine forests and misty morning peaks. Fixed spatial positions throughout.

### E. Cinematography
50mm low water-level cinema gimbal tracking smoothly alongside the front fender, 24fps.

### F. Lighting
Crisp golden morning sunbeams (4500K) backlighting clear water spray against dark pine shadow.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Low water-level 50mm shot as the front all-terrain tire of `@PRODUCT_REFERENCE` rolls deliberately off the gravel bank into clear shallow river water.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, smooth three-quarter tracking shot as `@PRODUCT_REFERENCE` pushes a clean symmetrical bow wave through clear sunlit water.

### H. Audio
Deep calm low-RPM diesel/hybrid crawl hum, crisp pebble crunch under rubber, and rushing clear river water splash. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid deformed square wheels, floating vehicle, muddy ink splashes, or garbled grille badges.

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
- **Duration:** 15 seconds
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

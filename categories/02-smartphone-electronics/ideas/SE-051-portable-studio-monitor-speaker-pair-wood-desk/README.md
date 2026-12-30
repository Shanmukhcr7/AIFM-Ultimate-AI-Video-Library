# SE-051: The Compact Bi-Amped Studio Monitor Desk Reveal

Category: Smartphone and Electronics Advertisements
Subcategory: Hi-Fi & Creator Audio
Concept ID: SE-051
Target Audience: Bedroom music producers, video editors, and audiophiles aged 18–42
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Positioned on angled isolation pads atop a walnut studio desk (`@LOCATION_REFERENCE`), a compact pair of bi-amped studio monitors (`@PRODUCT_REFERENCE`) is revealed via a smooth diagonal slider sweep catching crisp spun-copper tweeter reflections.

## Creative Objective

Showcase acoustic precision, compact desktop footprint, and warm studio industrial design.

## Why This Concept Works

Spun-copper acoustic waveguides catching warm rim light immediately signal studio authority.

## Visual Hook

Smooth macro sweep glides past a spun-copper tweeter waveguide into clean symmetrical stereo monitor framing.

## Required References

- `@PRODUCT_REFERENCE`: Matched pair of compact matte-black & brushed-copper waveguide desktop studio monitor speakers (`@PRODUCT_REFERENCE`) resting on angled isolation pads.
- `@LOCATION_REFERENCE`: Minimalist walnut music-production desk (`@LOCATION_REFERENCE`) against warm acoustic wood-slat wall panels.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist walnut music-production desk (`@LOCATION_REFERENCE`) against warm acoustic wood-slat wall panels)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matched pair of compact matte-black & brushed-copper waveguide desktop studio monitor speakers (`@PRODUCT_REFERENCE`) resting on angled isolation pads)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Close 50mm slider glide starting on the brushed-copper tweeter waveguide of the left monitor (`@PRODUCT_REFERENCE`), moving smoothly diagonally backward.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera settles into a balanced symmetrical desktop hero frame showing both compact monitors aligned on the walnut desk.

## Main Production Prompt

### A. Video Objective
Showcase acoustic precision, compact desktop footprint, and warm studio industrial design.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Matched pair of compact matte-black & brushed-copper waveguide desktop studio monitor speakers (`@PRODUCT_REFERENCE`) resting on angled isolation pads.

### D. Environment, Physical Geography & Prop Continuity
Minimalist walnut music-production desk (`@LOCATION_REFERENCE`) against warm acoustic wood-slat wall panels. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema prime on smooth diagonal motorized slider, 24fps, rack focus from left tweeter to full stereo pair.

### F. Lighting
Warm 3400K studio bias light behind acoustic slats + crisp soft top key tracing matte cabinets and copper waveguides.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Close 50mm slider glide starting on the brushed-copper tweeter waveguide of the left monitor (`@PRODUCT_REFERENCE`), moving smoothly diagonally backward.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera settles into a balanced symmetrical desktop hero frame showing both compact monitors aligned on the walnut desk.

### H. Audio
Clean low acoustic studio room tone with one subtle warm resonant chord swell decaying naturally. No vocals.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid mismatched speaker sizes, warped woofer cones, cluttered loose wires, or flickering wood slats.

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

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested

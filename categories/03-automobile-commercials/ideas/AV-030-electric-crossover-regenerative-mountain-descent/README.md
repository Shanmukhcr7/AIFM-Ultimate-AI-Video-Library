# AV-030: The Pearl-Silver EV Crossover Foggy Switchback Glide

Category: Automobile and Vehicle Commercials
Subcategory: Electric SUVs & Crossovers
Concept ID: AV-030
Target Audience: Eco-conscious families and mountain commuters aged 28–55
Recommended Platform: YouTube / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Descending a misty emerald mountain switchback (`@LOCATION_REFERENCE`), a pearl-silver electric crossover (`@PRODUCT_REFERENCE`) rounds a damp hairpin smoothly with its ruby rear lightbar glowing softly as regenerative braking lights flare gently.

## Creative Objective

Showcase serene one-pedal mountain descent control and zero tailpipe smoke in pristine nature.

## Why This Concept Works

Silent EV descent through misty green highlands creates effortless harmony between tech and landscape.

## Visual Hook

Gliding silently down a misty emerald highland switchback, a crisp ruby rear lightbar glows softly through cool morning cloud.

## Required References

- `@PRODUCT_REFERENCE`: Aerodynamic pearl-silver electric crossover SUV (`@PRODUCT_REFERENCE`) with flush aero wheel covers and full-width ruby rear lightbar.
- `@LOCATION_REFERENCE`: Misty highland mountain pass hairpin road (`@LOCATION_REFERENCE`) surrounded by emerald tea-terrace hills at dawn.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Misty highland mountain pass hairpin road (`@LOCATION_REFERENCE`) surrounded by emerald tea-terrace hills at dawn)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Aerodynamic pearl-silver electric crossover SUV (`@PRODUCT_REFERENCE`) with flush aero wheel covers and full-width ruby rear lightbar)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 50mm elevated tracking shot as `@PRODUCT_REFERENCE` enters the misty emerald hairpin cleanly from frame-left.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` glides steadily down the wet switchback as its ruby rear lightbar brightens gently on regenerative deceleration.

## Main Production Prompt

### A. Video Objective
Showcase serene one-pedal mountain descent control and zero tailpipe smoke in pristine nature.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Aerodynamic pearl-silver electric crossover SUV (`@PRODUCT_REFERENCE`) with flush aero wheel covers and full-width ruby rear lightbar.

### D. Environment, Physical Geography & Prop Continuity
Misty highland mountain pass hairpin road (`@LOCATION_REFERENCE`) surrounded by emerald tea-terrace hills at dawn. Fixed spatial positions throughout.

### E. Cinematography
50mm elevated roadside tracking pan following the smooth hairpin curve, 24fps.

### F. Lighting
Soft cool highland dawn mist (6000K) + crisp ruby-red rear lightbar reflection on damp asphalt.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 50mm elevated tracking shot as `@PRODUCT_REFERENCE` enters the misty emerald hairpin cleanly from frame-left.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` glides steadily down the wet switchback as its ruby rear lightbar brightens gently on regenerative deceleration.

### H. Audio
Soft wet tire whisper on asphalt, calm electric regen hum, and peaceful misty highland breeze. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid exhaust smoke plumes, warped aero wheels, garbled plates, or jerky downhill teleporting.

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

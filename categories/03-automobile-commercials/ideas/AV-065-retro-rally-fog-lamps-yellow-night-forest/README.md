# AV-065: The Classic Amber Fog-Lamp Pod Misty Pine Night

Category: Automobile and Vehicle Commercials
Subcategory: Heritage Rally & Lighting
Concept ID: AV-065
Target Audience: Classic rally fans and night-driving enthusiasts aged 20–50
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Poised on a misty nocturnal forest lane (`@LOCATION_REFERENCE`), a classic matte-ivory rally coupe (`@PRODUCT_REFERENCE`) switches on its quad round selective-yellow rally pods, slicing warm golden light beams through swirling forest fog.

## Creative Objective

Capture pure vintage night-stage rally atmosphere and warm fluted glass character.

## Why This Concept Works

Selective-yellow fluted rally lamps cutting through real pine mist create instant nostalgic cinema.

## Visual Hook

Four round selective-yellow fluted rally fog lamps ignite sequentially—carving warm golden beams through dense midnight pine mist.

## Required References

- `@PRODUCT_REFERENCE`: Matte-ivory classic 1980s coupe nose (`@PRODUCT_REFERENCE`) equipped with four round matte-black rally light pods and selective-yellow fluted glass fog lenses.
- `@LOCATION_REFERENCE`: Damp misty nocturnal pine forest asphalt lane (`@LOCATION_REFERENCE`) swirling with cool evening ground fog.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Damp misty nocturnal pine forest asphalt lane (`@LOCATION_REFERENCE`) swirling with cool evening ground fog)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-ivory classic 1980s coupe nose (`@PRODUCT_REFERENCE`) equipped with four round matte-black rally light pods and selective-yellow fluted glass fog lenses)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm front-three-quarter shot of `@PRODUCT_REFERENCE` silhouetted softly in cool blue pine mist.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the quad round yellow rally lamps ignite cleanly with warm filament ramp-up, illuminating swirling mist ahead.

## Main Production Prompt

### A. Video Objective
Capture pure vintage night-stage rally atmosphere and warm fluted glass character.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Matte-ivory classic 1980s coupe nose (`@PRODUCT_REFERENCE`) equipped with four round matte-black rally light pods and selective-yellow fluted glass fog lenses.

### D. Environment, Physical Geography & Prop Continuity
Damp misty nocturnal pine forest asphalt lane (`@LOCATION_REFERENCE`) swirling with cool evening ground fog. Fixed spatial positions throughout.

### E. Cinematography
50mm low bumper-height dolly pushing gently backward through mist, 24fps.

### F. Lighting
Deep cool midnight forest blue (6800K) pierced by rich 2900K selective-yellow fluted halogen beams.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm front-three-quarter shot of `@PRODUCT_REFERENCE` silhouetted softly in cool blue pine mist.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the quad round yellow rally lamps ignite cleanly with warm filament ramp-up, illuminating swirling mist ahead.

### H. Audio
Crisp mechanical toggle-switch clack, warm idle rumble echoing softly through wet pines, and quiet night air. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh modern blue-white LED strobing, crooked light pods, garbled race plates, or melting bumper.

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

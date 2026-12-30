# AV-080: The Matte-Silver Rear-Drive Coupe Wet Skidpad Slide

Category: Automobile and Vehicle Commercials
Subcategory: Performance & Driver Skill
Concept ID: AV-080
Target Audience: Driving enthusiasts and motorsport creators aged 18–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a wet concrete driving-academy skidpad at dawn (`@LOCATION_REFERENCE`), a compact matte-silver rear-drive coupe (`@PRODUCT_REFERENCE`) traces a smooth controlled power-slide arc, kicking fine translucent water spray behind its rear tires.

## Creative Objective

Showcase natural chassis balance and predictable rear-wheel-drive poise.

## Why This Concept Works

A clean wet-skidpad slide shows tire angle and chassis control clearly without messy smoke obscuring the car.

## Visual Hook

Graceful rear-drive balance—a matte-silver coupe holds a clean, silent wet skidpad arc with front wheels locked in smooth counter-steer.

## Required References

- `@PRODUCT_REFERENCE`: Balanced compact matte-silver rear-wheel-drive sports coupe (`@PRODUCT_REFERENCE`) with crisp counter-steered front wheels and satin-black forged rims.
- `@LOCATION_REFERENCE`: Wet mirror-smooth concrete driving-academy skidpad at cool dawn (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Wet mirror-smooth concrete driving-academy skidpad at cool dawn (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Balanced compact matte-silver rear-wheel-drive sports coupe (`@PRODUCT_REFERENCE`) with crisp counter-steered front wheels and satin-black forged rims)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm shot as `@PRODUCT_REFERENCE` initiates a smooth controlled slide, front wheels pitching cleanly into opposite-lock counter-steer.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` holds a graceful steady drift arc past camera, misting fine water spray cleanly from the rear arches.

## Main Production Prompt

### A. Video Objective
Showcase natural chassis balance and predictable rear-wheel-drive poise.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Balanced compact matte-silver rear-wheel-drive sports coupe (`@PRODUCT_REFERENCE`) with crisp counter-steered front wheels and satin-black forged rims.

### D. Environment, Physical Geography & Prop Continuity
Wet mirror-smooth concrete driving-academy skidpad at cool dawn (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm low skidpad tripod pan tracking the smooth circular slide, 24fps.

### F. Lighting
Cool crisp dawn sky reflection (6200K) across wet mirror-smooth concrete.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm shot as `@PRODUCT_REFERENCE` initiates a smooth controlled slide, front wheels pitching cleanly into opposite-lock counter-steer.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` holds a graceful steady drift arc past camera, misting fine water spray cleanly from the rear arches.

### H. Audio
Crisp wet tire hiss across smooth concrete, responsive naturally aspirated engine note, and open dawn air. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant opaque tire smoke clouds, spinning out into cones, warped wheels, or garbled plates.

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

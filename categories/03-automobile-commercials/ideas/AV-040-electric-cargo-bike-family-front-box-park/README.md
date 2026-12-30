# AV-040: The Matte-Sage Electric Cargo Trike Morning School Run

Category: Automobile and Vehicle Commercials
Subcategory: Micromobility & Family E-Cargo
Concept ID: AV-040
Target Audience: Urban parents, eco-commuters, and city cyclists aged 28–48
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Pedaling calmly down a sunlit tree-lined city greenway (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` steers a matte-sage electric front-loader cargo bike (`@PRODUCT_REFERENCE`) smoothly past dappled morning shadows with grocery totes neatly stowed.

## Creative Objective

Show joyful, car-free urban family utility and effortless electric pedal-assist.

## Why This Concept Works

Front-loader birch cargo bikes have exploded in urban family popularity; warm morning light makes the swap feel aspirational.

## Visual Hook

A sleek birch-boxed electric cargo bike glides effortlessly past morning traffic along a sunlit greenway path.

## Required References

- `@PERSON_REFERENCE`: Parent rider (`@PERSON_REFERENCE`) wearing a clean cream trench coat, commuter helmet, and leather gloves.
- `@PRODUCT_REFERENCE`: Sleek matte-sage electric front-loader cargo bike (`@PRODUCT_REFERENCE`) with molded natural-birch front cargo box and wide puncture-proof urban tires.
- `@LOCATION_REFERENCE`: Sunlit leafy city greenway bike path (`@LOCATION_REFERENCE`) dappled with morning plane-tree shadows.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Parent rider (`@PERSON_REFERENCE`) wearing a clean cream trench coat, commuter helmet, and leather gloves)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit leafy city greenway bike path (`@LOCATION_REFERENCE`) dappled with morning plane-tree shadows)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek matte-sage electric front-loader cargo bike (`@PRODUCT_REFERENCE`) with molded natural-birch front cargo box and wide puncture-proof urban tires)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 50mm side-tracking shot as `@PERSON_REFERENCE` pedals `@PRODUCT_REFERENCE` effortlessly along the sunlit brick-edged bike path.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera arcs gently forward to frame `@PRODUCT_REFERENCE` gliding smoothly around a gentle path bend into warm morning light.

## Main Production Prompt

### A. Video Objective
Show joyful, car-free urban family utility and effortless electric pedal-assist.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Parent rider (`@PERSON_REFERENCE`) wearing a clean cream trench coat, commuter helmet, and leather gloves interacting naturally with Sleek matte-sage electric front-loader cargo bike (`@PRODUCT_REFERENCE`) with molded natural-birch front cargo box and wide puncture-proof urban tires.

### D. Environment, Physical Geography & Prop Continuity
Sunlit leafy city greenway bike path (`@LOCATION_REFERENCE`) dappled with morning plane-tree shadows. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking shot gliding smoothly beside the front birch box, 24fps.

### F. Lighting
Fresh morning greenway sunlight (4900K) dappled through green plane-tree leaves.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 50mm side-tracking shot as `@PERSON_REFERENCE` pedals `@PRODUCT_REFERENCE` effortlessly along the sunlit brick-edged bike path.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera arcs gently forward to frame `@PRODUCT_REFERENCE` gliding smoothly around a gentle path bend into warm morning light.

### H. Audio
Soft rhythmic bicycle freewheel click, subtle whisper-quiet mid-drive e-assist hum, and cheerful morning birdsong. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid extra bicycle wheels, crooked birch box, garbled handlebar screen text, or distorted pedaling legs.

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

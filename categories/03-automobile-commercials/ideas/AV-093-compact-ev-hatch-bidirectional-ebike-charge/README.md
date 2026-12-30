# AV-093: The EV Tailgate V2L Outlet Trailhead E-Bike Charge

Category: Automobile and Vehicle Commercials
Subcategory: EV Adventure & V2L Power
Concept ID: AV-093
Target Audience: E-MTB riders, campers, and outdoor EV buyers aged 24–50
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a remote pine trailhead (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` opens the recessed V2L power outlet inside the trunk of a matte-olive electric crossover (`@PRODUCT_REFERENCE`) and plugs in an E-MTB charger cord.

## Creative Objective

Show practical Vehicle-to-Load off-grid synergy for outdoor sports.

## Why This Concept Works

Powering an e-bike directly from your car at a remote trailhead solves range anxiety for both vehicles.

## Visual Hook

Fingertips flip open a recessed trunk AC socket in the middle of the forest—topping up an E-MTB battery straight from the car.

## Required References

- `@PERSON_REFERENCE`: Rider (`@PERSON_REFERENCE`) wearing a clean charcoal trail jacket and cycling shorts.
- `@PRODUCT_REFERENCE`: Matte-olive electric crossover open cargo trunk (`@PRODUCT_REFERENCE`) with recessed 240V Vehicle-to-Load wall socket powering a carbon E-MTB charger.
- `@LOCATION_REFERENCE`: Sunlit pine-trailhead gravel parking overlook (`@LOCATION_REFERENCE`) beside a resting mountain bike.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Rider (`@PERSON_REFERENCE`) wearing a clean charcoal trail jacket and cycling shorts)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit pine-trailhead gravel parking overlook (`@LOCATION_REFERENCE`) beside a resting mountain bike)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-olive electric crossover open cargo trunk (`@PRODUCT_REFERENCE`) with recessed 240V Vehicle-to-Load wall socket powering a carbon E-MTB charger)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` flips up the weatherproof V2L outlet cover inside `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` plugs the black E-MTB charger plug cleanly into `@PRODUCT_REFERENCE` as a soft green status dot lights.

## Main Production Prompt

### A. Video Objective
Show practical Vehicle-to-Load off-grid synergy for outdoor sports.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Rider (`@PERSON_REFERENCE`) wearing a clean charcoal trail jacket and cycling shorts interacting naturally with Matte-olive electric crossover open cargo trunk (`@PRODUCT_REFERENCE`) with recessed 240V Vehicle-to-Load wall socket powering a carbon E-MTB charger.

### D. Environment, Physical Geography & Prop Continuity
Sunlit pine-trailhead gravel parking overlook (`@LOCATION_REFERENCE`) beside a resting mountain bike. Fixed spatial positions throughout.

### E. Cinematography
50mm rear-trunk three-quarter lens at sill height, 24fps.

### F. Lighting
Fresh morning forest sunlight (5000K) illuminating the clean dark trunk trim and recessed outlet.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` flips up the weatherproof V2L outlet cover inside `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` plugs the black E-MTB charger plug cleanly into `@PRODUCT_REFERENCE` as a soft green status dot lights.

### H. Audio
Crisp spring outlet cover snap, solid AC plug click, and peaceful morning pine trailhead birdsong. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid messy tangled extension cords, garbled wattage text, crooked bike frame, or distorted hands.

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

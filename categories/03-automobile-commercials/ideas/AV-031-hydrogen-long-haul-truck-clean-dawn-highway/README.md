# AV-031: The Aerodynamic Zero-Emission Freight Cab Sunrise Run

Category: Automobile and Vehicle Commercials
Subcategory: Commercial & Future Freight
Concept ID: AV-031
Target Audience: Logistics leaders, sustainability viewers, and engineering fans aged 26–58
Recommended Platform: LinkedIn Video / YouTube (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Cruising steadily along an open desert highway at golden sunrise (`@LOCATION_REFERENCE`), a sculpted pearl-white aerodynamic electric/hydrogen freight cab (`@PRODUCT_REFERENCE`) pulls a clean silver trailer with whisper-quiet poise.

## Creative Objective

Showcase next-generation clean commercial freight engineering.

## Why This Concept Works

Replacing noisy black-smoke diesel stacks with a sleek aerodynamic white cab makes clean freight immediately iconic.

## Visual Hook

Bullet-smooth aerodynamics slice cleanly through golden sunrise desert air—a silent zero-emission freight tractor with zero smokestacks.

## Required References

- `@PRODUCT_REFERENCE`: Ultra-sleek sculpted pearl-white aerodynamic zero-emission heavy freight tractor (`@PRODUCT_REFERENCE`) with camera-mirror wings and subtle cyan grille blade.
- `@LOCATION_REFERENCE`: Sweeping open desert-valley interstate highway at golden sunrise (`@LOCATION_REFERENCE`) with distant mesas.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sweeping open desert-valley interstate highway at golden sunrise (`@LOCATION_REFERENCE`) with distant mesas)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-sleek sculpted pearl-white aerodynamic zero-emission heavy freight tractor (`@PRODUCT_REFERENCE`) with camera-mirror wings and subtle cyan grille blade)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Low 50mm side-front tracking shot cruising alongside the sculpted pearl-white nose and camera-mirror wings of `@PRODUCT_REFERENCE`.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera glides gently upward and outward to reveal the full clean freight silhouette rolling smoothly toward sunrise mesas.

## Main Production Prompt

### A. Video Objective
Showcase next-generation clean commercial freight engineering.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Ultra-sleek sculpted pearl-white aerodynamic zero-emission heavy freight tractor (`@PRODUCT_REFERENCE`) with camera-mirror wings and subtle cyan grille blade.

### D. Environment, Physical Geography & Prop Continuity
Sweeping open desert-valley interstate highway at golden sunrise (`@LOCATION_REFERENCE`) with distant mesas. Fixed spatial positions throughout.

### E. Cinematography
50mm low chase-plane tracking shot gliding smoothly beside the sculpted cab nose, 24fps.

### F. Lighting
Warm golden sunrise rim light (4000K) catching pearl-white aerodynamic contours and desert horizon.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Low 50mm side-front tracking shot cruising alongside the sculpted pearl-white nose and camera-mirror wings of `@PRODUCT_REFERENCE`.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera glides gently upward and outward to reveal the full clean freight silhouette rolling smoothly toward sunrise mesas.

### H. Audio
Clean aerodynamic wind rush, steady rubber tire highway hum, and subtle quiet electric drivetrain whisper. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid black diesel smokestacks, smoky exhaust, garbled trailer company logos, or warped wheels.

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

# AV-099: The Sculpted Concept Coupe Overhead Light-Blade Scan

Category: Automobile and Vehicle Commercials
Subcategory: Concept Cars & Industrial Design
Concept ID: AV-099
Target Audience: Automotive designers, concept artists, and futurists aged 20–50
Recommended Platform: Instagram Reels / YouTube (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing motionless inside a pitch-black design dome (`@LOCATION_REFERENCE`), a monolithic liquid-silver concept coupe (`@PRODUCT_REFERENCE`) is sculpted purely by one slow-moving overhead white light-blade sweeping from nose to tail.

## Creative Objective

Distill pure automotive surfacing and aerodynamic form without background clutter.

## Why This Concept Works

Overhead light-blade scans are the purest studio technique in automotive industrial design.

## Visual Hook

A single razor-sharp linear white light-blade glides slowly front-to-back over a monolithic liquid-silver concept car in total darkness.

## Required References

- `@PRODUCT_REFERENCE`: Monolithic liquid-silver aerodynamic concept grand tourer (`@PRODUCT_REFERENCE`) with seamless flush glass canopy and zero door seams.
- `@LOCATION_REFERENCE`: Pitch-black reflective architectural design-dome floor (`@LOCATION_REFERENCE`) with a single overhead linear white light-blade.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Pitch-black reflective architectural design-dome floor (`@LOCATION_REFERENCE`) with a single overhead linear white light-blade)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Monolithic liquid-silver aerodynamic concept grand tourer (`@PRODUCT_REFERENCE`) with seamless flush glass canopy and zero door seams)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Moody dark 50mm side-three-quarter frame as the crisp white overhead light-blade illuminates the sculpted liquid-silver front nose and flush canopy of `@PRODUCT_REFERENCE`.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the linear light-blade glides smoothly rearward over the sweeping fastback haunches, leaving a clean razor-sharp silhouette.

## Main Production Prompt

### A. Video Objective
Distill pure automotive surfacing and aerodynamic form without background clutter.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Monolithic liquid-silver aerodynamic concept grand tourer (`@PRODUCT_REFERENCE`) with seamless flush glass canopy and zero door seams.

### D. Environment, Physical Geography & Prop Continuity
Pitch-black reflective architectural design-dome floor (`@LOCATION_REFERENCE`) with a single overhead linear white light-blade. Fixed spatial positions throughout.

### E. Cinematography
50mm slow tripod dolly gliding gently parallel to the sweeping overhead light reflection, 24fps.

### F. Lighting
Single crisp 5600K overhead linear softbox blade moving slowly front-to-back against pure pitch-black studio.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Moody dark 50mm side-three-quarter frame as the crisp white overhead light-blade illuminates the sculpted liquid-silver front nose and flush canopy of `@PRODUCT_REFERENCE`.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the linear light-blade glides smoothly rearward over the sweeping fastback haunches, leaving a clean razor-sharp silhouette.

### H. Audio
Deep quiet acoustic studio room tone with subtle low-frequency mechanical light-rig hum. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh lens flares, garbled concept badges, broken floor reflections, or extra wheels.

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

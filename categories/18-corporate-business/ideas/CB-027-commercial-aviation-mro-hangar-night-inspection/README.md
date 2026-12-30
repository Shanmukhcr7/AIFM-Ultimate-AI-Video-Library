# CB-027: Commercial Aviation MRO Hangar Night Inspection

Category: Corporate and Business Promotions
Subcategory: Aviation & Aerospace
Concept ID: CB-027
Duration: 15 seconds
Difficulty: Intermediate
Format: Text-to-Video + Image-to-Video
Target Audience: Airlines, cargo operators, aerospace partners
Recommended Platform: LinkedIn, YouTube
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Celebrate aviation safety precision and engineering discipline during overnight maintenance.

## Visual Hook

Sweeping low-angle reveal of a colossal jet turbine fan spinning gently by hand under mirrored white hangar floors.

## Creative Objective

Position the MRO partner as meticulous, certified, and zero-compromise on safety.

## Why This Concept Works

Monumental aerospace hardware on mirror-polished white floors conveys unmatched standards.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A certified aircraft maintenance engineer in dark navy coveralls holding an LED inspection wand.
- `@PRODUCT_REFERENCE` (required): Gleaming commercial jetliner high-bypass turbofan engine nacelle open for precision inspection.
- `@LOCATION_REFERENCE` (required): Massive spotless white-floored aviation MRO hangar at night under bright linear bay lights.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A certified aircraft maintenance engineer in dark navy coveralls holding an LED inspection wand.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Massive spotless white-floored aviation MRO hangar at night under bright linear bay lights.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Gleaming commercial jetliner high-bypass turbofan engine nacelle open for precision inspection.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–7s):
Duration: 7 seconds.
Camera arcs smoothly past gleaming titanium fan blades as the engineer sweeps an LED inspection light across bolts.

Scene 2 (7–15s):
Duration: 8 seconds.
Engineer gives a crisp thumbs-up check mark on clipboard as the wide hangar and towering tail fin appear behind.

## Main Production Prompt

### A. Video Objective
Position the MRO partner as meticulous, certified, and zero-compromise on safety.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A certified aircraft maintenance engineer in dark navy coveralls holding an LED inspection wand.. Gleaming commercial jetliner high-bypass turbofan engine nacelle open for precision inspection..

### D. Environment, Physical Geography & Prop Continuity
Massive spotless white-floored aviation MRO hangar at night under bright linear bay lights.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Low sweeping 24mm gimbal arc around the open turbofan intake toward the engineer.

### F. Lighting
Crisp cool 5600K overhead hangar bays reflecting cleanly on glossy epoxy white floor, directional LED wand beam.

### G. Motion, Physics & Action Timing
Camera arcs smoothly past gleaming titanium fan blades as the engineer sweeps an LED inspection light across bolts. Engineer gives a crisp thumbs-up check mark on clipboard as the wide hangar and towering tail fin appear behind.

### H. Audio
Vast quiet hangar reverb, crisp mechanical ratchet click, subtle metallic turbine spin.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
warped fan blades, distorted aircraft wings, extra fingers, dirty flickering lights

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 7s / 8s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

## How to Generate

1. Generate or stage `@LOCATION_REFERENCE` first using [location-sheet.md](prompts/location/location-sheet.md) with zero people or hero clutter.
2. Generate `@PRODUCT_REFERENCE` / talent sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
3. Run [scene-01.md](prompts/scenes/scene-01.md) using Image-to-Video / Reference-to-Video.
4. Export the crisp last frame of Scene 1 as `@PREVIOUS_SCENE_LAST_FRAME` and run [scene-02.md](prompts/scenes/scene-02.md).
5. Always obtain explicit written consent before using any real person's likeness or cloned voice (`@PERSON_REFERENCE` / `@VOICE_REFERENCE`).

## Prompt Engineering Breakdown

- **Reference Separation:** Locking `@LOCATION_REFERENCE` independently from `@PRODUCT_REFERENCE` prevents set geometry from warping when camera movement begins.
- **Last-Frame Chaining:** `@PREVIOUS_SCENE_LAST_FRAME` eliminates jarring exposure jumps between Scene 1 and Scene 2.
- **Raw Audio Discipline:** Explicit foley and ambient room tone prevent synthetic stock-music hallucinations.

## Common Mistakes

- Overcrowding the first prompt with multiple camera moves at once.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` when transitioning to Scene 2, causing lighting or prop drift.
- Leaving negative constraints generic instead of targeting category-specific failure modes.

## Improvement Tips

- If motion feels rushed, trim secondary background action and emphasize 24fps 180-degree shutter smoothness.
- If texture softens on the hero subject, tighten the lens focal length description and anchor with a cleaner keyframe still.

## Research References

- Inspired by Inspired by global aerospace MRO brand films on Vimeo & LinkedIn (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

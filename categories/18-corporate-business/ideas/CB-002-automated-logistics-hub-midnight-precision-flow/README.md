# CB-002: Automated Logistics Hub Midnight Precision Flow

Category: Corporate and Business Promotions
Subcategory: Supply Chain & Logistics
Concept ID: CB-002
Duration: 20 seconds
Difficulty: Intermediate
Format: Text-to-Video + Image-to-Video
Target Audience: Enterprise supply chain directors, retail brands
Recommended Platform: LinkedIn, YouTube, Trade Expo
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Showcase 24/7 fulfillment reliability by tracking a single priority parcel from robotic pick-up through laser-guided sorting lanes.

## Visual Hook

Synchronized wave of 20 orange AMRs gliding in geometric formation under cool overhead LED bays.

## Creative Objective

Demonstrate operational scale, speed, and zero-error logistics infrastructure.

## Why This Concept Works

Synchronized machine choreography is visually hypnotic and proves capability faster than spoken claims.

## Required References

- `@PRODUCT_REFERENCE` (required): Fleet of low-profile orange autonomous mobile robots (AMRs) carrying barcoded corrugated fulfillment pods.
- `@LOCATION_REFERENCE` (required): Vast high-bay automated distribution warehouse at night, polished epoxy concrete floor with subtle LED lane strips, towering steel racking.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Vast high-bay automated distribution warehouse at night, polished epoxy concrete floor with subtle LED lane strips, towering steel racking.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Fleet of low-profile orange autonomous mobile robots (AMRs) carrying barcoded corrugated fulfillment pods.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–10s, Scene 2: 10–20s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–10s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (10–20s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–10s):
Duration: 10 seconds.
Low tracking glide alongside an AMR pod accelerating smoothly down a glowing floor grid corridor.

Scene 2 (10–20s):
Duration: 10 seconds.
Camera rises smoothly above the main junction as dozens of robots weave cleanly without collision toward loading docks.

## Main Production Prompt

### A. Video Objective
Demonstrate operational scale, speed, and zero-error logistics infrastructure.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Fleet of low-profile orange autonomous mobile robots (AMRs) carrying barcoded corrugated fulfillment pods..

### D. Environment, Physical Geography & Prop Continuity
Vast high-bay automated distribution warehouse at night, polished epoxy concrete floor with subtle LED lane strips, towering steel racking.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Low-angle FPV-style smooth gimbal glide 1 meter above floor, transitioning to elevated crane reveal, 24mm wide lens.

### F. Lighting
Cool 5600K overhead linear LED bays, warm amber robot status strips, crisp specular reflections on sealed concrete.

### G. Motion, Physics & Action Timing
Low tracking glide alongside an AMR pod accelerating smoothly down a glowing floor grid corridor. Camera rises smoothly above the main junction as dozens of robots weave cleanly without collision toward loading docks.

### H. Audio
Clean electric servo whirs, soft rubber tire hum on epoxy floor, crisp barcode scanner beep.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
robot collisions, melting wheels, warped steel racking, jittery camera shake, blurry motion smears

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 10s / 10s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Inspired by modern industrial robotics B2B reels on YouTube and Behance (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# MH-030: 1903 Kitty Hawk Timber Biplane First Fragile Lift

Category: Mythology and Historical Cinematics
Subcategory: Modern Aviation History
Concept ID: MH-030
Duration: 15 seconds
Difficulty: Beginner
Format: Text-to-Video + Image-to-Video
Target Audience: Aviation history & engineering fans
Recommended Platform: YouTube, Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Recreate the breathless fragile wonder of December 1903 Kitty Hawk.

## Visual Hook

Fragile wooden skids lifting two trembling feet off sandy wooden rail — the exact second humanity learned to fly.

## Creative Objective

Teach fragile muslin wing vibration and joyful running witness alongside.

## Why This Concept Works

Witnessing the fragile 1903 Flyer leave sand triggers instant historical chills.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A determined 1903 pilot in wool cap lying prone on lower spruce wing beside running brother on sand.
- `@PRODUCT_REFERENCE` (required): Fragile muslin-and-spruce Wright Flyer biplane lifting inches off wooden launch rail.
- `@LOCATION_REFERENCE` (required): Windy pale sandy Kitty Hawk dunes under crisp gray-blue Atlantic morning sky.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A determined 1903 pilot in wool cap lying prone on lower spruce wing beside running brother on sand.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Windy pale sandy Kitty Hawk dunes under crisp gray-blue Atlantic morning sky.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Fragile muslin-and-spruce Wright Flyer biplane lifting inches off wooden launch rail.)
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
Twin wooden pusher propellers buzz loudly as muslin biplane slides rapidly down wooden rail.

Scene 2 (7–15s):
Duration: 8 seconds.
Skids lift trembling two feet clear above windswept sand while brother sprints cheering wildly alongside.

## Main Production Prompt

### A. Video Objective
Teach fragile muslin wing vibration and joyful running witness alongside.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A determined 1903 pilot in wool cap lying prone on lower spruce wing beside running brother on sand.. Fragile muslin-and-spruce Wright Flyer biplane lifting inches off wooden launch rail..

### D. Environment, Physical Geography & Prop Continuity
Windy pale sandy Kitty Hawk dunes under crisp gray-blue Atlantic morning sky.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Low 35mm sand-level tracking running right beside brother sprinting along lifting spruce wingtip.

### F. Lighting
Crisp pale winter coastal morning light gleaming off taut cream muslin wings.

### G. Motion, Physics & Action Timing
Twin wooden pusher propellers buzz loudly as muslin biplane slides rapidly down wooden rail. Skids lift trembling two feet clear above windswept sand while brother sprints cheering wildly alongside.

### H. Audio
Sputtering fragile 1903 engine chug, whistling Atlantic dune wind, stunned joyful cheer.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
modern jet engines, metal airplane fuselage, distorted propellers, watermark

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

- Inspired by Inspired by early-aviation historical tribute reels on YouTube (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

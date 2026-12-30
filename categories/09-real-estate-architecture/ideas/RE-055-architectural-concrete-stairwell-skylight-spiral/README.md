# RE-055: The Sculptural Cast-Concrete Spiral Stairwell Skylight

Category: Real Estate and Architecture Videos
Subcategory: Architectural Entrances
Concept ID: RE-055
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Architects, photographers, and brutalist design lovers aged 22–58
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a serene contemporary residence (`@LOCATION_REFERENCE`), the camera looks straight up and rotates gently beneath a helical white cast-concrete spiral stair (`@PRODUCT_REFERENCE`).

## Visual Hook

A seamless white cast-concrete helix spirals smoothly skyward—catching soft gradient light from a circular roof oculus.

## Creative Objective

Showcase monumental monolithic formwork and pure sculptural flow.

## Why This Concept Works

Helical white concrete staircases deliver instant sculptural prestige.

## Required References

- `@PRODUCT_REFERENCE` (required): Seamless helical cast-in-place white concrete staircase (`@PRODUCT_REFERENCE`) spiraling upward around a central lightwell
- `@LOCATION_REFERENCE` (required): Silent architectural museum-grade residence (`@LOCATION_REFERENCE`) lit by circular roof skylight
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Silent architectural museum-grade residence (`@LOCATION_REFERENCE`) lit by circular roof skylight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Seamless helical cast-in-place white concrete staircase (`@PRODUCT_REFERENCE`) spiraling upward around a central lightwell)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–4s):
Duration: 4 seconds.
0–4s: Smooth 20mm upward gaze inside helical curve of `@PRODUCT_REFERENCE`.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, slow graceful rotation reveals concentric concrete ribbons rising to bright oculus.

## Main Production Prompt

### A. Video Objective
Showcase monumental monolithic formwork and pure sculptural flow.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Seamless helical cast-in-place white concrete staircase (`@PRODUCT_REFERENCE`) spiraling upward around a central lightwell.

### D. Environment, Physical Geography & Prop Continuity
Silent architectural museum-grade residence (`@LOCATION_REFERENCE`) lit by circular roof skylight. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
20mm wide prime rotating smoothly upward inside central stair eye, 24fps.

### F. Lighting
Soft diffused 5000K circular zenith daylight wrapping smooth curved concrete.

### G. Motion, Physics & Action Timing
0–4s: Smooth 20mm upward gaze inside helical curve of `@PRODUCT_REFERENCE`. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, slow graceful rotation reveals concentric concrete ribbons rising to bright oculus.

### H. Audio
Quiet spacious architectural concrete acoustic stillness. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid harsh ugly metal scaffolding, visible messy cracks, plastic handrails, or flickering concrete.

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 4s / 4s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by 2026 sculptural white concrete helix stair Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

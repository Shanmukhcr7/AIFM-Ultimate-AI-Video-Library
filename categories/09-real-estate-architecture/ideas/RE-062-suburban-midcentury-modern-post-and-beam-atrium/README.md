# RE-062: The Restored Mid-Century Post-and-Beam Eichler Courtyard

Category: Real Estate and Architecture Videos
Subcategory: Adaptive Reuse & Heritage
Concept ID: RE-062
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Mid-century modern collectors and preservation buyers aged 28–65
Recommended Platform: Instagram Reels / Pinterest Video (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a restored 1960s post-and-beam home (`@LOCATION_REFERENCE`), the camera glides smoothly from a sunlit central palm courtyard beneath continuous mahogany ceilings (`@PRODUCT_REFERENCE`).

## Visual Hook

Warm mahogany tongue-and-groove beams flow uninterrupted through floor-to-ceiling glass—uniting 1960s courtyard and living room.

## Creative Objective

Celebrate timeless mid-century modern indoor-outdoor clarity.

## Why This Concept Works

Eichler-style post-and-beam glass courtyards remain wildly popular.

## Required References

- `@PRODUCT_REFERENCE` (required): Classic 1960s mahogany post-and-beam tongue-and-groove ceiling (`@PRODUCT_REFERENCE`) flowing uninterrupted from open courtyard into living room
- `@LOCATION_REFERENCE` (required): Restored mid-century modern atrium home (`@LOCATION_REFERENCE`) with warm radiant concrete floors and desert palms
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Restored mid-century modern atrium home (`@LOCATION_REFERENCE`) with warm radiant concrete floors and desert palms)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Classic 1960s mahogany post-and-beam tongue-and-groove ceiling (`@PRODUCT_REFERENCE`) flowing uninterrupted from open courtyard into living room)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–5s):
Duration: 5 seconds.
0–5s: Smooth 24mm glide across sunlit central palm atrium toward continuous glass wall.

Scene 2 (5–10s):
Duration: 5 seconds.
5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera steps inside beneath warm glowing globe pendants and mahogany `@PRODUCT_REFERENCE`.

## Main Production Prompt

### A. Video Objective
Celebrate timeless mid-century modern indoor-outdoor clarity.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Classic 1960s mahogany post-and-beam tongue-and-groove ceiling (`@PRODUCT_REFERENCE`) flowing uninterrupted from open courtyard into living room.

### D. Environment, Physical Geography & Prop Continuity
Restored mid-century modern atrium home (`@LOCATION_REFERENCE`) with warm radiant concrete floors and desert palms. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm wide gimbal gliding smoothly from central atrium into living room, 24fps.

### F. Lighting
Warm 4400K afternoon sunbeams casting crisp tongue-and-groove shadows across concrete.

### G. Motion, Physics & Action Timing
0–5s: Smooth 24mm glide across sunlit central palm atrium toward continuous glass wall. 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera steps inside beneath warm glowing globe pendants and mahogany `@PRODUCT_REFERENCE`.

### H. Audio
Hushed serene mid-century courtyard stillness. No music.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid cluttered plastic boxes, ugly drywall ceiling patches, harsh fluorescent tubes, or flickering wood.

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 5s / 5s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by 2026 restored mid-century post-and-beam atrium Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

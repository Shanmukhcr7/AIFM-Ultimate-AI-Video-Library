# RE-068: The Detached Backyard Cedar Tea Pavilion & Stepping Path

Category: Real Estate and Architecture Videos
Subcategory: Landscape & Outdoor Living
Concept ID: RE-068
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Homeowners adding ADU/garden studios and architects aged 28–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At twilight across a mossy backyard garden (`@LOCATION_REFERENCE`), rough granite stepping stones guide the camera toward a glowing cedar meditation pavilion (`@PRODUCT_REFERENCE`).

## Visual Hook

Rough granite stepping stones wind across soft green moss toward a glowing detached cedar garden pavilion at dusk.

## Creative Objective

Inspire detached backyard studio and ADU architecture.

## Why This Concept Works

Lantern-like backyard cedar pavilions turn modest yards into sanctuaries.

## Required References

- `@PRODUCT_REFERENCE` (required): Compact detached cedar-and-glass garden meditation pavilion (`@PRODUCT_REFERENCE`) glowing warmly like a lantern in twilight
- `@LOCATION_REFERENCE` (required): Stepping-stone moss garden path (`@LOCATION_REFERENCE`) behind a contemporary city residence at dusk
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Stepping-stone moss garden path (`@LOCATION_REFERENCE`) behind a contemporary city residence at dusk)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Compact detached cedar-and-glass garden meditation pavilion (`@PRODUCT_REFERENCE`) glowing warmly like a lantern in twilight)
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
0–5s: Smooth 28mm approach along rough granite stepping stones through damp green moss.

Scene 2 (5–10s):
Duration: 5 seconds.
5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, warm glowing detached `@PRODUCT_REFERENCE` welcomes viewer under overhanging eaves.

## Main Production Prompt

### A. Video Objective
Inspire detached backyard studio and ADU architecture.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Compact detached cedar-and-glass garden meditation pavilion (`@PRODUCT_REFERENCE`) glowing warmly like a lantern in twilight.

### D. Environment, Physical Geography & Prop Continuity
Stepping-stone moss garden path (`@LOCATION_REFERENCE`) behind a contemporary city residence at dusk. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
28mm wide gimbal gliding slowly along granite garden stones toward glowing pavilion, 24fps.

### F. Lighting
Cool 6200K dusk garden light balanced with warm 3000K glowing shoji-and-cedar interior.

### G. Motion, Physics & Action Timing
0–5s: Smooth 28mm approach along rough granite stepping stones through damp green moss. 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, warm glowing detached `@PRODUCT_REFERENCE` welcomes viewer under overhanging eaves.

### H. Audio
Hushed evening garden crickets and gentle bamboo rustle. No music.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid cheap plastic garden sheds, messy lawnmowers, harsh spotlights, or flickering wood.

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

- Inspired by 2026 backyard cedar garden ADU pavilion Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

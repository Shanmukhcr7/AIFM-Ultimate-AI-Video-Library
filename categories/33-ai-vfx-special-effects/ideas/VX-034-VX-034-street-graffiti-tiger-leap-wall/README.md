# VX-034: Street Mural Tiger Leaping Off Brick

Category: AI VFX and Special Effects
Subcategory: Object Morph & Rigging
Concept ID: VX-034
Duration: 10 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Street-art VFX creators, energetic urban reels
Recommended Platform: TikTok / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

High-impact urban mural-escape VFX turning static street art into living wildlife.

## Visual Hook

Spray-paint pigment peels off rough brick transforming into a prowling photoreal tiger.

## Creative Objective

Teach smooth flat spray-paint-to-3D-fur emergence grounded onto sunlit alley asphalt.

## Why This Concept Works

Street-mural-come-alive VFX reels earn huge organic reposts.

## Required References

- `@PRODUCT_REFERENCE` (required): Vibrant spray-painted brick mural tiger flexing alive and leaping cleanly off wall onto pavement.
- `@LOCATION_REFERENCE` (required): Sunlit textured red-brick urban alley corner.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit textured red-brick urban alley corner.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Vibrant spray-painted brick mural tiger flexing alive and leaping cleanly off wall onto pavement.)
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
Vibrant orange-and-black spray-painted tiger mural sits flat across rough red bricks.

Scene 2 (5–10s):
Duration: 5 seconds.
Painted paws push forward off brick surface turning solid 3D and landing cleanly on asphalt.

## Main Production Prompt

### A. Video Objective
Teach smooth flat spray-paint-to-3D-fur emergence grounded onto sunlit alley asphalt.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Vibrant spray-painted brick mural tiger flexing alive and leaping cleanly off wall onto pavement..

### D. Environment, Physical Geography & Prop Continuity
Sunlit textured red-brick urban alley corner.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm handheld alley pan locking sharply onto leaping painted-to-real tiger.

### F. Lighting
Warm afternoon urban alley sunbeams catching emerging fur and spray-paint brick.

### G. Motion, Physics & Action Timing
Vibrant orange-and-black spray-painted tiger mural sits flat across rough red bricks. Painted paws push forward off brick surface turning solid 3D and landing cleanly on asphalt.

### H. Audio
Spray-paint rattle hiss morphing into deep powerful tiger *GROWL* and soft paw thud.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
scary bloody mauling attack, flat 2D sticker sliding across street, extra tails, watermark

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

- Inspired by Inspired by urban street-mural VFX TikToks (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

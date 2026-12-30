# CG-005: Isometric 3D Diorama Cozy Bedroom

Category: 3D Animation and CGI
Subcategory: Isometric & Miniatures
Concept ID: CG-005
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: 3D Blender artists, cozy room creators
Recommended Platform: Instagram Reels / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Beloved Blender stylized isometric cutaway room loop packed with charming tiny props.

## Visual Hook

A floating 3D cutaway isometric bedroom glows warmly with miniature fairy lights and rain.

## Creative Objective

Teach clean beveled stylized 3D diorama modeling and cozy warm-vs-cool lighting.

## Why This Concept Works

Stylized isometric 3D rooms are one of Blender's most viral community genres.

## Required References

- `@PRODUCT_REFERENCE` (required): Cute cutaway 3D miniature wooden bedroom cube with glowing monitor, fairy lights, and tiny sleeping cat.
- `@LOCATION_REFERENCE` (required): Floating 3D isometric miniature room diorama suspended cleanly against soft navy void.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Floating 3D isometric miniature room diorama suspended cleanly against soft navy void.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Cute cutaway 3D miniature wooden bedroom cube with glowing monitor, fairy lights, and tiny sleeping cat.)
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
Floating beveled wooden room cube rotates gently showing tidy bookshelf and glowing PC.

Scene 2 (5–10s):
Duration: 5 seconds.
Tiny orange 3D cat curls happily on bed quilt while miniature rain streaks past window.

## Main Production Prompt

### A. Video Objective
Teach clean beveled stylized 3D diorama modeling and cozy warm-vs-cool lighting.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Cute cutaway 3D miniature wooden bedroom cube with glowing monitor, fairy lights, and tiny sleeping cat..

### D. Environment, Physical Geography & Prop Continuity
Floating 3D isometric miniature room diorama suspended cleanly against soft navy void.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35-degree isometric 3D orbital tilt breathing gently around floating room cube.

### F. Lighting
Warm 2700K miniature desk lamp and fairy lights contrasting cool moonlit window pane.

### G. Motion, Physics & Action Timing
Floating beveled wooden room cube rotates gently showing tidy bookshelf and glowing PC. Tiny orange 3D cat curls happily on bed quilt while miniature rain streaks past window.

### H. Audio
Cozy distant rain loop, gentle warm lo-fi Rhodes chord, soft cat purr.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
messy photorealistic dirty apartment, broken wall geometry, flat 2D lines, watermark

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

- Inspired by Inspired by Blender stylized isometric room loops (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

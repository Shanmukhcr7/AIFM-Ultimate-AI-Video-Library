# CG-026: 3D Cutaway Dollhouse Bakery Busy

Category: 3D Animation and CGI
Subcategory: Isometric & Miniatures
Concept ID: CG-026
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Cozy game artists, stylized 3D diorama fans
Recommended Platform: Instagram Reels / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Richly detailed cozy 3D dollhouse cross-section packed with synchronized miniature warmth.

## Visual Hook

Peeking inside a glowing two-story 3D cutaway bakery bustling with miniature ovens and loaves.

## Creative Objective

Teach multi-room cutaway storytelling lighting upstairs and downstairs harmoniously.

## Why This Concept Works

Cutaway miniature worlds invite endless viewer inspection and rewatches.

## Required References

- `@PRODUCT_REFERENCE` (required): Two-story cutaway stylized 3D bakery glowing with tiny oven, spinning mixer, and cozy upstairs loft.
- `@LOCATION_REFERENCE` (required): Charming warm stylized miniature 3D building cutaway floating on soft sage backdrop.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Charming warm stylized miniature 3D building cutaway floating on soft sage backdrop.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Two-story cutaway stylized 3D bakery glowing with tiny oven, spinning mixer, and cozy upstairs loft.)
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
Downstairs brick oven door glows orange beside tiny rising dough loaves on wooden rack.

Scene 2 (7–15s):
Duration: 8 seconds.
Camera drifts upward to cozy bedroom loft with tiny glowing lamp and steaming teacup.

## Main Production Prompt

### A. Video Objective
Teach multi-room cutaway storytelling lighting upstairs and downstairs harmoniously.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Two-story cutaway stylized 3D bakery glowing with tiny oven, spinning mixer, and cozy upstairs loft..

### D. Environment, Physical Geography & Prop Continuity
Charming warm stylized miniature 3D building cutaway floating on soft sage backdrop.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm gentle architectural diorama glide panning smoothly from brick oven up to loft.

### F. Lighting
Warm 2600K brick oven glow downstairs paired with cozy golden reading lamp upstairs.

### G. Motion, Physics & Action Timing
Downstairs brick oven door glows orange beside tiny rising dough loaves on wooden rack. Camera drifts upward to cozy bedroom loft with tiny glowing lamp and steaming teacup.

### H. Audio
Cozy muffled oven crackle, faint ticking miniature wall clock, warm French accordion hum.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
flat 2D walls, creepy uncanny dolls, broken cutaway stairs, watermark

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

- Inspired by Inspired by stylized 3D cutaway dollhouse loops (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

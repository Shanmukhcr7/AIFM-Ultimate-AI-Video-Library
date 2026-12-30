# AC-013: Living Folk Art Peacock Dance

Category: AI Animation and Cartoon Videos
Subcategory: Cultural 2D Art
Concept ID: AC-013
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Indian cultural storytellers, heritage illustrators
Recommended Platform: Instagram Reels / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Celebrating traditional Indian Madhubani/Gond folk-art line patterns in graceful animated motion.

## Visual Hook

Intricate hand-drawn Indian folk-art ink lines bloom alive in vibrant turmeric and indigo.

## Creative Objective

Teach intricate fine double-line folk border consistency during rhythmic tail fan.

## Why This Concept Works

Animated Indian folk art honors cultural heritage while standing out globally.

## Required References

- `@PRODUCT_REFERENCE` (required): Intricate hand-painted folk-art peacock unfurling geometric jewel-toned tail feathers.
- `@LOCATION_REFERENCE` (required): Textured handmade earthen-ochre paper canvas framed by folk floral borders.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Textured handmade earthen-ochre paper canvas framed by folk floral borders.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Intricate hand-painted folk-art peacock unfurling geometric jewel-toned tail feathers.)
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
Fine black-ink double-line folk peacock stands poised amid stylized lotus motifs.

Scene 2 (7–15s):
Duration: 8 seconds.
Jewel-toned emerald, turmeric, and crimson feathers fan smoothly outward in rhythmic dance.

## Main Production Prompt

### A. Video Objective
Teach intricate fine double-line folk border consistency during rhythmic tail fan.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Intricate hand-painted folk-art peacock unfurling geometric jewel-toned tail feathers..

### D. Environment, Physical Geography & Prop Continuity
Textured handmade earthen-ochre paper canvas framed by folk floral borders.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm centered symmetrical folk-canvas framing breathing gently forward.

### F. Lighting
Warm natural parchment daylight highlighting rich natural mineral pigment tones.

### G. Motion, Physics & Action Timing
Fine black-ink double-line folk peacock stands poised amid stylized lotus motifs. Jewel-toned emerald, turmeric, and crimson feathers fan smoothly outward in rhythmic dance.

### H. Audio
Gentle acoustic sitar/santoor pluck, delicate natural rain patter, crisp chime.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
glossy 3D Pixar bird, neon laser glow, smeared messy ink blobs, watermark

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

- Inspired by Inspired by animated Indian folk-art heritage reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

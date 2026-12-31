# WE-073: Couple Flipping Fresh Polaroids On Cliffside Picnic

Category: Wedding and Event Promotions
Subcategory: Pre-Wedding & Engagement Cinematics
Concept ID: WE-073
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Engagement photographers, lifestyle couples
Recommended Platform: TikTok / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Laid-back nostalgic Polaroid engagement session.

## Visual Hook

One instant camera, a linen blanket, and golden coastal wind capture raw engagement joy.

## Creative Objective

Deliver authentic candid laughter and crisp instant-camera shutter click.

## Why This Concept Works

Analog Polaroid engagement dates feel intimate and approachable.

## Required References

- `@PERSON_REFERENCE` (optional/talent): @PERSON_REFERENCE in cozy cream knit sweater shaking fresh instant photo laughing beside partner.
- `@PRODUCT_REFERENCE` (required): Classic instant film camera, linen picnic throw, and strawberries on coastal grass.
- `@LOCATION_REFERENCE` (required): Breezy golden-hour coastal bluff overlooking calm ocean.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — @PERSON_REFERENCE in cozy cream knit sweater shaking fresh instant photo laughing beside partner.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Breezy golden-hour coastal bluff overlooking calm ocean.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Classic instant film camera, linen picnic throw, and strawberries on coastal grass.)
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
Classic instant camera clicks cleanly ejecting white-framed print onto linen blanket.

Scene 2 (7–15s):
Duration: 8 seconds.
@PERSON_REFERENCE laughs leaning head onto partner's shoulder watching sunset glow.

## Main Production Prompt

### A. Video Objective
Deliver authentic candid laughter and crisp instant-camera shutter click.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
@PERSON_REFERENCE in cozy cream knit sweater shaking fresh instant photo laughing beside partner.. Classic instant film camera, linen picnic throw, and strawberries on coastal grass..

### D. Environment, Physical Geography & Prop Continuity
Breezy golden-hour coastal bluff overlooking calm ocean.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm warm close-up from instant camera click to couple laughing over developing print.

### F. Lighting
Warm golden sunset rim light glowing across coastal grass and knit sweaters.

### G. Motion, Physics & Action Timing
Classic instant camera clicks cleanly ejecting white-framed print onto linen blanket. @PERSON_REFERENCE laughs leaning head onto partner's shoulder watching sunset glow.

### H. Audio
Crisp instant camera *WHIRR-CLICK*, gentle coastal wind, warm genuine laughter.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
glitched digital phone frame, stiff fake pose, extra fingers, watermark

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

- Inspired by Inspired by coastal Polaroid engagement date reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

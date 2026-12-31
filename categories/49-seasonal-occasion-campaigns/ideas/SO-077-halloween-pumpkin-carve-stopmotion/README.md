# SO-077: Front Porch Jack-O-Lantern Glow

Category: Seasonal and Occasion-Based Campaigns
Subcategory: Halloween Campaigns
Concept ID: SO-077
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Home decor, candle, and seasonal retail buyers
Recommended Platform: TikTok / Instagram Reels / Pinterest
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Create cozy, non-scary Halloween porch decor inspiration for mass retail.

## Visual Hook

Dusk settles over brick steps as five heirloom pumpkins flicker warmly to life.

## Creative Objective

Sell flameless porch candles, autumn wreaths, and seasonal home decor.

## Why This Concept Works

Cozy porch aesthetic appeals to families far more than intense horror.

## Required References

- `@PRODUCT_REFERENCE` (required): Flameless beeswax amber LED pillar candles inside carved heirloom pumpkins
- `@LOCATION_REFERENCE` (required): Historic brick front porch strewn with crimson maple leaves at blue hour
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Historic brick front porch strewn with crimson maple leaves at blue hour)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Flameless beeswax amber LED pillar candles inside carved heirloom pumpkins)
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
Five varied heirloom pumpkins ignite one by one up the stone porch steps.

Scene 2 (7–15s):
Duration: 8 seconds.
Wind rustles dry maple leaves across the welcome mat below warm brass sconce.

## Main Production Prompt

### A. Video Objective
Sell flameless porch candles, autumn wreaths, and seasonal home decor.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Flameless beeswax amber LED pillar candles inside carved heirloom pumpkins.

### D. Environment, Physical Geography & Prop Continuity
Historic brick front porch strewn with crimson maple leaves at blue hour. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 35mm crane climb up curved stone steps past glowing pumpkin faces

### F. Lighting
Deep cobalt autumn twilight warmed by 2200K candle glow inside pumpkins

### G. Motion, Physics & Action Timing
Five varied heirloom pumpkins ignite one by one up the stone porch steps. Wind rustles dry maple leaves across the welcome mat below warm brass sconce.

### H. Audio
Crisp dry leaf scrape on stone, distant owl hoot, gentle wind chime.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
melted distorted pumpkin faces, uncanny floating flames, flickering brick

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

- Inspired by Cozy autumn porch Halloween decor reels observed on Pinterest, 2025-10. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

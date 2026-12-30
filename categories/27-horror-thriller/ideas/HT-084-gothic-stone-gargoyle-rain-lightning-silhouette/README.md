# HT-084: Cathedral Rain-Lashed Gargoyle Lightning Silhouette

Category: Horror and Thriller
Subcategory: Gothic Horror Mood
Concept ID: HT-084
Duration: 8 seconds
Difficulty: Beginner
Format: Text-to-Video
Target Audience: Gothic cinema & Batman/Castlevania fans
Recommended Platform: Instagram Reels, YouTube Shorts, Vimeo
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Deliver timeless gothic storm mood in 8 dramatic seconds.

## Visual Hook

Carved stone gargoyle spouting midnight rain high above dark spires lit by jagged horizon lightning.

## Creative Objective

Teach pouring rainwater spout off carved stone gargoyle in lightning flash.

## Why This Concept Works

Storm-lashed gothic gargoyles set instant dark-thriller atmosphere.

## Required References

- `@PRODUCT_REFERENCE` (required): Weathered carved stone cathedral gargoyle spouting heavy rainwater against storm sky.
- `@LOCATION_REFERENCE` (required): High gothic limestone cathedral parapet during midnight thunderstorm.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — High gothic limestone cathedral parapet during midnight thunderstorm.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Weathered carved stone cathedral gargoyle spouting heavy rainwater against storm sky.)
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
Rain pours steadily out of weathered stone gargoyle spout overlooking dark city spires.

Scene 2 (4–8s):
Duration: 4 seconds.
Blinding jagged lightning flash illuminates sharp carved stone fangs and soaring gothic buttresses.

## Main Production Prompt

### A. Video Objective
Teach pouring rainwater spout off carved stone gargoyle in lightning flash.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Weathered carved stone cathedral gargoyle spouting heavy rainwater against storm sky..

### D. Environment, Physical Geography & Prop Continuity
High gothic limestone cathedral parapet during midnight thunderstorm.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Low 35mm cathedral ledge push-in past spouting stone gargoyle.

### F. Lighting
Pitch-dark stormy night illuminated starkly by brilliant violet-white lightning flash.

### G. Motion, Physics & Action Timing
Rain pours steadily out of weathered stone gargoyle spout overlooking dark city spires. Blinding jagged lightning flash illuminates sharp carved stone fangs and soaring gothic buttresses.

### H. Audio
Heavy pounding storm rain, deafening sharp thunderclap crack.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
stone gargoyle coming alive flying like cartoon, distorted spire, watermark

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

- Inspired by Inspired by gothic cathedral storm cinema loops on Vimeo (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

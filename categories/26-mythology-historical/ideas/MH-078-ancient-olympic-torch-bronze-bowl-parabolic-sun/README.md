# MH-078: Ancient Olympia Parabolic Mirror Sacred Flame Ignite

Category: Mythology and Historical Cinematics
Subcategory: Classical Greek Heritage
Concept ID: MH-078
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Sports, Olympic history & cinema fans
Recommended Platform: Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Celebrate the pure solar origin ritual of the Olympic flame.

## Visual Hook

Pure concentrated Mediterranean sunlight igniting the sacred Olympic torch cleanly without flint or match.

## Creative Objective

Teach pinpoint blinding sunbeam focal point blooming suddenly into bright torch flame.

## Why This Concept Works

Igniting the Olympic flame purely from sunlight feels sacred and timeless.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A serene priestess in draped white pleated peplos holding an unlit bronze torch squarely at mirror focal point.
- `@PRODUCT_REFERENCE` (required): Polished bronze parabolic mirror concentrating blinding noon sunlight into bright spark.
- `@LOCATION_REFERENCE` (required): Sun-drenched ancient Olympia marble ruin courtyard surrounded by olive trees.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A serene priestess in draped white pleated peplos holding an unlit bronze torch squarely at mirror focal point.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sun-drenched ancient Olympia marble ruin courtyard surrounded by olive trees.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Polished bronze parabolic mirror concentrating blinding noon sunlight into bright spark.)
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
Priestess holds bronze torch tip steady at focal center of polished parabolic concave mirror.

Scene 2 (5–10s):
Duration: 5 seconds.
Smoke curls abruptly upward blooming smoothly into bright dancing golden Olympic flame.

## Main Production Prompt

### A. Video Objective
Teach pinpoint blinding sunbeam focal point blooming suddenly into bright torch flame.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A serene priestess in draped white pleated peplos holding an unlit bronze torch squarely at mirror focal point.. Polished bronze parabolic mirror concentrating blinding noon sunlight into bright spark..

### D. Environment, Physical Geography & Prop Continuity
Sun-drenched ancient Olympia marble ruin courtyard surrounded by olive trees.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Tight 85mm push-in on torch tip inside polished bronze parabolic bowl bursting into flame.

### F. Lighting
Blinding crisp Mediterranean noon sunlight glinting brightly off bronze bowl.

### G. Motion, Physics & Action Timing
Priestess holds bronze torch tip steady at focal center of polished parabolic concave mirror. Smoke curls abruptly upward blooming smoothly into bright dancing golden Olympic flame.

### H. Audio
Quiet olive-grove cicadas broken by crisp sudden flame ignition *WHOOSH!*.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
modern cigarette lighter, distorted bronze bowl, extra fingers, watermark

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

- Inspired by Inspired by ancient Olympia torch-lighting ceremony reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

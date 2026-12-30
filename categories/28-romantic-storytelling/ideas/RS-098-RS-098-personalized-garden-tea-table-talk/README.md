# RS-098: Personalized Garden Tea Table Talk

Category: Romantic Storytelling
Subcategory: Personalized Romance
Concept ID: RS-098
Duration: 15 seconds
Difficulty: Advanced
Format: Reference-to-Video
Target Audience: Couple creators, family storytellers
Recommended Platform: Instagram Reels / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Personalized garden-morning dialogue scene starring @PERSON_REFERENCE with natural @VOICE_REFERENCE delivery.

## Visual Hook

Morning rose petals frame @PERSON_REFERENCE pouring warm tea and speaking affectionately.

## Creative Objective

Teach clean outdoor floral depth and natural lip-sync without stiff head posture.

## Why This Concept Works

Garden tea scenes feel timeless, welcoming, and ideal for Mother's Day or partner tributes.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Creator likeness (@PERSON_REFERENCE) smiling warmly across a sunlit garden wrought-iron tea table.
- `@PRODUCT_REFERENCE` (required): Porcelain floral teapot (@PRODUCT_REFERENCE) and lace tablecloth.
- `@LOCATION_REFERENCE` (required): Blooming English-style rose arbor garden (@LOCATION_REFERENCE) bathed in soft morning light.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator likeness (@PERSON_REFERENCE) smiling warmly across a sunlit garden wrought-iron tea table.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Blooming English-style rose arbor garden (@LOCATION_REFERENCE) bathed in soft morning light.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Porcelain floral teapot (@PRODUCT_REFERENCE) and lace tablecloth.)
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
Steaming amber tea pours neatly from porcelain spout into delicate floral cup.

Scene 2 (7–15s):
Duration: 8 seconds.
@PERSON_REFERENCE sets teapot down, looks warmly across table, and delivers affectionate @VOICE_REFERENCE greeting.

## Main Production Prompt

### A. Video Objective
Teach clean outdoor floral depth and natural lip-sync without stiff head posture.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Creator likeness (@PERSON_REFERENCE) smiling warmly across a sunlit garden wrought-iron tea table.. Porcelain floral teapot (@PRODUCT_REFERENCE) and lace tablecloth..

### D. Environment, Physical Geography & Prop Continuity
Blooming English-style rose arbor garden (@LOCATION_REFERENCE) bathed in soft morning light.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm across-table medium shot framed gently by soft-focus climbing roses.

### F. Lighting
Soft luminous morning garden sunlight filtering through rose arbor leaves.

### G. Motion, Physics & Action Timing
Steaming amber tea pours neatly from porcelain spout into delicate floral cup. @PERSON_REFERENCE sets teapot down, looks warmly across table, and delivers affectionate @VOICE_REFERENCE greeting.

### H. Audio
Gentle garden birdsong, crisp porcelain clink, warm clear @VOICE_REFERENCE dialogue.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
robotic unblinking face, distorted pouring spout, plastic roses, watermark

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

- Inspired by AIFM personalized garden dialogue workflow (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

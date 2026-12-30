# DR-091: Personalized Science Lab Host Explain

Category: Documentary and Real-World Stories
Subcategory: Personalized Documentary
Concept ID: DR-091
Duration: 15 seconds
Difficulty: Advanced
Format: Reference-to-Video
Target Audience: STEM educators, medical/tech explainers, AIFM students
Recommended Platform: YouTube Shorts / LinkedIn
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Personalized STEM documentary explainer anchoring @PERSON_REFERENCE in a credible lab.

## Visual Hook

@PERSON_REFERENCE lifts eyes from a research microscope to break down a breakthrough clearly.

## Creative Objective

Teach clean white-coat exposure and natural @VOICE_REFERENCE educational delivery.

## Why This Concept Works

STEM creators use lab standups to make complex discoveries approachable.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Creator likeness (@PERSON_REFERENCE) in clean white lab coat turning smoothly from microscope toward camera.
- `@PRODUCT_REFERENCE` (required): Precision silver optical microscope (@PRODUCT_REFERENCE) and glass petri dishes.
- `@LOCATION_REFERENCE` (required): Bright modern university biology research lab (@LOCATION_REFERENCE) softly blurred behind.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator likeness (@PERSON_REFERENCE) in clean white lab coat turning smoothly from microscope toward camera.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright modern university biology research lab (@LOCATION_REFERENCE) softly blurred behind.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Precision silver optical microscope (@PRODUCT_REFERENCE) and glass petri dishes.)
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
@PERSON_REFERENCE adjusts fine microscope focus dial peering carefully into eyepiece.

Scene 2 (7–15s):
Duration: 8 seconds.
Turns smoothly toward camera smiling warmly and delivers crisp @VOICE_REFERENCE science breakdown.

## Main Production Prompt

### A. Video Objective
Teach clean white-coat exposure and natural @VOICE_REFERENCE educational delivery.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Creator likeness (@PERSON_REFERENCE) in clean white lab coat turning smoothly from microscope toward camera.. Precision silver optical microscope (@PRODUCT_REFERENCE) and glass petri dishes..

### D. Environment, Physical Geography & Prop Continuity
Bright modern university biology research lab (@LOCATION_REFERENCE) softly blurred behind.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm smooth lateral bench slide moving from microscope lens onto @PERSON_REFERENCE.

### F. Lighting
Clean bright 5000K architectural lab daylight keeping white coat textured, not blown out.

### G. Motion, Physics & Action Timing
@PERSON_REFERENCE adjusts fine microscope focus dial peering carefully into eyepiece. Turns smoothly toward camera smiling warmly and delivers crisp @VOICE_REFERENCE science breakdown.

### H. Audio
Soft precision dial click, quiet sterile lab air hum, clear engaging @VOICE_REFERENCE speech.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
sci-fi glowing neon green bubbling beakers, identity drift on @PERSON_REFERENCE, extra hands, watermark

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

- Inspired by AIFM personalized STEM-doc workflow (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

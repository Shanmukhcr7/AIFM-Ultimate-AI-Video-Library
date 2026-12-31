# ES-100: Heron Returning To Restored City Lake At Dawn

Category: Environment and Sustainability
Subcategory: Wildlife Habitat & Pollinators
Concept ID: ES-100
Duration: 15 seconds
Difficulty: Beginner
Format: Text-to-Video
Target Audience: Urban conservationists, documentary storytellers
Recommended Platform: YouTube Shorts / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Poetic closing tribute to urban ecological restoration.

## Visual Hook

When neighbors clean one neglected city lake, wild herons return right beside the morning skyline.

## Creative Objective

Leave viewers with awe at how swiftly nature rebounds when given space.

## Why This Concept Works

Serene dawn mist, lotus blooms, and soft skyline create an emotional finale.

## Required References

- `@PRODUCT_REFERENCE` (required): Graceful grey heron wading quietly among restored lotus and reeds in city lake.
- `@LOCATION_REFERENCE` (required): Misty morning Bengaluru-style restored urban lake framed by soft city skyline.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Misty morning Bengaluru-style restored urban lake framed by soft city skyline.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Graceful grey heron wading quietly among restored lotus and reeds in city lake.)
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
Graceful grey heron steps silently through shallow reeds beside pink morning lotus.

Scene 2 (7–15s):
Duration: 8 seconds.
Camera pulls gently back revealing misty city apartment skyline mirrored in clean lake.

## Main Production Prompt

### A. Video Objective
Leave viewers with awe at how swiftly nature rebounds when given space.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Graceful grey heron wading quietly among restored lotus and reeds in city lake..

### D. Environment, Physical Geography & Prop Continuity
Misty morning Bengaluru-style restored urban lake framed by soft city skyline.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm slow telephoto glide across glassy dawn mist framing heron and distant towers.

### F. Lighting
Soft rose-gold sunrise mist glowing gently across lotus pads and skyline silhouette.

### G. Motion, Physics & Action Timing
Graceful grey heron steps silently through shallow reeds beside pink morning lotus. Camera pulls gently back revealing misty city apartment skyline mirrored in clean lake.

### H. Audio
Gentle water step ripple, distant morning koel bird call, serene dawn hush.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
floating foam scum, plastic trash, warped skyline, watermark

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

- Inspired by Inspired by Bengaluru & Singapore urban lake restoration films (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

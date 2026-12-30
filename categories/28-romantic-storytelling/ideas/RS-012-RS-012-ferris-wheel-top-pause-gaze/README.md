# RS-012: Ferris Wheel Top Pause Gaze

Category: Romantic Storytelling
Subcategory: Evening Romance
Concept ID: RS-012
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Short-film creators, youth romance storytellers
Recommended Platform: YouTube Shorts / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At the top pause of a Ferris wheel ride, noisy fairground chaos fades into a quiet shared gaze over city lights.

## Visual Hook

The gondola sways gently to a halt at the very peak above glowing neon fairground lights.

## Creative Objective

Teach multi-color carnival bokeh reflections on faces inside a gently swaying cabin.

## Why This Concept Works

The Ferris-wheel peak pause is an iconic cinematic beat for unspoken confession.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Young couple in autumn jackets (@PERSON_REFERENCE) seated close in an open carnival gondola.
- `@PRODUCT_REFERENCE` (required): Warm glowing carnival neon lights reflected in eyes.
- `@LOCATION_REFERENCE` (required): Topmost point of a classic carnival Ferris wheel overlooking glittering dusk midway below.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Young couple in autumn jackets (@PERSON_REFERENCE) seated close in an open carnival gondola.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Topmost point of a classic carnival Ferris wheel overlooking glittering dusk midway below.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Warm glowing carnival neon lights reflected in eyes.)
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
Gondola rises gently past glittering fairground spokes and settles softly at the apex.

Scene 2 (7–15s):
Duration: 8 seconds.
Looking out over lights, he turns toward her instead; she catches his glance and smiles quietly as wind stirs her hair.

## Main Production Prompt

### A. Video Objective
Teach multi-color carnival bokeh reflections on faces inside a gently swaying cabin.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Young couple in autumn jackets (@PERSON_REFERENCE) seated close in an open carnival gondola.. Warm glowing carnival neon lights reflected in eyes..

### D. Environment, Physical Geography & Prop Continuity
Topmost point of a classic carnival Ferris wheel overlooking glittering dusk midway below.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm tight cabin two-shot with subtle gentle pendulum sway matching gondola motion.

### F. Lighting
Soft magenta and amber carnival bulb reflections dancing gently across faces against dark blue sky.

### G. Motion, Physics & Action Timing
Gondola rises gently past glittering fairground spokes and settles softly at the apex. Looking out over lights, he turns toward her instead; she catches his glance and smiles quietly as wind stirs her hair.

### H. Audio
Distant muffled calliope and crowd murmur fading down into quiet high-altitude wind.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
spinning chaotic background blur, deformed gondola bars, neon skin clipping, watermark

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

- Inspired by Inspired by classic carnival romance film edits on YouTube Shorts (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

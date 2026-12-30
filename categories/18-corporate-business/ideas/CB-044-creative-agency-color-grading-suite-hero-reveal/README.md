# CB-044: Creative Agency Color Grading Suite Hero Reveal

Category: Corporate and Business Promotions
Subcategory: Creative & Media Agencies
Concept ID: CB-044
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video + Reference-to-Video
Target Audience: Brand CMOs, commercial producers
Recommended Platform: LinkedIn, Instagram, Vimeo
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Show raw craft behind agency polish by highlighting the tactile moment footage comes alive.

## Visual Hook

Fingertips spinning a weighted trackball smoothly as an entire commercial frame shifts from flat gray log to rich cinema gold.

## Creative Objective

Attract high-budget commercial production and post-production retainers.

## Why This Concept Works

Seeing log-to-cinema color transformation in real time proves technical taste instantly.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A 34-year-old senior colorist in minimalist black knitwear adjusting weighted trackballs on a grading console.
- `@PRODUCT_REFERENCE` (required): Tactile matte-black 3-ball color grading control surface and calibrated OLED reference monitor.
- `@LOCATION_REFERENCE` (required): Dim calibrated D65 neutral gray post-production theater with acoustic felt walls.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A 34-year-old senior colorist in minimalist black knitwear adjusting weighted trackballs on a grading console.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dim calibrated D65 neutral gray post-production theater with acoustic felt walls.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tactile matte-black 3-ball color grading control surface and calibrated OLED reference monitor.)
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
Colorist's fingertips roll the weighted silver trackball gently across the dark matte console.

Scene 2 (7–15s):
Duration: 8 seconds.
On the calibrated OLED display, a flat gray landscape blossoms smoothly into warm cinematic golden hour.

## Main Production Prompt

### A. Video Objective
Attract high-budget commercial production and post-production retainers.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A 34-year-old senior colorist in minimalist black knitwear adjusting weighted trackballs on a grading console.. Tactile matte-black 3-ball color grading control surface and calibrated OLED reference monitor..

### D. Environment, Physical Geography & Prop Continuity
Dim calibrated D65 neutral gray post-production theater with acoustic felt walls.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow over-the-shoulder 50mm dolly push toward the grading console and glowing reference monitor.

### F. Lighting
Calibrated soft 6500K bias light behind monitor, deep neutral shadows, warm screen bounce on hands.

### G. Motion, Physics & Action Timing
Colorist's fingertips roll the weighted silver trackball gently across the dark matte console. On the calibrated OLED display, a flat gray landscape blossoms smoothly into warm cinematic golden hour.

### H. Audio
Subtle smooth trackball spin bearing whisper, quiet calibrated suite stillness.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
blinding neon RGB gamer lights, distorted fingers, extra balls on console, watermark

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

- Inspired by Inspired by boutique post-production house reels on Vimeo (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

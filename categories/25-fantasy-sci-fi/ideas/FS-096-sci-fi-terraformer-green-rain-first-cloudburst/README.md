# FS-096: First Engineered Rainstorm Over Barren Crater Dome

Category: Fantasy and Science Fiction
Subcategory: Hopeful Sci-Fi
Concept ID: FS-096
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Sci-fi & climate-hope audiences
Recommended Platform: YouTube, Vimeo
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Celebrate the emotional climax of multi-generational planetary terraforming.

## Visual Hook

Two colonists taking off their helmets for the very first time as engineered silver rain kisses dusty crater rock.

## Creative Objective

Teach joyful awe-struck upward faces welcoming first genuine rain.

## Why This Concept Works

Stepping outside without helmets into first alien rain delivers immense emotional payoff.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Two colony engineers removing helmets cautiously outside airlock smiling up at first real outdoor alien rain.
- `@PRODUCT_REFERENCE` (required): Fresh silver raindrops splashing cleanly onto dusty crater rocks beside glowing colony lights.
- `@LOCATION_REFERENCE` (required): Barren gray crater colony rim beneath newly darkened indigo rainclouds.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Two colony engineers removing helmets cautiously outside airlock smiling up at first real outdoor alien rain.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Barren gray crater colony rim beneath newly darkened indigo rainclouds.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Fresh silver raindrops splashing cleanly onto dusty crater rocks beside glowing colony lights.)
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
Airlock doors slide open; two engineers step cautiously onto dusty rock looking upward.

Scene 2 (7–15s):
Duration: 8 seconds.
First heavy silver raindrops splash dark spots onto gray dust; both laugh joyfully tipping faces skyward.

## Main Production Prompt

### A. Video Objective
Teach joyful awe-struck upward faces welcoming first genuine rain.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Two colony engineers removing helmets cautiously outside airlock smiling up at first real outdoor alien rain.. Fresh silver raindrops splashing cleanly onto dusty crater rocks beside glowing colony lights..

### D. Environment, Physical Geography & Prop Continuity
Barren gray crater colony rim beneath newly darkened indigo rainclouds.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 35mm push-in framing laughing colonists tilting faces skyward into silver rain.

### F. Lighting
Cool dramatic newly formed storm clouds warmed softly by amber colony lights.

### G. Motion, Physics & Action Timing
Airlock doors slide open; two engineers step cautiously onto dusty rock looking upward. First heavy silver raindrops splash dark spots onto gray dust; both laugh joyfully tipping faces skyward.

### H. Audio
Quiet metallic airlock sigh opening into lush gentle pattering rain and relieved happy laughs.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
choking suffocating horror, distorted faces, extra fingers, watermark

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

- Inspired by Inspired by Red Mars / terraforming emotional climax concepts (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

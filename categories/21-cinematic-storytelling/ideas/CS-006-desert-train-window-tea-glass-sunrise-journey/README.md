# CS-006: Overland Desert Train Window Sunrise Reflection

Category: Cinematic Storytelling
Subcategory: Journey & Solitude
Concept ID: CS-006
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Travel cinema fans, indie filmmakers
Recommended Platform: Instagram Reels, YouTube, Vimeo
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Evoke quiet meditative stillness inside motion during a long overland rail journey.

## Visual Hook

Concentric ripples dancing softly inside morning tea as endless golden desert dunes glide past glass.

## Creative Objective

Teach window-reflection framing and subtle motion-within-stillness.

## Why This Concept Works

Tea ripples on a sunlit wooden train sill encapsulate slow-cinema poetry.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A contemplative 32-year-old traveler in linen shirt gazing silently out an open wooden train window.
- `@PRODUCT_REFERENCE` (required): Small glass cup of amber tea vibrating gently with rhythmic track clack on wooden sill.
- `@LOCATION_REFERENCE` (required): Vintage sleeper train compartment gliding across vast golden Rajasthan/desert dunes at dawn.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A contemplative 32-year-old traveler in linen shirt gazing silently out an open wooden train window.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Vintage sleeper train compartment gliding across vast golden Rajasthan/desert dunes at dawn.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Small glass cup of amber tea vibrating gently with rhythmic track clack on wooden sill.)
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
Glass of amber chai ripples rhythmically on the sunlit teak train windowsill.

Scene 2 (7–15s):
Duration: 8 seconds.
Camera lifts to traveler's calm eyes reflecting passing golden dunes in warm dawn wind.

## Main Production Prompt

### A. Video Objective
Teach window-reflection framing and subtle motion-within-stillness.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A contemplative 32-year-old traveler in linen shirt gazing silently out an open wooden train window.. Small glass cup of amber tea vibrating gently with rhythmic track clack on wooden sill..

### D. Environment, Physical Geography & Prop Continuity
Vintage sleeper train compartment gliding across vast golden Rajasthan/desert dunes at dawn.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 50mm interior dolly glide from trembling tea glass up to traveler's sunlit profile.

### F. Lighting
Warm golden sunrise pouring horizontally across red desert sand and weathered teak sill.

### G. Motion, Physics & Action Timing
Glass of amber chai ripples rhythmically on the sunlit teak train windowsill. Camera lifts to traveler's calm eyes reflecting passing golden dunes in warm dawn wind.

### H. Audio
Rhythmic iron rail clack-clack, warm morning wind rush, gentle glass vibration.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
warped bending train car, melting dunes, extra fingers, watermark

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

- Inspired by Inspired by slow-cinema Indian rail shorts on Vimeo & YouTube (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

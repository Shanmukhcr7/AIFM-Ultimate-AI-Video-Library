# NP-099: Personalized Anchor Cutting Between Two Global Landmarks

Category: News and Presenter Videos
Subcategory: Multilingual & Personalized AI Presenters
Concept ID: NP-099
Duration: 20 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Global creators, travel-news narrators, AIFM students
Recommended Platform: YouTube Shorts / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Two-scene personalized global-correspondent workflow.

## Visual Hook

Report the headline from your studio, then cut straight to @LOCATION_REFERENCE for on-site context.

## Creative Objective

Preserve @PERSON_REFERENCE identity seamlessly across indoor studio and outdoor city.

## Why This Concept Works

Multi-location presenter cuts bring world-correspondent scale to solo creators.

## Required References

- `@PERSON_REFERENCE` (optional/talent): @PERSON_REFERENCE presenter reporting from studio desk then @LOCATION_REFERENCE landmark.
- `@PRODUCT_REFERENCE` (required): Broadcast studio desk in Scene 1 cutting to @LOCATION_REFERENCE scenic terrace in Scene 2.
- `@LOCATION_REFERENCE` (required): Modern studio transitioning cleanly to @LOCATION_REFERENCE iconic city overlook.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — @PERSON_REFERENCE presenter reporting from studio desk then @LOCATION_REFERENCE landmark.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Modern studio transitioning cleanly to @LOCATION_REFERENCE iconic city overlook.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Broadcast studio desk in Scene 1 cutting to @LOCATION_REFERENCE scenic terrace in Scene 2.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–10s, Scene 2: 10–20s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–10s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (10–20s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–10s):
Duration: 10 seconds.
@PERSON_REFERENCE introduces international story crisply behind studio desk.

Scene 2 (10–20s):
Duration: 10 seconds.
Cut reveals @PERSON_REFERENCE outdoors at @LOCATION_REFERENCE continuing seamless report.

## Main Production Prompt

### A. Video Objective
Preserve @PERSON_REFERENCE identity seamlessly across indoor studio and outdoor city.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
@PERSON_REFERENCE presenter reporting from studio desk then @LOCATION_REFERENCE landmark.. Broadcast studio desk in Scene 1 cutting to @LOCATION_REFERENCE scenic terrace in Scene 2..

### D. Environment, Physical Geography & Prop Continuity
Modern studio transitioning cleanly to @LOCATION_REFERENCE iconic city overlook.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm studio medium shot cutting cleanly to 35mm sunlit @LOCATION_REFERENCE standup.

### F. Lighting
Clean indoor broadcast light transitioning to crisp golden-hour city light.

### G. Motion, Physics & Action Timing
@PERSON_REFERENCE introduces international story crisply behind studio desk. Cut reveals @PERSON_REFERENCE outdoors at @LOCATION_REFERENCE continuing seamless report.

### H. Audio
@VOICE_REFERENCE continuous seamless news narration across both scenes.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
mismatched face identity, robotic lip flap, extra fingers, watermark

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 10s / 10s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Inspired by AIFM multi-location presenter workflows (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# RI-024: Chair Stand-Up Continuity Using @PREVIOUS_SCENE_LAST_FRAME

Category: Realistic AI Human Identity Videos
Subcategory: Scene-to-Scene Frame Continuity
Concept ID: RI-024
Duration: 20 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: AI narrative filmmakers, AIFM students
Recommended Platform: YouTube Shorts / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Complex posture-change continuity drill for AI filmmakers.

## Visual Hook

Chaining a seated close-up into a standing walk-away using @PREVIOUS_SCENE_LAST_FRAME.

## Creative Objective

Prevent sudden height/wardrobe shifts during seated-to-standing transition.

## Why This Concept Works

Mastering sit-to-stand continuity unlocks true multi-shot narrative scenes.

## Required References

- `@PERSON_REFERENCE` (optional/talent): @PERSON_REFERENCE finishing notebook entry seated then standing smoothly via @PREVIOUS_SCENE_LAST_FRAME.
- `@PRODUCT_REFERENCE` (required): Wooden study chair and @OUTFIT_REFERENCE jacket staying identical across stand-up.
- `@LOCATION_REFERENCE` (required): Warm sunlit study room @LOCATION_REFERENCE.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — @PERSON_REFERENCE finishing notebook entry seated then standing smoothly via @PREVIOUS_SCENE_LAST_FRAME.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit study room @LOCATION_REFERENCE.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Wooden study chair and @OUTFIT_REFERENCE jacket staying identical across stand-up.)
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
@PERSON_REFERENCE closes notebook seated calmly at oak desk, placing hands on armrests.

Scene 2 (10–20s):
Duration: 10 seconds.
From @PREVIOUS_SCENE_LAST_FRAME, rises smoothly and walks toward sunlit window.

## Main Production Prompt

### A. Video Objective
Prevent sudden height/wardrobe shifts during seated-to-standing transition.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
@PERSON_REFERENCE finishing notebook entry seated then standing smoothly via @PREVIOUS_SCENE_LAST_FRAME.. Wooden study chair and @OUTFIT_REFERENCE jacket staying identical across stand-up..

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit study room @LOCATION_REFERENCE.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm tripod-to-slight-tilt rising cleanly as @PERSON_REFERENCE stands.

### F. Lighting
Consistent warm morning window light from right side.

### G. Motion, Physics & Action Timing
@PERSON_REFERENCE closes notebook seated calmly at oak desk, placing hands on armrests. From @PREVIOUS_SCENE_LAST_FRAME, rises smoothly and walks toward sunlit window.

### H. Audio
Soft wooden chair slide, crisp footsteps on wood floor.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
morphing chair legs, shifting jacket color, extra limbs, watermark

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

- Inspired by Inspired by AIFM multi-shot sit-to-stand continuity drills (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

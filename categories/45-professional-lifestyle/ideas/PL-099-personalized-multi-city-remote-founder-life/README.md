# PL-099: Personalized Remote Founder Working Across Two Cities

Category: Professional Lifestyle Videos
Subcategory: Consultants, Travel & Business Mobility
Concept ID: PL-099
Duration: 20 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Location-independent founders, AIFM students
Recommended Platform: Instagram Reels / LinkedIn
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Two-scene personalized global-nomad founder lifestyle template.

## Visual Hook

Tell your location-independent story across two global cities keeping your likeness locked.

## Creative Objective

Preserve @PERSON_REFERENCE identity seamlessly across distinct city backdrops.

## Why This Concept Works

Multi-city lifestyle templates demonstrate portable modern careers cleanly.

## Required References

- `@PERSON_REFERENCE` (optional/talent): @PERSON_REFERENCE working calmly at @LOCATION_REFERENCE café then @LOCATION_REFERENCE terrace.
- `@PRODUCT_REFERENCE` (required): Sleek laptop and espresso in Scene 1 cutting to sunset notebook walk in Scene 2.
- `@LOCATION_REFERENCE` (required): Two distinct @LOCATION_REFERENCE cities connected seamlessly.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — @PERSON_REFERENCE working calmly at @LOCATION_REFERENCE café then @LOCATION_REFERENCE terrace.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Two distinct @LOCATION_REFERENCE cities connected seamlessly.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek laptop and espresso in Scene 1 cutting to sunset notebook walk in Scene 2.)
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
@PERSON_REFERENCE wraps focused morning laptop sprint at sunny @LOCATION_REFERENCE cafe.

Scene 2 (10–20s):
Duration: 10 seconds.
Cut reveals @PERSON_REFERENCE strolling relaxed at dusk in second @LOCATION_REFERENCE city.

## Main Production Prompt

### A. Video Objective
Preserve @PERSON_REFERENCE identity seamlessly across distinct city backdrops.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
@PERSON_REFERENCE working calmly at @LOCATION_REFERENCE café then @LOCATION_REFERENCE terrace.. Sleek laptop and espresso in Scene 1 cutting to sunset notebook walk in Scene 2..

### D. Environment, Physical Geography & Prop Continuity
Two distinct @LOCATION_REFERENCE cities connected seamlessly.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm sunlit morning cafe close-up cutting smoothly to 35mm sunset terrace walk.

### F. Lighting
Bright crisp morning cafe light transitioning to warm golden sunset city glow.

### G. Motion, Physics & Action Timing
@PERSON_REFERENCE wraps focused morning laptop sprint at sunny @LOCATION_REFERENCE cafe. Cut reveals @PERSON_REFERENCE strolling relaxed at dusk in second @LOCATION_REFERENCE city.

### H. Audio
@VOICE_REFERENCE seamless global-nomad reflection across both scenes.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
mismatched face identity, sand-on-laptop beach cliche, extra limbs, watermark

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

- Inspired by Inspired by AIFM multi-location remote-founder workflows (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

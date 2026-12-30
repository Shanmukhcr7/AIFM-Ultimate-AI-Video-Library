# CS-049: Old City Rooftop Sunset Pigeon Flock Release

Category: Cinematic Storytelling
Subcategory: Urban Poetry & Heritage
Concept ID: CS-049
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: World cinema & indie visual fans
Recommended Platform: Instagram Reels, YouTube, Vimeo
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Capture classic urban rooftop poetry and exhilarating upward kinetic release.

## Visual Hook

Thirty white pigeons exploding gracefully upward into golden sunset haze above ancient rooftops.

## Creative Objective

Teach chaotic flock flight coherence and golden sunset rim lighting.

## Why This Concept Works

A swirling flock catching golden sunset backlight over old rooftops is pure cinema.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A 60-year-old rooftop keeper in weathered sweater waving a white cloth gently as white birds burst skyward.
- `@PRODUCT_REFERENCE` (required): Wooden rooftop dovecote coop opening into golden evening sky.
- `@LOCATION_REFERENCE` (required): Historic sandstone/brick old-city rooftops glowing amber at golden sunset.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A 60-year-old rooftop keeper in weathered sweater waving a white cloth gently as white birds burst skyward.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Historic sandstone/brick old-city rooftops glowing amber at golden sunset.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Wooden rooftop dovecote coop opening into golden evening sky.)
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
Keeper unlatches wooden rooftop coop door calmly against glowing golden skyline.

Scene 2 (7–15s):
Duration: 8 seconds.
Flock of white pigeons bursts upward in graceful spiraling arc as keeper watches smiling.

## Main Production Prompt

### A. Video Objective
Teach chaotic flock flight coherence and golden sunset rim lighting.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A 60-year-old rooftop keeper in weathered sweater waving a white cloth gently as white birds burst skyward.. Wooden rooftop dovecote coop opening into golden evening sky..

### D. Environment, Physical Geography & Prop Continuity
Historic sandstone/brick old-city rooftops glowing amber at golden sunset.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Low 24mm wide gimbal tilt following the keeper's gesture straight up into soaring white wings.

### F. Lighting
Rich amber sunset backlighting translucent white wing feathers above hazy old-city skyline.

### G. Motion, Physics & Action Timing
Keeper unlatches wooden rooftop coop door calmly against glowing golden skyline. Flock of white pigeons bursts upward in graceful spiraling arc as keeper watches smiling.

### H. Audio
Thunderous crisp flap of dozens of wings lifting together, distant evening city hum.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
mutated two-headed birds, floating frozen pigeons, distorted rooftops, watermark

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

- Inspired by Inspired by Old Delhi / Brooklyn rooftop pigeon-keeper documentaries (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

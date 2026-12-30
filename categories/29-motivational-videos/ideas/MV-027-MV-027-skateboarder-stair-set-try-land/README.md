# MV-027: Skateboarder Stair Set Try Land

Category: Motivational Videos
Subcategory: Failure & Recovery
Concept ID: MV-027
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Action sports creators, youth persistence editors
Recommended Platform: TikTok / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Showing why skaters never quit: brushing off concrete dust, walking back up, and finally rolling away clean.

## Visual Hook

Scuffed knees dust off concrete calmly before rolling back to the top for try number twenty.

## Creative Objective

Teach gritty concrete impact recovery transitioning into crisp clean stair landing.

## Why This Concept Works

Skateboard persistence is pure visual proof that falling is part of landing.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Skateboarder in scuffed sneakers and tee (@PERSON_REFERENCE) dusting off jeans calmly and climbing back up concrete stairs.
- `@PRODUCT_REFERENCE` (required): Scratched maple skateboard snapping crisp ollie down five concrete steps.
- `@LOCATION_REFERENCE` (required): Sunlit urban plaza concrete stair set bathed in golden late-afternoon shadows.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Skateboarder in scuffed sneakers and tee (@PERSON_REFERENCE) dusting off jeans calmly and climbing back up concrete stairs.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit urban plaza concrete stair set bathed in golden late-afternoon shadows.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Scratched maple skateboard snapping crisp ollie down five concrete steps.)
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
Skater picks up scuffed board off pavement, dusts knees calmly, and walks steadily back upstairs.

Scene 2 (7–15s):
Duration: 8 seconds.
Fast push, crisp wooden pop down five steps, bolts-clean landing rolling smoothly away grinning.

## Main Production Prompt

### A. Video Objective
Teach gritty concrete impact recovery transitioning into crisp clean stair landing.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Skateboarder in scuffed sneakers and tee (@PERSON_REFERENCE) dusting off jeans calmly and climbing back up concrete stairs.. Scratched maple skateboard snapping crisp ollie down five concrete steps..

### D. Environment, Physical Geography & Prop Continuity
Sunlit urban plaza concrete stair set bathed in golden late-afternoon shadows.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm low fisheye-style curb glide rolling smoothly alongside final clean landing.

### F. Lighting
Long warm golden late-afternoon plaza shadows slicing crisp concrete steps.

### G. Motion, Physics & Action Timing
Skater picks up scuffed board off pavement, dusts knees calmly, and walks steadily back upstairs. Fast push, crisp wooden pop down five steps, bolts-clean landing rolling smoothly away grinning.

### H. Audio
Crisp maple tail snap, hollow midair board spin, clean four-wheel concrete stomp, triumphant shout.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
bone-breaking weird ragdoll fall, floating board midair, distorted stairs, watermark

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

- Inspired by Inspired by skate-battle persistence TikToks (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# FL-093: Glowing Jade Rabbit Lanterns Along Misty Park Lake

Category: Festival and Cultural Celebrations
Subcategory: Lights & Lantern Festivals
Concept ID: FL-093
Duration: 15 seconds
Difficulty: Beginner
Format: Text-to-Video
Target Audience: Family travel creators, urban park festivals
Recommended Platform: TikTok / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Whimsical Mid-Autumn evening park stroll.

## Visual Hook

Glowing silk rabbit lanterns mirror softly across lotus ponds beneath the brightest full moon.

## Creative Objective

Balance warm glowing silk sculptures with cool moonlight reflections.

## Why This Concept Works

Whimsical glowing bunny lanterns feel magical for families and travelers.

## Required References

- `@PRODUCT_REFERENCE` (required): Whimsical illuminated silk rabbit and crescent-moon park lanterns glowing over lotus pond.
- `@LOCATION_REFERENCE` (required): Peaceful urban Chinese park bridge under bright full harvest moon.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Peaceful urban Chinese park bridge under bright full harvest moon.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Whimsical illuminated silk rabbit and crescent-moon park lanterns glowing over lotus pond.)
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
Glowing pearl-white silk rabbit lanterns sit gracefully beside blooming lotus pads.

Scene 2 (7–15s):
Duration: 8 seconds.
Camera glides over stone arch bridge framing full harvest moon reflected cleanly in dark pond.

## Main Production Prompt

### A. Video Objective
Balance warm glowing silk sculptures with cool moonlight reflections.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Whimsical illuminated silk rabbit and crescent-moon park lanterns glowing over lotus pond..

### D. Environment, Physical Geography & Prop Continuity
Peaceful urban Chinese park bridge under bright full harvest moon.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm smooth arched-bridge glide overlooking glowing rabbit lanterns and moon reflection.

### F. Lighting
Cool silvery full-moonlight contrasting warm pearl-and-amber illuminated silk lanterns.

### G. Motion, Physics & Action Timing
Glowing pearl-white silk rabbit lanterns sit gracefully beside blooming lotus pads. Camera glides over stone arch bridge framing full harvest moon reflected cleanly in dark pond.

### H. Audio
Gentle pond ripple, soft bamboo wind rustle, tranquil guzheng zither notes.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
deflated sagging plastic, harsh blinding floodlight, warped moon, watermark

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

- Inspired by Inspired by Hong Kong & Singapore Mid-Autumn lantern gardens (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# RH-006: The Heritage Palace Courtyard Brass Lantern Dusk Lighting

Category: Restaurant and Hotel Promotions
Subcategory: Heritage & Palace Hotels
Concept ID: RH-006
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Cultural luxury travelers and destination wedding planners aged 26–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At blue-hour dusk in a sandstone palace courtyard (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lights brass lanterns along a calm reflecting pool (`@PRODUCT_REFERENCE`), igniting scalloped arches in warm gold.

## Visual Hook

Warm brass flame touches a floating sandstone lantern—sending golden reflections rippling across a palace courtyard pool at dusk.

## Creative Objective

Showcase regal Indian heritage hospitality and evening ambiance.

## Why This Concept Works

Blue-hour sandstone architecture paired with golden lantern reflections feels timeless.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Courtyard attendant (`@PERSON_REFERENCE`) wearing crisp ivory bandhgala jacket holding a long brass wick lighter
- `@PRODUCT_REFERENCE` (required): Carved sandstone reflecting pool (`@PRODUCT_REFERENCE`) lined with glowing brass diya lanterns
- `@LOCATION_REFERENCE` (required): Grand Rajasthani sandstone heritage hotel courtyard (`@LOCATION_REFERENCE`) with scalloped arches at blue-hour dusk
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from \prompts/character-sheets/\ and \prompts/location/\n- Anchor Scene 2 with \@PREVIOUS_SCENE_LAST_FRAME\ to preserve continuity

## Production Assets Summary

- **Characters Required:** See \prompts/character-sheets/character-sheet.md\n- **Locations Required:** 1 primary location (\@LOCATION_REFERENCE\)
- **Props / Products Required:** \@PRODUCT_REFERENCE\n- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–5s):
Duration: 5 seconds.
0–5s: Smooth 35mm tracking shot as `@PERSON_REFERENCE` bends calmly to ignite a brass lantern beside calm `@PRODUCT_REFERENCE`.

Scene 2 (5–10s):
Duration: 5 seconds.
5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, warm amber lantern light ripples across carved sandstone arches as dusk deepens.

## Main Production Prompt

### A. Video Objective
Showcase regal Indian heritage hospitality and evening ambiance.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Courtyard attendant (`@PERSON_REFERENCE`) wearing crisp ivory bandhgala jacket holding a long brass wick lighter. Carved sandstone reflecting pool (`@PRODUCT_REFERENCE`) lined with glowing brass diya lanterns.

### D. Environment, Physical Geography & Prop Continuity
Grand Rajasthani sandstone heritage hotel courtyard (`@LOCATION_REFERENCE`) with scalloped arches at blue-hour dusk. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm prime gliding smoothly along pool edge, 24fps.

### F. Lighting
Cool 6200K twilight sky balanced by warm 2900K flickering brass flame reflections.

### G. Motion, Physics & Action Timing
0–5s: Smooth 35mm tracking shot as `@PERSON_REFERENCE` bends calmly to ignite a brass lantern beside calm `@PRODUCT_REFERENCE`. 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, warm amber lantern light ripples across carved sandstone arches as dusk deepens.

### H. Audio
Gentle fountain trickle and serene evening palace courtyard hush. No music.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid harsh neon party uplighting, modern plastic chairs, garbled signage, or distorted anatomy.

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 5s / 5s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by 2026 Indian heritage palace hotel dusk lantern Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

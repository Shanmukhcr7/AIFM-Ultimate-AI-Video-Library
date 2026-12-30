# HT-060: Village Outskirts Ancient Banyan Tree Midnight Walk

Category: Horror and Thriller
Subcategory: Indian Folk Horror
Concept ID: HT-060
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Indian horror, Tumbbad & folklore fans
Recommended Platform: Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Honor classic Indian rural folklore atmosphere with tasteful dread.

## Visual Hook

Walking briskly past an ancient village banyan tree at midnight when hanging roots sway against dead-calm air.

## Creative Objective

Teach lantern shadow play weaving through hanging aerial banyan roots.

## Why This Concept Works

Ancient banyan trees at midnight hold deep folkloric fear across India.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A nervous villager gripping a glowing kerosene lantern walking briskly past massive twisting banyan roots.
- `@PRODUCT_REFERENCE` (required): Swaying brass kerosene lantern and hanging aerial banyan roots.
- `@LOCATION_REFERENCE` (required): Misty moonlit outskirts of rural Indian village beside colossal ancient banyan tree.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A nervous villager gripping a glowing kerosene lantern walking briskly past massive twisting banyan roots.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Misty moonlit outskirts of rural Indian village beside colossal ancient banyan tree.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Swaying brass kerosene lantern and hanging aerial banyan roots.)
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
Traveler hurries along dark dusty village path cradling swaying brass lantern past huge banyan trunk.

Scene 2 (7–15s):
Duration: 8 seconds.
Traveler freezes glancing nervously up as hanging aerial roots rustle softly in completely still night.

## Main Production Prompt

### A. Video Objective
Teach lantern shadow play weaving through hanging aerial banyan roots.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A nervous villager gripping a glowing kerosene lantern walking briskly past massive twisting banyan roots.. Swaying brass kerosene lantern and hanging aerial banyan roots..

### D. Environment, Physical Geography & Prop Continuity
Misty moonlit outskirts of rural Indian village beside colossal ancient banyan tree.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 35mm Steadicam follow walking nervously beside traveler holding lantern high.

### F. Lighting
Warm flickering 2200K kerosene lantern contrasted with cold silver moonlight through banyan leaves.

### G. Motion, Physics & Action Timing
Traveler hurries along dark dusty village path cradling swaying brass lantern past huge banyan trunk. Traveler freezes glancing nervously up as hanging aerial roots rustle softly in completely still night.

### H. Audio
Brisk crunching dirt footsteps stopping dead, sudden dry leaf rustle overhead, distant howling dog.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
cartoon ugly chudail monster, distorted trees, extra limbs, watermark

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

- Inspired by Inspired by Indian rural folklore horror shorts on YouTube India (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# FS-087: 22nd-Century Explorer Opening Dusty 2026 Time Capsule

Category: Fantasy and Science Fiction
Subcategory: Time-Capsule Sci-Fi
Concept ID: FS-087
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Sci-fi storytellers & philosophical viewers
Recommended Platform: YouTube, Vimeo
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Connect future sci-fi explorers back to today's human fragility.

## Visual Hook

Breaking a 200-year vacuum seal inside overgrown concrete ruins to hold a quiet relic from our own century.

## Creative Objective

Teach broken vacuum-seal hiss and tender awe inspecting small familiar relic.

## Why This Concept Works

Future explorers discovering ordinary 2020s relics feels poignantly reflective.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A gentle future explorer in sleek dust-covered utility suit kneeling inside sunlit ruins opening a brushed titanium cylinder.
- `@PRODUCT_REFERENCE` (required): Titanium time-capsule cylinder revealing a faded vintage smartphone/polaroid and warm light.
- `@LOCATION_REFERENCE` (required): Overgrown sunlit ruined concrete museum rotunda centuries in future.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A gentle future explorer in sleek dust-covered utility suit kneeling inside sunlit ruins opening a brushed titanium cylinder.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Overgrown sunlit ruined concrete museum rotunda centuries in future.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Titanium time-capsule cylinder revealing a faded vintage smartphone/polaroid and warm light.)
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
Future explorer twists heavy titanium time-capsule lid breaking centuries-old vacuum seal with faint hiss.

Scene 2 (7–15s):
Duration: 8 seconds.
Explorer lifts out a small faded analog polaroid snapshot smiling softly in quiet wonder.

## Main Production Prompt

### A. Video Objective
Teach broken vacuum-seal hiss and tender awe inspecting small familiar relic.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A gentle future explorer in sleek dust-covered utility suit kneeling inside sunlit ruins opening a brushed titanium cylinder.. Titanium time-capsule cylinder revealing a faded vintage smartphone/polaroid and warm light..

### D. Environment, Physical Geography & Prop Continuity
Overgrown sunlit ruined concrete museum rotunda centuries in future.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 50mm push-in over explorer's shoulder opening dusty capsule in sunlit overgrown rotunda.

### F. Lighting
Warm golden sunbeams slicing through vine-covered dome onto dusty titanium cylinder.

### G. Motion, Physics & Action Timing
Future explorer twists heavy titanium time-capsule lid breaking centuries-old vacuum seal with faint hiss. Explorer lifts out a small faded analog polaroid snapshot smiling softly in quiet wonder.

### H. Audio
Crisp ancient vacuum seal *HISS*, soft gentle breeze through ruins, tender warm piano note.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
creepy zombie jump-scare, distorted hands, extra fingers, watermark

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

- Inspired by Inspired by post-century time-capsule short films on Vimeo (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# CS-035: Dawn Flower Market Cyclist Marigold Trail

Category: Cinematic Storytelling
Subcategory: Colorful Slice-of-Life
Concept ID: CS-035
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Global & Indian cinema lovers
Recommended Platform: Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Paint a joyful dawn portrait of beauty arriving before the city wakes up.

## Visual Hook

Vibrant saffron marigolds spilling bright color across a quiet misty blue-hour street.

## Creative Objective

Teach vibrant saffron-on-slate color contrast and smooth tracking motion.

## Why This Concept Works

Bursts of saffron marigolds gliding through cool dawn mist look effortlessly poetic.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A cheerful 24-year-old cyclist in cotton kurta pedaling a vintage bicycle laden with overflowing orange marigold garlands.
- `@PRODUCT_REFERENCE` (required): Woven bamboo baskets overflowing with vibrant saffron marigold & jasmine garlands.
- `@LOCATION_REFERENCE` (required): Misty cobblestone old-city avenue at 5:30 AM before traffic wakes.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A cheerful 24-year-old cyclist in cotton kurta pedaling a vintage bicycle laden with overflowing orange marigold garlands.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Misty cobblestone old-city avenue at 5:30 AM before traffic wakes.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Woven bamboo baskets overflowing with vibrant saffron marigold & jasmine garlands.)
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
Vintage bicycle tires roll smoothly over damp morning cobblestones past shuttered wooden storefronts.

Scene 2 (7–15s):
Duration: 8 seconds.
Two stray marigold petals drift lazily off the overflowing basket into crisp dawn air behind.

## Main Production Prompt

### A. Video Objective
Teach vibrant saffron-on-slate color contrast and smooth tracking motion.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A cheerful 24-year-old cyclist in cotton kurta pedaling a vintage bicycle laden with overflowing orange marigold garlands.. Woven bamboo baskets overflowing with vibrant saffron marigold & jasmine garlands..

### D. Environment, Physical Geography & Prop Continuity
Misty cobblestone old-city avenue at 5:30 AM before traffic wakes.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 35mm gimbal chase pacing beside the vintage bicycle wheels in morning mist.

### F. Lighting
Cool blue-gray pre-dawn street light contrasted sharply with vibrant glowing orange marigolds.

### G. Motion, Physics & Action Timing
Vintage bicycle tires roll smoothly over damp morning cobblestones past shuttered wooden storefronts. Two stray marigold petals drift lazily off the overflowing basket into crisp dawn air behind.

### H. Audio
Soft vintage bicycle bell ring, gentle tire whisper on damp stone, morning temple birdsong.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
cluttered modern car traffic jam, distorted bicycle spokes, extra limbs, watermark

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

- Inspired by Inspired by Indian dawn market cinema reels on Instagram (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

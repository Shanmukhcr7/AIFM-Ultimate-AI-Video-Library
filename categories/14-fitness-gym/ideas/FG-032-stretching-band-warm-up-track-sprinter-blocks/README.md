# FG-032: The Track Sprinter Resistance Band Glute Activation

Category: Fitness and Gym Promotions
Subcategory: Personal Training & Coaching
Concept ID: FG-032
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Runners and field athletes aged 16–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit terracotta running track (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` performs controlled lateral monster-walks using a woven olive resistance band (`@PRODUCT_REFERENCE`).

## Visual Hook

Woven fabric resistance bands prime hip stability along sunlit terracotta track before the first sprint interval.

## Creative Objective

Teach smart warm-up injury prevention for runners.

## Why This Concept Works

Quick practical warm-up clips earn high bookmarks from everyday runners.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Track athlete (`@PERSON_REFERENCE`) wearing fitted black compression shorts stepping laterally
- `@PRODUCT_REFERENCE` (required): Wide woven fabric olive-green resistance loop band (`@PRODUCT_REFERENCE`) positioned neatly above ankles
- `@LOCATION_REFERENCE` (required): Sunlit terracotta outdoor running track (`@LOCATION_REFERENCE`) in crisp morning sun
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Track athlete (`@PERSON_REFERENCE`) wearing fitted black compression shorts stepping laterally)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit terracotta outdoor running track (`@LOCATION_REFERENCE`) in crisp morning sun)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Wide woven fabric olive-green resistance loop band (`@PRODUCT_REFERENCE`) positioned neatly above ankles)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–4s):
Duration: 4 seconds.
0–4s: Tight 50mm low angle showing taut woven olive `@PRODUCT_REFERENCE` above ankles.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` executes controlled lateral steps keeping knees aligned cleanly.

## Main Production Prompt

### A. Video Objective
Teach smart warm-up injury prevention for runners.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Track athlete (`@PERSON_REFERENCE`) wearing fitted black compression shorts stepping laterally. Wide woven fabric olive-green resistance loop band (`@PRODUCT_REFERENCE`) positioned neatly above ankles.

### D. Environment, Physical Geography & Prop Continuity
Sunlit terracotta outdoor running track (`@LOCATION_REFERENCE`) in crisp morning sun. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm prime low at ankle-to-knee height tracking smooth lateral steps, 24fps.

### F. Lighting
Warm 4400K morning sun casting crisp shadows across terracotta track texture.

### G. Motion, Physics & Action Timing
0–4s: Tight 50mm low angle showing taut woven olive `@PRODUCT_REFERENCE` above ankles. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` executes controlled lateral steps keeping knees aligned cleanly.

### H. Audio
Soft rubber shoe shuffle on track surface and calm morning breeze. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid twisted rolling rubber bands snapping painfully, collapsing valgus knees, extra legs, or distorted shoes.

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 4s / 4s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by 2026 runner warm-up woven band Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

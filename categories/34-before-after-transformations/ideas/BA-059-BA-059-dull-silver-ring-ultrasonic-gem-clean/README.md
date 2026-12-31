# BA-059: Cloudy Diamond Ring Ultrasonic Sparkle

Category: Before-and-After Transformations
Subcategory: Cleaning & Detailing
Concept ID: BA-059
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Jewelers, luxury bridal & ASMR creators
Recommended Platform: Instagram Reels / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Luxury jewelry-cleaning reveal ideal for bridal jewelers and ring-care brands.

## Visual Hook

Cloudy everyday buildup vanishes leaving a platinum diamond ring blazing with crisp rainbow fire.

## Creative Objective

Teach dull soapy stone cloudiness clearing cleanly into sharp prismatic diamond sparkle.

## Why This Concept Works

Sparkling diamond-clean reveals earn high saves from bridal and luxury shoppers.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Jeweler's tweezers (@PERSON_REFERENCE) lifting gleaming platinum diamond ring from shimmering water.
- `@PRODUCT_REFERENCE` (required): Dull lotion-clouded solitaire ring emerging blazing with crisp rainbow diamond fire.
- `@LOCATION_REFERENCE` (required): Clean bright jewelry studio bench.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Jeweler's tweezers (@PERSON_REFERENCE) lifting gleaming platinum diamond ring from shimmering water.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean bright jewelry studio bench.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Dull lotion-clouded solitaire ring emerging blazing with crisp rainbow diamond fire.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–5s):
Duration: 5 seconds.
Dull lotion-clouded platinum solitaire ring lowers gently into shimmering ultrasonic bath.

Scene 2 (5–10s):
Duration: 5 seconds.
Tweezers lift ring cleanly into spotlight—diamond blazes sharply with crisp rainbow fire.

## Main Production Prompt

### A. Video Objective
Teach dull soapy stone cloudiness clearing cleanly into sharp prismatic diamond sparkle.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Jeweler's tweezers (@PERSON_REFERENCE) lifting gleaming platinum diamond ring from shimmering water.. Dull lotion-clouded solitaire ring emerging blazing with crisp rainbow diamond fire..

### D. Environment, Physical Geography & Prop Continuity
Clean bright jewelry studio bench.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm macro shallow focus tracking tweezers lifting ring into bright spotlight.

### F. Lighting
Crisp jeweler's pinpoint light sparking vivid rainbow dispersion across clean facets.

### G. Motion, Physics & Action Timing
Dull lotion-clouded platinum solitaire ring lowers gently into shimmering ultrasonic bath. Tweezers lift ring cleanly into spotlight—diamond blazes sharply with crisp rainbow fire.

### H. Audio
Gentle high-frequency ultrasonic water hum ending in bright crystal *TING!* sparkle.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
cheesy giant 2D cartoon star stickers, melted platinum band, extra tweezers, watermark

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

- Inspired by Inspired by jewelry ultrasonic-cleaning Reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

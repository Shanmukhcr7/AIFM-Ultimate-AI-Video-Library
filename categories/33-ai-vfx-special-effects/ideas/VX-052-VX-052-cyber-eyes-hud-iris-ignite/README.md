# VX-052: Macro Eye Iris Cyber HUD Ignition

Category: AI VFX and Special Effects
Subcategory: Sci-Fi & HUD VFX
Concept ID: VX-052
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Sci-fi trailers, AI/tech video intros
Recommended Platform: YouTube Shorts / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

High-gloss cyberpunk/AI trailer opener focusing on razor-sharp micro iris telemetry.

## Visual Hook

An extreme macro human iris opens sharp—and locks alive with sleek glowing cyan HUD rings.

## Creative Objective

Teach delicate concentric HUD ring alignment curved cleanly over real wet cornea.

## Why This Concept Works

Macro cyber-iris ignitions serve as high-impact 10-second sci-fi hooks.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Extreme macro human eye (@PERSON_REFERENCE) opening sharp beneath moody blue light.
- `@PRODUCT_REFERENCE` (required): Sleek glowing cyan geometric reticle rings igniting crisply inside iris.
- `@LOCATION_REFERENCE` (required): Extreme macro shallow-focus dark studio frame.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Extreme macro human eye (@PERSON_REFERENCE) opening sharp beneath moody blue light.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Extreme macro shallow-focus dark studio frame.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek glowing cyan geometric reticle rings igniting crisply inside iris.)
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
Closed eyelid flicks open sharply revealing detailed natural brown/hazel iris texture.

Scene 2 (5–10s):
Duration: 5 seconds.
Pupil contracts slightly as sleek concentric cyan HUD rings spin and lock neatly inside cornea.

## Main Production Prompt

### A. Video Objective
Teach delicate concentric HUD ring alignment curved cleanly over real wet cornea.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Extreme macro human eye (@PERSON_REFERENCE) opening sharp beneath moody blue light.. Sleek glowing cyan geometric reticle rings igniting crisply inside iris..

### D. Environment, Physical Geography & Prop Continuity
Extreme macro shallow-focus dark studio frame.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm extreme macro lens pushing smoothly onto glistening wet eyelash and iris.

### F. Lighting
Cool moody studio rim light balanced by crisp glowing cyan iris telemetry.

### G. Motion, Physics & Action Timing
Closed eyelid flicks open sharply revealing detailed natural brown/hazel iris texture. Pupil contracts slightly as sleek concentric cyan HUD rings spin and lock neatly inside cornea.

### H. Audio
Crisp futuristic optic *ZING-LOCK!* focus click, deep low sci-fi hum.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
creepy bloody zombie eyeball, garbled gibberish text covering face, extra eyelids, watermark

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

- Inspired by Inspired by Ghost-in-the-Shell macro iris VFX intros (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

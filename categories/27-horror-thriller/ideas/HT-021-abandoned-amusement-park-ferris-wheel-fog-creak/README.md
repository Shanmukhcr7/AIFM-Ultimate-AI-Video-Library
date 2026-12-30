# HT-021: Abandoned Misty Ferris Wheel Moving Slowly Alone

Category: Horror and Thriller
Subcategory: Post-Apocalyptic / Eerie Mood
Concept ID: HT-021
Duration: 10 seconds
Difficulty: Beginner
Format: Text-to-Video
Target Audience: Urban exploration & horror fans
Recommended Platform: TikTok, Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Capture haunting abandoned fairground dread cleanly.

## Visual Hook

Rusted empty carnival gondolas swaying gently in thick fog with zero wind anywhere on the ground.

## Creative Objective

Teach eerie rusted steel geometry emerging out of thick motionless gray fog.

## Why This Concept Works

Abandoned rusted Ferris wheels carry immediate Pripyat-style dread.

## Required References

- `@PRODUCT_REFERENCE` (required): Rusted skeletal yellow-and-white Ferris wheel swaying faintly in cold fog.
- `@LOCATION_REFERENCE` (required): Overgrown abandoned Soviet/rural carnival fairground veiled in thick gray morning mist.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Overgrown abandoned Soviet/rural carnival fairground veiled in thick gray morning mist.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Rusted skeletal yellow-and-white Ferris wheel swaying faintly in cold fog.)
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
Tall weeds crack through wet fairground concrete beneath towering foggy steel spokes.

Scene 2 (5–10s):
Duration: 5 seconds.
Empty rusted yellow gondola rocks subtly high overhead creaking slowly into misty stillness.

## Main Production Prompt

### A. Video Objective
Teach eerie rusted steel geometry emerging out of thick motionless gray fog.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Rusted skeletal yellow-and-white Ferris wheel swaying faintly in cold fog..

### D. Environment, Physical Geography & Prop Continuity
Overgrown abandoned Soviet/rural carnival fairground veiled in thick gray morning mist.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 24mm low-angle push-in across cracked overgrown asphalt toward towering misty wheel.

### F. Lighting
Flat cold desaturated overcast fog dimming faded yellow rusted paint.

### G. Motion, Physics & Action Timing
Tall weeds crack through wet fairground concrete beneath towering foggy steel spokes. Empty rusted yellow gondola rocks subtly high overhead creaking slowly into misty stillness.

### H. Audio
Eerie slow metallic *CREEEAK* high in fog, distant lonely crow caw, dead stillness.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
killer clowns jumping out, bright sunny carnival lights, distorted spokes, watermark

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

- Inspired by Inspired by Pripyat urbex eerie-mood reels on TikTok (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# AC-091: Personalized 16-Bit Pixel Room Loop

Category: AI Animation and Cartoon Videos
Subcategory: Personalized Animation
Concept ID: AC-091
Duration: 15 seconds
Difficulty: Advanced
Format: Reference-to-Video
Target Audience: Twitch/YouTube streamers, gaming creators, AIFM students
Recommended Platform: TikTok / YouTube
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Personalized 16-bit pixel-art streamer BRB/intro loop matching @PERSON_REFERENCE traits.

## Visual Hook

A custom 16-bit pixel-art @PERSON_REFERENCE boots up the stream inside a cozy neon bedroom.

## Creative Objective

Teach crisp 16-bit pixel likeness cues (hair silhouette, glasses, outfit) in steady loop.

## Why This Concept Works

Every gaming creator wants a custom animated pixel-art room loop.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Charming 16-bit pixel-art avatar modeled directly on @PERSON_REFERENCE hairstyle, glasses, and hoodie.
- `@PRODUCT_REFERENCE` (required): Glowing pixel dual-monitor gaming rig and pixel cat (@PRODUCT_REFERENCE).
- `@LOCATION_REFERENCE` (required): Cozy midnight 16-bit pixel-art bedroom studio (@LOCATION_REFERENCE) with rainy window.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Charming 16-bit pixel-art avatar modeled directly on @PERSON_REFERENCE hairstyle, glasses, and hoodie.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Cozy midnight 16-bit pixel-art bedroom studio (@LOCATION_REFERENCE) with rainy window.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Glowing pixel dual-monitor gaming rig and pixel cat (@PRODUCT_REFERENCE).)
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
Pixel @PERSON_REFERENCE sits sipping pixel coffee while pixel rain falls outside window.

Scene 2 (7–15s):
Duration: 8 seconds.
Turns cheerfully toward screen, puts headset on, and waves over @VOICE_REFERENCE stream intro.

## Main Production Prompt

### A. Video Objective
Teach crisp 16-bit pixel likeness cues (hair silhouette, glasses, outfit) in steady loop.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Charming 16-bit pixel-art avatar modeled directly on @PERSON_REFERENCE hairstyle, glasses, and hoodie.. Glowing pixel dual-monitor gaming rig and pixel cat (@PRODUCT_REFERENCE)..

### D. Environment, Physical Geography & Prop Continuity
Cozy midnight 16-bit pixel-art bedroom studio (@LOCATION_REFERENCE) with rainy window.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Locked 16-bit pixel room cutaway preserving crisp grid alignment.

### F. Lighting
Warm pixel desk lamp balanced by glowing cyan monitor and neon window.

### G. Motion, Physics & Action Timing
Pixel @PERSON_REFERENCE sits sipping pixel coffee while pixel rain falls outside window. Turns cheerfully toward screen, puts headset on, and waves over @VOICE_REFERENCE stream intro.

### H. Audio
Warm lo-fi 16-bit chiptune beat, crisp headset click, friendly @VOICE_REFERENCE greeting.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
blurry non-pixel oil smoothing, random generic avatar ignoring @PERSON_REFERENCE, watermark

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

- Inspired by AIFM personalized pixel-streamer workflow (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# FL-035: Desert Gnawa Musicians Under Starry Lantern Tent

Category: Festival and Cultural Celebrations
Subcategory: Dance & Music Parades
Concept ID: FL-035
Duration: 15 seconds
Difficulty: Intermediate
Format: Text-to-Video
Target Audience: World music filmmakers, cultural travel creators
Recommended Platform: YouTube Shorts / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Atmospheric evening world-music portrait.

## Visual Hook

Hypnotic iron castanets and deep three-string guembri bass echo under starry Sahara canvas.

## Creative Objective

Capture metallic castanet glint and deep firelit desert shadows.

## Why This Concept Works

Polyrhythmic acoustic trance music creates deep viewer immersion.

## Required References

- `@PRODUCT_REFERENCE` (required): Iron qraqeb double-castanets and warm leather-skinned guembri lute around fire.
- `@LOCATION_REFERENCE` (required): Woven Berber desert tent glowing softly beneath Sahara stars.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Woven Berber desert tent glowing softly beneath Sahara stars.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Iron qraqeb double-castanets and warm leather-skinned guembri lute around fire.)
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
Skilled hands clap gleaming iron qraqeb castanets swiftly in hypnotic polyrhythmic groove.

Scene 2 (7–15s):
Duration: 8 seconds.
Camera glides to low wooden guembri lute player smiling softly beside glowing brazier.

## Main Production Prompt

### A. Video Objective
Capture metallic castanet glint and deep firelit desert shadows.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Iron qraqeb double-castanets and warm leather-skinned guembri lute around fire..

### D. Environment, Physical Geography & Prop Continuity
Woven Berber desert tent glowing softly beneath Sahara stars.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm slow firelit orbit moving smoothly past gleaming iron qraqeb castanets.

### F. Lighting
Warm crackling cedar campfire light against deep indigo Sahara night sky.

### G. Motion, Physics & Action Timing
Skilled hands clap gleaming iron qraqeb castanets swiftly in hypnotic polyrhythmic groove. Camera glides to low wooden guembri lute player smiling softly beside glowing brazier.

### H. Audio
Crisp metallic *CLACK-CHING* of qraqeb, deep warm plucked guembri bass, desert breeze.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
modern stage speakers, harsh strobe flash, warped instruments, watermark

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

- Inspired by Inspired by Essaouira & Merzouga Gnawa music films (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

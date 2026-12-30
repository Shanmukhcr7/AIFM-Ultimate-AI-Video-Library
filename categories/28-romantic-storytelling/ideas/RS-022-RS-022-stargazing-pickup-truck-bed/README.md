# RS-022: Stargazing Pickup Truck Bed

Category: Romantic Storytelling
Subcategory: Outdoor Cinematics
Concept ID: RS-022
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Country/indie romance creators, travel storytellers
Recommended Platform: YouTube Shorts / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Lying side by side on blankets in a pickup truck bed, fingers lace together beneath a shooting star trail.

## Visual Hook

Camera cranes up from warm tailgate blankets into an endless sparkling night sky.

## Creative Objective

Teach balanced low-light lantern skin warmth beneath crisp starry night sky.

## Why This Concept Works

Truck-bed stargazing blends wide-open freedom with cozy sheltered intimacy.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Couple lying side-by-side on quilted blankets (@PERSON_REFERENCE) pointing upward toward night sky.
- `@PRODUCT_REFERENCE` (required): Warm string lanterns draped around tailgate and thermos of hot cocoa.
- `@LOCATION_REFERENCE` (required): Vintage pickup truck parked on a quiet ridge beneath deep Milky Way desert stars.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Couple lying side-by-side on quilted blankets (@PERSON_REFERENCE) pointing upward toward night sky.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Vintage pickup truck parked on a quiet ridge beneath deep Milky Way desert stars.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Warm string lanterns draped around tailgate and thermos of hot cocoa.)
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
Couple lies shoulder-to-shoulder on thick woven blankets pointing softly at constellations.

Scene 2 (7–15s):
Duration: 8 seconds.
Hands clasp warmly on the quilt as camera tilts up past glowing tailgate lanterns to a bright meteor streak.

## Main Production Prompt

### A. Video Objective
Teach balanced low-light lantern skin warmth beneath crisp starry night sky.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Couple lying side-by-side on quilted blankets (@PERSON_REFERENCE) pointing upward toward night sky.. Warm string lanterns draped around tailgate and thermos of hot cocoa..

### D. Environment, Physical Geography & Prop Continuity
Vintage pickup truck parked on a quiet ridge beneath deep Milky Way desert stars.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm slow vertical crane-tilt rising from side-by-side faces toward vast starfield.

### F. Lighting
Warm 2400K tailgate lantern glow illuminating faces against deep indigo starry sky.

### G. Motion, Physics & Action Timing
Couple lies shoulder-to-shoulder on thick woven blankets pointing softly at constellations. Hands clasp warmly on the quilt as camera tilts up past glowing tailgate lanterns to a bright meteor streak.

### H. Audio
Gentle desert crickets, soft blanket rustle, quiet whispered awe.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
cartoon fake giant stars, completely black unreadable faces, harsh flash glare, watermark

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

- Inspired by Inspired by desert stargazing couple reels on TikTok (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# TT-100: The Dawn Window-Seat Cloud Sea & Golden Wingtip Horizon

Category: Travel and Tourism Cinematics
Subcategory: Iconic Bucket-List Horizons
Concept ID: TT-100
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Global travelers and aviation dreamers aged 18–65
Recommended Platform: Instagram Reels / TikTok (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Looking calmly through an aircraft cabin window at 38,000 feet (`@PRODUCT_REFERENCE`), golden sunrise ignites an endless cotton cloud sea (`@LOCATION_REFERENCE`) beneath deep indigo sky.

## Visual Hook

Thirty-eight thousand feet above the world, golden sunrise ignites an endless cotton cloud sea past a sleek swept wingtip.

## Creative Objective

Close the travel collection with the universal feeling of departure and horizon wonder.

## Why This Concept Works

Golden sunrise window-seat views above cloud seas connect instantly with every traveler.

## Required References

- `@PRODUCT_REFERENCE` (required): Clean curved aircraft cabin window (`@PRODUCT_REFERENCE`) framing a sleek swept wingtip slicing above an endless cotton cloud sea
- `@LOCATION_REFERENCE` (required): High-altitude 38,000-foot golden sunrise horizon (`@LOCATION_REFERENCE`) glowing amber and deep indigo
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — High-altitude 38,000-foot golden sunrise horizon (`@LOCATION_REFERENCE`) glowing amber and deep indigo)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clean curved aircraft cabin window (`@PRODUCT_REFERENCE`) framing a sleek swept wingtip slicing above an endless cotton cloud sea)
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
0–4s: Smooth 35mm window-seat view framing sleek wingtip against soft pink-amber dawn clouds.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, warm golden sun crest illuminates endless undulating cotton cloud deck below.

## Main Production Prompt

### A. Video Objective
Close the travel collection with the universal feeling of departure and horizon wonder.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Clean curved aircraft cabin window (`@PRODUCT_REFERENCE`) framing a sleek swept wingtip slicing above an endless cotton cloud sea.

### D. Environment, Physical Geography & Prop Continuity
High-altitude 38,000-foot golden sunrise horizon (`@LOCATION_REFERENCE`) glowing amber and deep indigo. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm prime locked softly inside cabin window frame looking out over wing, 24fps.

### F. Lighting
Warm 3600K golden horizon sunrise contrasting deep 6800K high-altitude indigo sky.

### G. Motion, Physics & Action Timing
0–4s: Smooth 35mm window-seat view framing sleek wingtip against soft pink-amber dawn clouds. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, warm golden sun crest illuminates endless undulating cotton cloud deck below.

### H. Audio
Soft hushed high-altitude cabin air whisper. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid scratched dirty cloudy plastic window, messy food tray clutter, garbled airline logos, or flickering wing.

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

- Inspired by 2026 dawn aircraft window-seat cloud sea Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

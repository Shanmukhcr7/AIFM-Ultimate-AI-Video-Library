# TT-005: The Icelandic Black-Sand Shore Basalt Columns & Atlantic Foam

Category: Travel and Tourism Cinematics
Subcategory: Nordic & Wild Coasts
Concept ID: TT-005
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Nature explorers and adventure filmmakers aged 22–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Along a moody North Atlantic black-sand coast (`@LOCATION_REFERENCE`), white ocean surf glides smoothly across wet obsidian sand beside hexagonal basalt columns (`@PRODUCT_REFERENCE`).

## Visual Hook

White Atlantic foam washes smoothly across mirror-wet volcanic black sand—contrasting towering hexagonal basalt columns.

## Creative Objective

Showcase stark monochrome geological power and raw coastal beauty.

## Why This Concept Works

White foam surging across mirror-wet black sand delivers instant graphic contrast.

## Required References

- `@PRODUCT_REFERENCE` (required): Hexagonal volcanic black basalt sea-stack columns (`@PRODUCT_REFERENCE`) towering beside glistening wet obsidian sand
- `@LOCATION_REFERENCE` (required): Moody North Atlantic black-sand shoreline (`@LOCATION_REFERENCE`) swept by crisp white rolling surf
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Moody North Atlantic black-sand shoreline (`@LOCATION_REFERENCE`) swept by crisp white rolling surf)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hexagonal volcanic black basalt sea-stack columns (`@PRODUCT_REFERENCE`) towering beside glistening wet obsidian sand)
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
0–5s: Smooth 24mm low glide as crisp white Atlantic surf sheets cleanly across wet black sand.

Scene 2 (5–10s):
Duration: 5 seconds.
5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, water recedes into mirror reflection beneath hexagonal `@PRODUCT_REFERENCE`.

## Main Production Prompt

### A. Video Objective
Showcase stark monochrome geological power and raw coastal beauty.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Hexagonal volcanic black basalt sea-stack columns (`@PRODUCT_REFERENCE`) towering beside glistening wet obsidian sand.

### D. Environment, Physical Geography & Prop Continuity
Moody North Atlantic black-sand shoreline (`@LOCATION_REFERENCE`) swept by crisp white rolling surf. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm wide gimbal gliding slowly parallel to receding white surf over black sand, 24fps.

### F. Lighting
Moody overcast 5800K Nordic daylight gleaming softly off wet basalt and obsidian sand.

### G. Motion, Physics & Action Timing
0–5s: Smooth 24mm low glide as crisp white Atlantic surf sheets cleanly across wet black sand. 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, water recedes into mirror reflection beneath hexagonal `@PRODUCT_REFERENCE`.

### H. Audio
Deep rhythmic Atlantic surf roar and delicate pebble fizz across black sand. No music.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid bright tropical turquoise palm trees, sunny crowded tourists, plastic trash, or flickering surf.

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

- Inspired by 2026 Iceland Reynisfjara black-sand basalt Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

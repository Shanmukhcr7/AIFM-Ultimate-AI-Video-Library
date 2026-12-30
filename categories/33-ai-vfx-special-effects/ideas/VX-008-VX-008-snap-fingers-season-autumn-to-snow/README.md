# VX-008: Finger Snap Instant Winter Snow

Category: AI VFX and Special Effects
Subcategory: Weather & Elemental VFX
Concept ID: VX-008
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Fashion/lifestyle transition creators, VFX editors
Recommended Platform: Instagram Reels / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Seamless elemental shockwave transition replacing simple jump-cut outfit swaps with real VFX.

## Visual Hook

One crisp finger snap sends a fast white frost wave freezing an entire golden park into winter.

## Creative Objective

Teach fast radial frost-crystallization wave sweeping cleanly across ground and trees.

## Why This Concept Works

Elemental season-snap shockwaves outperform basic hard-cut transitions.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Stylish creator in autumn sweater (@PERSON_REFERENCE) snapping fingers crisply on park path.
- `@PRODUCT_REFERENCE` (required): Shockwave of frost racing instantly across golden maple leaves turning whole park snowy white.
- `@LOCATION_REFERENCE` (required): Tree-lined park avenue shifting seamlessly from golden autumn to snowy winter.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Stylish creator in autumn sweater (@PERSON_REFERENCE) snapping fingers crisply on park path.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Tree-lined park avenue shifting seamlessly from golden autumn to snowy winter.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Shockwave of frost racing instantly across golden maple leaves turning whole park snowy white.)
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
Creator walks cheerfully down golden leaf-strewn park path raising hand calmly.

Scene 2 (5–10s):
Duration: 5 seconds.
*SNAP!* Radial icy frost wave races outward turning leaves snowy white and sweater into cozy parka.

## Main Production Prompt

### A. Video Objective
Teach fast radial frost-crystallization wave sweeping cleanly across ground and trees.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Stylish creator in autumn sweater (@PERSON_REFERENCE) snapping fingers crisply on park path.. Shockwave of frost racing instantly across golden maple leaves turning whole park snowy white..

### D. Environment, Physical Geography & Prop Continuity
Tree-lined park avenue shifting seamlessly from golden autumn to snowy winter.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm steady front-tracking push locking onto smiling subject during frost wave.

### F. Lighting
Warm golden autumn sun shifting instantaneously into crisp cool silver winter snow light.

### G. Motion, Physics & Action Timing
Creator walks cheerfully down golden leaf-strewn park path raising hand calmly. *SNAP!* Radial icy frost wave races outward turning leaves snowy white and sweater into cozy parka.

### H. Audio
Crisp finger *SNAP!*, icy crystalline freeze *WHOOSH* sweeping outward, quiet winter wind.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
jarring lazy jump cut without frost wave, frozen statue person, muddy gray snow, watermark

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

- Inspired by Inspired by frost-shockwave Reels transitions (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

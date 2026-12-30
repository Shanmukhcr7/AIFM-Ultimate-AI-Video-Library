# RS-014: Mountain Cabin Fireplace Blanket

Category: Romantic Storytelling
Subcategory: Cozy Winter Romance
Concept ID: RS-014
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Winter travel creators, lifestyle brands, couple vloggers
Recommended Platform: Instagram Reels / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Wrapped in one shared wool blanket beside a crackling hearth, a couple watches snow drift past cabin pines.

## Visual Hook

Amber firelight flickers warmly on two faces while blue snow falls quietly outside frosted glass.

## Creative Objective

Teach warm hearth-flicker lighting contrasted cleanly against cool blue window snowfall.

## Why This Concept Works

Firelight-and-snow dichotomy is a top winter cozy-romance visual anchor.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Couple wrapped together under one thick plaid wool blanket (@PERSON_REFERENCE) in wool socks.
- `@PRODUCT_REFERENCE` (required): Hand-knitted wool blanket and crackling birch logs in stone hearth.
- `@LOCATION_REFERENCE` (required): Timber A-frame mountain cabin interior with frosted window revealing falling snow outside.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Couple wrapped together under one thick plaid wool blanket (@PERSON_REFERENCE) in wool socks.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Timber A-frame mountain cabin interior with frosted window revealing falling snow outside.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-knitted wool blanket and crackling birch logs in stone hearth.)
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
Crackling golden sparks rise in a stone fireplace beside heavy wool socks on a woven rug.

Scene 2 (7–15s):
Duration: 8 seconds.
Camera slides up to reveal the couple huddled under one plaid blanket leaning heads together watching snow fall.

## Main Production Prompt

### A. Video Objective
Teach warm hearth-flicker lighting contrasted cleanly against cool blue window snowfall.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Couple wrapped together under one thick plaid wool blanket (@PERSON_REFERENCE) in wool socks.. Hand-knitted wool blanket and crackling birch logs in stone hearth..

### D. Environment, Physical Geography & Prop Continuity
Timber A-frame mountain cabin interior with frosted window revealing falling snow outside.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm gentle low-angle slider drift across cabin rug toward hearth and window.

### F. Lighting
Flickering 2000K orange fireplace key light balanced by cool 6500K snowy blue window fill.

### G. Motion, Physics & Action Timing
Crackling golden sparks rise in a stone fireplace beside heavy wool socks on a woven rug. Camera slides up to reveal the couple huddled under one plaid blanket leaning heads together watching snow fall.

### H. Audio
Warm hearth wood crackle, soft distant winter wind against glass pane.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
melted limbs inside shared blanket, unnatural strobe fire brightness, static snow dots, watermark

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

- Inspired by Inspired by winter A-frame cabin couple reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

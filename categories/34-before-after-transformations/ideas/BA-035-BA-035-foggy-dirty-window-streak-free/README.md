# BA-035: Grimy Attic Window To Crisp Mountain View

Category: Before-and-After Transformations
Subcategory: Cleaning & Detailing
Concept ID: BA-035
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Cleaning ASMR creators, cozy cabin restorers
Recommended Platform: TikTok / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Double-payoff window squeegee reveal: satisfying cleaning + hidden scenic landscape surprise.

## Visual Hook

One downward squeegee pull wipes years of attic grime straight into a crisp mountain panorama.

## Creative Objective

Teach razor-clean squeegee wipe line transitioning instantly from opaque dust to sharp view.

## Why This Concept Works

Scenic window-wipe reveals combine cleaning ASMR with travel awe.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Hand (@PERSON_REFERENCE) guiding wide rubber window squeegee cleanly downward across grimy glass.
- `@PRODUCT_REFERENCE` (required): Thick dusty soap grime wiping cleanly away unveiling breathtaking sunlit alpine peaks.
- `@LOCATION_REFERENCE` (required): Timber mountain cabin window frame.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (@PERSON_REFERENCE) guiding wide rubber window squeegee cleanly downward across grimy glass.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Timber mountain cabin window frame.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Thick dusty soap grime wiping cleanly away unveiling breathtaking sunlit alpine peaks.)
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
Thick milky dust and soapy foam obscure wooden-framed cabin window completely.

Scene 2 (5–10s):
Duration: 5 seconds.
Rubber squeegee glides cleanly top-to-bottom unveiling dazzling snow-capped alpine peaks outside.

## Main Production Prompt

### A. Video Objective
Teach razor-clean squeegee wipe line transitioning instantly from opaque dust to sharp view.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Hand (@PERSON_REFERENCE) guiding wide rubber window squeegee cleanly downward across grimy glass.. Thick dusty soap grime wiping cleanly away unveiling breathtaking sunlit alpine peaks..

### D. Environment, Physical Geography & Prop Continuity
Timber mountain cabin window frame.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm steady indoor window angle tracking downward squeegee blade cleanly.

### F. Lighting
Dim dusty indoor pane brightening dramatically as crisp alpine sun pours through clear glass.

### G. Motion, Physics & Action Timing
Thick milky dust and soapy foam obscure wooden-framed cabin window completely. Rubber squeegee glides cleanly top-to-bottom unveiling dazzling snow-capped alpine peaks outside.

### H. Audio
Crisp squeaky rubber squeegee *SHHHK!* down glass, sudden bright mountain wind chime.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
streaky smeared glass, crooked melting mountain peaks, extra hands, watermark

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

- Inspired by Inspired by scenic window-squeegee reveal TikToks (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# RS-065: Anniversary Polaroid Wall Add

Category: Romantic Storytelling
Subcategory: Milestone Keepsakes
Concept ID: RS-065
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Anniversary storytellers, memory-keeping creators
Recommended Platform: Instagram Reels / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Adding this year's fresh instant photo onto a growing fairy-lit memory wall together.

## Visual Hook

Tiny wooden clothespin snaps one fresh instant print onto a wall full of shared years.

## Creative Objective

Teach clean wall-grid continuity and warm intimate milestone storytelling.

## Why This Concept Works

Visual timelines of shared memories celebrate enduring love tangibly.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Couple standing before a warm fairy-lit bedroom wall (@PERSON_REFERENCE) clipping one fresh instant print.
- `@PRODUCT_REFERENCE` (required): Jute twine grid strung with mini wooden clothespins and dozens of instant photos.
- `@LOCATION_REFERENCE` (required): Cozy sunlit bedroom wall glowing with warm fairy lights.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Couple standing before a warm fairy-lit bedroom wall (@PERSON_REFERENCE) clipping one fresh instant print.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Cozy sunlit bedroom wall glowing with warm fairy lights.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Jute twine grid strung with mini wooden clothespins and dozens of instant photos.)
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
Twine lines hung with instant prints shimmer gently under warm fairy lights.

Scene 2 (7–15s):
Duration: 8 seconds.
Their hands clip the newest smiling print in place; he kisses her temple as they admire the wall.

## Main Production Prompt

### A. Video Objective
Teach clean wall-grid continuity and warm intimate milestone storytelling.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Couple standing before a warm fairy-lit bedroom wall (@PERSON_REFERENCE) clipping one fresh instant print.. Jute twine grid strung with mini wooden clothespins and dozens of instant photos..

### D. Environment, Physical Geography & Prop Continuity
Cozy sunlit bedroom wall glowing with warm fairy lights.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm slow push-in from wide photo-filled wall toward hands clipping the newest print.

### F. Lighting
Warm 2500K fairy-light twinkle mixed with soft afternoon window fill.

### G. Motion, Physics & Action Timing
Twine lines hung with instant prints shimmer gently under warm fairy lights. Their hands clip the newest smiling print in place; he kisses her temple as they admire the wall.

### H. Audio
Soft wooden clothespin snap, gentle bedroom ambiance, affectionate sigh.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
nightmare distorted mini faces in wall photos, floating twine, extra hands, watermark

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

- Inspired by Inspired by anniversary memory-wall reels on Instagram (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

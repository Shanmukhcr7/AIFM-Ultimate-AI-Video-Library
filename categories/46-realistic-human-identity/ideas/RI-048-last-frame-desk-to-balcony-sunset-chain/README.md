# RI-048: Chaining Indoor Desk To Sunset Balcony via Last Frame

Category: Realistic AI Human Identity Videos
Subcategory: Scene-to-Scene Frame Continuity
Concept ID: RI-048
Duration: 20 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: AIFM students building 20-second personal stories
Recommended Platform: Instagram Reels / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Two-scene 20-second personal narrative arc.

## Visual Hook

Chain Scene 1's @PREVIOUS_SCENE_LAST_FRAME straight into golden-hour balcony payoff.

## Creative Objective

Preserve identical @PERSON_REFERENCE face and @OUTFIT_REFERENCE across indoor-to-sunset cut.

## Why This Concept Works

Seamless 20-second two-scene arcs elevate student reels into mini-films.

## Required References

- `@PERSON_REFERENCE` (optional/talent): @PERSON_REFERENCE standing up from desk then stepping onto sunset @LOCATION_REFERENCE balcony.
- `@PRODUCT_REFERENCE` (required): Consistent @OUTFIT_REFERENCE linen shirt and coffee mug across two chained scenes.
- `@LOCATION_REFERENCE` (required): Warm studio desk chaining cleanly to golden @LOCATION_REFERENCE balcony.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — @PERSON_REFERENCE standing up from desk then stepping onto sunset @LOCATION_REFERENCE balcony.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm studio desk chaining cleanly to golden @LOCATION_REFERENCE balcony.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Consistent @OUTFIT_REFERENCE linen shirt and coffee mug across two chained scenes.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–10s, Scene 2: 10–20s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–10s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (10–20s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–10s):
Duration: 10 seconds.
@PERSON_REFERENCE picks up ceramic mug from desk turning toward balcony glass door.

Scene 2 (10–20s):
Duration: 10 seconds.
From @PREVIOUS_SCENE_LAST_FRAME, steps out smiling into warm sunset breeze.

## Main Production Prompt

### A. Video Objective
Preserve identical @PERSON_REFERENCE face and @OUTFIT_REFERENCE across indoor-to-sunset cut.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
@PERSON_REFERENCE standing up from desk then stepping onto sunset @LOCATION_REFERENCE balcony.. Consistent @OUTFIT_REFERENCE linen shirt and coffee mug across two chained scenes..

### D. Environment, Physical Geography & Prop Continuity
Warm studio desk chaining cleanly to golden @LOCATION_REFERENCE balcony.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm indoor push-in chaining cleanly into 35mm warm sunset balcony orbit.

### F. Lighting
Soft afternoon indoor light transitioning to rich golden sunset balcony rim.

### G. Motion, Physics & Action Timing
@PERSON_REFERENCE picks up ceramic mug from desk turning toward balcony glass door. From @PREVIOUS_SCENE_LAST_FRAME, steps out smiling into warm sunset breeze.

### H. Audio
@VOICE_REFERENCE continuous calm reflective narration across both scenes.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
mismatched shirt color, morphing face, extra limbs, watermark

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 10s / 10s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Inspired by AIFM 20-second @PREVIOUS_SCENE_LAST_FRAME tutorials (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# RS-095: Personalized Lantern Boat Lake Drift

Category: Romantic Storytelling
Subcategory: Personalized Romance
Concept ID: RS-095
Duration: 15 seconds
Difficulty: Advanced
Format: Reference-to-Video
Target Audience: Milestone gift creators, AIFM students
Recommended Platform: YouTube Shorts / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Personalized twilight boat scene placing @PERSON_REFERENCE releasing a floating candle across Udaipur-style palace waters.

## Visual Hook

Warm palace lights shimmer across dark lake water as @PERSON_REFERENCE releases a glowing lotus candle.

## Creative Objective

Teach water-surface flame reflection accuracy while preserving @PERSON_REFERENCE facial likeness.

## Why This Concept Works

Heritage palace-lake boat scenes offer regal Indian romantic splendor.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Creator likeness (@PERSON_REFERENCE) seated inside gentle wooden boat trailing a floating lotus candle.
- `@PRODUCT_REFERENCE` (required): Glowing floating paper lotus lantern (@PRODUCT_REFERENCE) drifting smoothly on dark lake.
- `@LOCATION_REFERENCE` (required): Tranquil Udaipur-style palace lake at twilight (@LOCATION_REFERENCE) with warm palace reflections.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator likeness (@PERSON_REFERENCE) seated inside gentle wooden boat trailing a floating lotus candle.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Tranquil Udaipur-style palace lake at twilight (@LOCATION_REFERENCE) with warm palace reflections.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Glowing floating paper lotus lantern (@PRODUCT_REFERENCE) drifting smoothly on dark lake.)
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
@PERSON_REFERENCE gently sets a glowing paper lotus candle onto calm dark lake ripples.

Scene 2 (7–15s):
Duration: 8 seconds.
Candle drifts past shimmering palace lights while @PERSON_REFERENCE smiles softly looking back into lens.

## Main Production Prompt

### A. Video Objective
Teach water-surface flame reflection accuracy while preserving @PERSON_REFERENCE facial likeness.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Creator likeness (@PERSON_REFERENCE) seated inside gentle wooden boat trailing a floating lotus candle.. Glowing floating paper lotus lantern (@PRODUCT_REFERENCE) drifting smoothly on dark lake..

### D. Environment, Physical Geography & Prop Continuity
Tranquil Udaipur-style palace lake at twilight (@LOCATION_REFERENCE) with warm palace reflections.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm low boat-side glide rising smoothly from floating candle to @PERSON_REFERENCE smiling.

### F. Lighting
Warm golden floating candle and palace reflection glow against deep indigo dusk.

### G. Motion, Physics & Action Timing
@PERSON_REFERENCE gently sets a glowing paper lotus candle onto calm dark lake ripples. Candle drifts past shimmering palace lights while @PERSON_REFERENCE smiles softly looking back into lens.

### H. Audio
Quiet wooden hull water lap, distant soft flute note, warm @VOICE_REFERENCE message.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
sinking burning flower blob, identity shift on @PERSON_REFERENCE, crooked palace arches, watermark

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

- Inspired by AIFM personalized Indian heritage romance workflow (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

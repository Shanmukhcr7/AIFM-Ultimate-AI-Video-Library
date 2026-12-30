# EH-071: Four-Generation Moment Great-Grandmother Touch

Category: Emotional and Heart-Touching Stories
Subcategory: Four Generations
Concept ID: EH-071
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Families worldwide
Recommended Platform: TikTok, Instagram Reels, Facebook
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Celebrate miraculous generational continuity in one tender living-room frame.

## Visual Hook

Ninety-two years meeting two weeks old — gentle wrinkled hands cradling brand-new life.

## Creative Objective

Teach delicate contrast between aged wrinkled hands and tiny newborn fingers.

## Why This Concept Works

Four-generation meeting clips consistently generate millions of warm shares.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A frail radiant 92-year-old great-grandmother in armchair cradling a peaceful swaddled newborn gently.
- `@PRODUCT_REFERENCE` (required): Soft white knitted baby blanket.
- `@LOCATION_REFERENCE` (required): Warm sunlit family living room sofa.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A frail radiant 92-year-old great-grandmother in armchair cradling a peaceful swaddled newborn gently.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit family living room sofa.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Soft white knitted baby blanket.)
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
Young mother places swaddled newborn carefully into great-grandmother's waiting arms.

Scene 2 (7–15s):
Duration: 8 seconds.
Great-grandmother whispers softly with radiant joy as tiny baby hand curls around her wrinkled thumb.

## Main Production Prompt

### A. Video Objective
Teach delicate contrast between aged wrinkled hands and tiny newborn fingers.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A frail radiant 92-year-old great-grandmother in armchair cradling a peaceful swaddled newborn gently.. Soft white knitted baby blanket..

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit family living room sofa.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 65mm push-in on great-grandmother's gentle hands and radiant tear-bright smile.

### F. Lighting
Soft warm afternoon living room window sunlight.

### G. Motion, Physics & Action Timing
Young mother places swaddled newborn carefully into great-grandmother's waiting arms. Great-grandmother whispers softly with radiant joy as tiny baby hand curls around her wrinkled thumb.

### H. Audio
Gentle hushed family 'Aww', soft quiet baby coo, warm room stillness.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
dropping baby, distorted baby anatomy, uncanny elderly face, watermark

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

- Inspired by Inspired by viral four-generation family reels on TikTok & Facebook (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

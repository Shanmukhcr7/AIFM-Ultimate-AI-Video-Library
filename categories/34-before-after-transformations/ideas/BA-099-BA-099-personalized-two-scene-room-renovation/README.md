# BA-099: Personalized Two-Scene Studio Renovation

Category: Before-and-After Transformations
Subcategory: Personalized Transformations
Concept ID: BA-099
Duration: 30 seconds
Difficulty: Advanced
Format: Reference-to-Video
Target Audience: Interior creators, DIY builders, AIFM students
Recommended Platform: YouTube Shorts / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Two-scene full renovation arc anchored cleanly via @OUTFIT_REFERENCE and @PREVIOUS_SCENE_LAST_FRAME.

## Visual Hook

From bare drywall dust to finished warm creative loft—guided step-by-step by @PERSON_REFERENCE.

## Creative Objective

Teach end-to-end room renovation continuity preserving @PERSON_REFERENCE and window lines.

## Why This Concept Works

Gives DIY and interior creators a complete storytelling before-and-after structure.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Creator likeness (@PERSON_REFERENCE) in consistent denim overalls (@OUTFIT_REFERENCE) across bare drywall and finished studio.
- `@PRODUCT_REFERENCE` (required): Consistent overalls (@OUTFIT_REFERENCE) and paint roller.
- `@LOCATION_REFERENCE` (required): Scene 1: Raw bare studio; Scene 2: Warm sunlit finished creative loft (@LOCATION_REFERENCE).
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator likeness (@PERSON_REFERENCE) in consistent denim overalls (@OUTFIT_REFERENCE) across bare drywall and finished studio.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Scene 1: Raw bare studio; Scene 2: Warm sunlit finished creative loft (@LOCATION_REFERENCE).)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Consistent overalls (@OUTFIT_REFERENCE) and paint roller.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–15s, Scene 2: 15–30s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–15s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (15–30s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–15s):
Duration: 15 seconds.
@PERSON_REFERENCE stands holding roller in dusty bare room wearing @OUTFIT_REFERENCE.

Scene 2 (15–30s):
Duration: 15 seconds.
Matched cleanly via @PREVIOUS_SCENE_LAST_FRAME, @PERSON_REFERENCE smiles proudly in finished loft speaking @VOICE_REFERENCE.

## Main Production Prompt

### A. Video Objective
Teach end-to-end room renovation continuity preserving @PERSON_REFERENCE and window lines.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Creator likeness (@PERSON_REFERENCE) in consistent denim overalls (@OUTFIT_REFERENCE) across bare drywall and finished studio.. Consistent overalls (@OUTFIT_REFERENCE) and paint roller..

### D. Environment, Physical Geography & Prop Continuity
Scene 1: Raw bare studio; Scene 2: Warm sunlit finished creative loft (@LOCATION_REFERENCE).. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm smooth doorway push matching exact room perspective across both scenes.

### F. Lighting
Raw cool construction dust light evolving into warm sunlit oak-and-plant loft glow.

### G. Motion, Physics & Action Timing
@PERSON_REFERENCE stands holding roller in dusty bare room wearing @OUTFIT_REFERENCE. Matched cleanly via @PREVIOUS_SCENE_LAST_FRAME, @PERSON_REFERENCE smiles proudly in finished loft speaking @VOICE_REFERENCE.

### H. Audio
Construction sander hum fading smoothly into calm sunlit loft ambiance and @VOICE_REFERENCE.

### I. Ending
Clean, balanced hero composition at 30s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
identity drift on @PERSON_REFERENCE, window moving walls, mismatched overalls, watermark

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 15s / 15s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by AIFM two-scene renovation continuity workflow (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

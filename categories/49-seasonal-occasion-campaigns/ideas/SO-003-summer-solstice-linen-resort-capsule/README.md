# SO-003: Summer Solstice Linen Breeze

Category: Seasonal and Occasion-Based Campaigns
Subcategory: Summer Seasonal
Concept ID: SO-003
Duration: 20 seconds
Difficulty: Intermediate
Format: Personalised (@PERSON_REFERENCE + @OUTFIT_REFERENCE)
Target Audience: Resortwear shoppers and boutique travelers
Recommended Platform: Instagram Reels / Pinterest
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Highlight fabric breathability and effortless summer movement across golden-hour terrace arches.

## Visual Hook

Sea breeze catches sheer linen fabric against dazzling Aegean sunlight in crisp slow motion.

## Creative Objective

Launch summer resort capsule collections with aspirational tactile fabric motion.

## Why This Concept Works

Sunlight passing through woven linen fibers proves quality far better than static lookbooks.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Creator in breezy sand-colored linen co-ord set walking barefoot along sunlit terrace
- `@PRODUCT_REFERENCE` (required): Breathable stone-washed European linen shirt and wide-leg resort trousers
- `@LOCATION_REFERENCE` (required): Mediterranean whitewashed stone terrace overlooking turquoise sea under late-afternoon sun
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator in breezy sand-colored linen co-ord set walking barefoot along sunlit terrace)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Mediterranean whitewashed stone terrace overlooking turquoise sea under late-afternoon sun)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Breathable stone-washed European linen shirt and wide-leg resort trousers)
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
The subject steps out from cool stone shadow into blazing seaside sun as linen sleeves billow.

Scene 2 (10–20s):
Duration: 10 seconds.
They pause by the balustrade looking toward the horizon as ocean spray glitters behind.

## Main Production Prompt

### A. Video Objective
Launch summer resort capsule collections with aspirational tactile fabric motion.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Creator in breezy sand-colored linen co-ord set walking barefoot along sunlit terrace. Breathable stone-washed European linen shirt and wide-leg resort trousers.

### D. Environment, Physical Geography & Prop Continuity
Mediterranean whitewashed stone terrace overlooking turquoise sea under late-afternoon sun. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Steadicam 35mm tracking shot gliding backward through arched stone colonnade

### F. Lighting
Hard golden late-afternoon sun creating crisp arch shadows and warm skin rim light

### G. Motion, Physics & Action Timing
The subject steps out from cool stone shadow into blazing seaside sun as linen sleeves billow. They pause by the balustrade looking toward the horizon as ocean spray glitters behind.

### H. Audio
Warm coastal wind, distant gentle waves, soft linen fabric flutter.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
stiff plastic cloth, morphing facial features, distorted toes, washed-out highlights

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

- Inspired by Resortwear summer capsule film language observed on Vimeo and Instagram, 2026-05. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

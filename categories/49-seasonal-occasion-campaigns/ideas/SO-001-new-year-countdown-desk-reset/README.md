# SO-001: New Year Midnight Desk Reset

Category: Seasonal and Occasion-Based Campaigns
Subcategory: New Year Campaigns
Concept ID: SO-001
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video + First-Last Frame
Target Audience: Creators, planners, and stationery buyers
Recommended Platform: Instagram Reels / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Match-cut a cluttered December desk into a serene January morning workspace at the stroke of midnight.

## Visual Hook

Clock hands cross 11:59 PM as scattered sticky notes sweep cleanly into a fresh linen planner.

## Creative Objective

Drive New Year planner and productivity kit launches with an emotional fresh-start visual.

## Why This Concept Works

Transformation resets before January 1 trigger strong save and share behavior.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Creator in cozy charcoal knit sweater holding a brass fountain pen at a wooden desk
- `@PRODUCT_REFERENCE` (required): Minimalist linen-bound annual planner with gold-foil year embossing and brass pen
- `@LOCATION_REFERENCE` (required): Warm evening study overlooking distant city fireworks through rain-streaked window glass
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator in cozy charcoal knit sweater holding a brass fountain pen at a wooden desk)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm evening study overlooking distant city fireworks through rain-streaked window glass)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Minimalist linen-bound annual planner with gold-foil year embossing and brass pen)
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
At 11:58 PM, cluttered sticky notes and coffee cups surround the closed planner while distant fireworks bloom outside.

Scene 2 (7–15s):
Duration: 8 seconds.
On midnight chime, the hand opens the crisp blank January page bathed in golden sunrise light.

## Main Production Prompt

### A. Video Objective
Drive New Year planner and productivity kit launches with an emotional fresh-start visual.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Creator in cozy charcoal knit sweater holding a brass fountain pen at a wooden desk. Minimalist linen-bound annual planner with gold-foil year embossing and brass pen.

### D. Environment, Physical Geography & Prop Continuity
Warm evening study overlooking distant city fireworks through rain-streaked window glass. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Overhead 45-degree push-in transitioning via whip pan to low eye-level desk reveal

### F. Lighting
Warm 2700K brass desk lamp key light against cool cobalt midnight window glow

### G. Motion, Physics & Action Timing
At 11:58 PM, cluttered sticky notes and coffee cups surround the closed planner while distant fireworks bloom outside. On midnight chime, the hand opens the crisp blank January page bathed in golden sunrise light.

### H. Audio
Soft mechanical clock ticks, paper page turn, warm distant firework pop.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
warped clock numerals, illegible calendar text, melted pen nib, flickering lamp, extra fingers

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

- Inspired by New Year fresh-start reset Reels pattern observed on Instagram and YouTube Shorts, 2026-04. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

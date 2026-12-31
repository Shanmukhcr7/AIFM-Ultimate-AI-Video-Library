# BA-017: Dated Orange Oak Kitchen To Sage Green

Category: Before-and-After Transformations
Subcategory: Interior & Room Makeovers
Concept ID: BA-017
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Homeowners, budget renovation creators
Recommended Platform: TikTok / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Realistic budget-friendly kitchen refresh makeover keeping exact cabinet layout intact.

## Visual Hook

Dated 90s orange oak cabinets transform cleanly into serene matte sage green with warm brass.

## Creative Objective

Teach realistic matte paint finish and brass hardware swap without altering room layout.

## Why This Concept Works

Realistic paint-and-hardware kitchen flips earn huge saves from renters and homeowners.

## Required References

- `@PRODUCT_REFERENCE` (required): Dated 90s honey-orange oak cabinets transforming into matte sage-green doors with brass pulls.
- `@LOCATION_REFERENCE` (required): Bright suburban home kitchen island.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright suburban home kitchen island.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Dated 90s honey-orange oak cabinets transforming into matte sage-green doors with brass pulls.)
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
Dated honey-orange oak kitchen cabinets and dim brass knobs sit plain under cool light.

Scene 2 (7–15s):
Duration: 8 seconds.
Smooth wipe transforms wood grain into velvety matte sage-green cabinets with sleek brushed brass.

## Main Production Prompt

### A. Video Objective
Teach realistic matte paint finish and brass hardware swap without altering room layout.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Dated 90s honey-orange oak cabinets transforming into matte sage-green doors with brass pulls..

### D. Environment, Physical Geography & Prop Continuity
Bright suburban home kitchen island.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm steady kitchen-doorway push keeping fridge, stove, and sink locked.

### F. Lighting
Bright natural morning kitchen window light flattering soft matte sage paint.

### G. Motion, Physics & Action Timing
Dated honey-orange oak kitchen cabinets and dim brass knobs sit plain under cool light. Smooth wipe transforms wood grain into velvety matte sage-green cabinets with sleek brushed brass.

### H. Audio
Crisp paint roller roll morphing into bright modern kitchen kettle whistle.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
sink teleporting across room, garbled giant wall signs, plastic neon green, watermark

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

- Inspired by Inspired by budget kitchen-cabinet makeover TikToks (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

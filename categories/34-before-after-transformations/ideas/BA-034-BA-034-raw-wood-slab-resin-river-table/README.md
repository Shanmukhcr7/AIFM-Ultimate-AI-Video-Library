# BA-034: Rough Slab Split To River Dining Table

Category: Before-and-After Transformations
Subcategory: Art & Craft Progress
Concept ID: BA-034
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Woodworkers, bespoke furniture makers
Recommended Platform: YouTube Shorts / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Bespoke woodworking showcase compressing slab milling, resin pour, and satin polish cleanly.

## Visual Hook

Two rough raw bark-edged walnut slabs transform into a glass-smooth sapphire river dining table.

## Creative Objective

Teach rough natural live-edge bark contrasting against glossy sapphire clear resin.

## Why This Concept Works

Epoxy river-table builds remain huge traffic drivers for woodworking creators.

## Required References

- `@PRODUCT_REFERENCE` (required): Two rough bark-edged walnut slabs joined smoothly with glossy sapphire epoxy river center.
- `@LOCATION_REFERENCE` (required): Sunlit modern woodworking loft studio.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit modern woodworking loft studio.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Two rough bark-edged walnut slabs joined smoothly with glossy sapphire epoxy river center.)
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
Two rough dusty bark-edged walnut slabs sit apart on workshop sawhorses.

Scene 2 (7–15s):
Duration: 8 seconds.
Smooth transition reveals mirror-polished satin walnut table bridged cleanly by deep sapphire resin river.

## Main Production Prompt

### A. Video Objective
Teach rough natural live-edge bark contrasting against glossy sapphire clear resin.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Two rough bark-edged walnut slabs joined smoothly with glossy sapphire epoxy river center..

### D. Environment, Physical Geography & Prop Continuity
Sunlit modern woodworking loft studio.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm slow lateral studio glide along table edge catching glossy resin reflection.

### F. Lighting
Warm afternoon studio skylight beaming brightly off mirror-buffed walnut and sapphire resin.

### G. Motion, Physics & Action Timing
Two rough dusty bark-edged walnut slabs sit apart on workshop sawhorses. Smooth transition reveals mirror-polished satin walnut table bridged cleanly by deep sapphire resin river.

### H. Audio
Quiet shop sander hum fading into crisp clean water-like crystal chime.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
cloudy bubbly ugly plastic, warped table legs, muddy gray wood, watermark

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

- Inspired by Inspired by epoxy river-table build Shorts (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

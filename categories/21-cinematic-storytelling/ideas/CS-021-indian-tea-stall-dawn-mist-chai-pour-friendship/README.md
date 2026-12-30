# CS-021: Dawn Fog Chai Tapri Two Friends Morning Silence

Category: Cinematic Storytelling
Subcategory: Indian Slice-of-Life
Concept ID: CS-021
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Indian & South Asian cinema audiences
Recommended Platform: Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Celebrate iconic Indian winter-morning friendship over roadside chai.

## Visual Hook

Golden masala chai arcing smoothly into clay kulhad cups as winter fog swirls around warm tungsten bulb.

## Creative Objective

Teach atmospheric mist backlighting and authentic South Asian street texture.

## Why This Concept Works

Kulhad chai in winter mist is an instant emotional anchor for millions of viewers.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Two young friends in winter mufflers sitting on wooden bench beside a steaming brass kettle tea stall.
- `@PRODUCT_REFERENCE` (required): Steaming earthenware kulhad cups catching golden masala chai pour.
- `@LOCATION_REFERENCE` (required): Misty winter morning Indian roadside chai stall under warm hanging tungsten bulb.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Two young friends in winter mufflers sitting on wooden bench beside a steaming brass kettle tea stall.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Misty winter morning Indian roadside chai stall under warm hanging tungsten bulb.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Steaming earthenware kulhad cups catching golden masala chai pour.)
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
Vendor pulls a long golden stream of steaming masala chai smoothly between steel vessel and clay cup.

Scene 2 (7–15s):
Duration: 8 seconds.
Two bundled-up friends wrap cold fingers gratefully around warm kulhads, sharing a quiet smile.

## Main Production Prompt

### A. Video Objective
Teach atmospheric mist backlighting and authentic South Asian street texture.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Two young friends in winter mufflers sitting on wooden bench beside a steaming brass kettle tea stall.. Steaming earthenware kulhad cups catching golden masala chai pour..

### D. Environment, Physical Geography & Prop Continuity
Misty winter morning Indian roadside chai stall under warm hanging tungsten bulb.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 50mm push-in from high tea-pour arc onto two friends clinking warm clay cups.

### F. Lighting
Warm 2700K hanging filament bulb glowing gold inside cool misty blue-gray winter dawn.

### G. Motion, Physics & Action Timing
Vendor pulls a long golden stream of steaming masala chai smoothly between steel vessel and clay cup. Two bundled-up friends wrap cold fingers gratefully around warm kulhads, sharing a quiet smile.

### H. Audio
Crisp high liquid pour splash, gentle bubbling brass kettle, quiet foggy morning street.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
spilled messy overflowing tea, garbled Hindi signage, extra fingers, watermark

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

- Inspired by Inspired by Indian indie cinema shorts on YouTube & Instagram (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

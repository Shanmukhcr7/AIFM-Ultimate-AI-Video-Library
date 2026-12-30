# DR-021: Mountain Pass Tea Stall Steam

Category: Documentary and Real-World Stories
Subcategory: Working Communities
Concept ID: DR-021
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Travel documentarians, Himalayan storytellers
Recommended Platform: Instagram Reels / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Micro-documentary portrait of a high-altitude roadside chai stall serving travelers through snow.

## Visual Hook

At 12,000 feet in freezing wind, one battered kettle keeps travelers warm all winter.

## Creative Objective

Teach thick rising boiling steam in freezing mountain air and frothy pour arc.

## Why This Concept Works

High-altitude hospitality feels universally heartwarming and vivid.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Smiling mountain tea-stall owner in wool cap (@PERSON_REFERENCE) pouring high frothy stream of spiced chai.
- `@PRODUCT_REFERENCE` (required): Battered aluminum kettle pouring steaming hot chai into small glass above snow.
- `@LOCATION_REFERENCE` (required): Tiny roadside timber shack perched beside snowy Himalayan pass road.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Smiling mountain tea-stall owner in wool cap (@PERSON_REFERENCE) pouring high frothy stream of spiced chai.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Tiny roadside timber shack perched beside snowy Himalayan pass road.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Battered aluminum kettle pouring steaming hot chai into small glass above snow.)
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
Frosty wind whips snow outside wooden window while kettle boils fiercely inside.

Scene 2 (7–15s):
Duration: 8 seconds.
Stall owner pours smooth high foaming arc of hot masala chai into glass handing it smiling.

## Main Production Prompt

### A. Video Objective
Teach thick rising boiling steam in freezing mountain air and frothy pour arc.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Smiling mountain tea-stall owner in wool cap (@PERSON_REFERENCE) pouring high frothy stream of spiced chai.. Battered aluminum kettle pouring steaming hot chai into small glass above snow..

### D. Environment, Physical Geography & Prop Continuity
Tiny roadside timber shack perched beside snowy Himalayan pass road.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm tight counter-level push watching high tea pour against snowy mountain peaks.

### F. Lighting
Warm smoky stove fire inside shack contrasting crisp icy blue snow outside window.

### G. Motion, Physics & Action Timing
Frosty wind whips snow outside wooden window while kettle boils fiercely inside. Stall owner pours smooth high foaming arc of hot masala chai into glass handing it smiling.

### H. Audio
Hissing pressurized kerosene/wood stove, frothy hot liquid pour, freezing wind outside.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
liquid missing glass, frozen static steam, warped mountain peaks, watermark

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

- Inspired by Inspired by Himalayan roadside stall mini-docs (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

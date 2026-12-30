# CB-006: Cleanroom Semiconductor Wafer Inspection Precision

Category: Corporate and Business Promotions
Subcategory: Advanced Manufacturing
Concept ID: CB-006
Duration: 15 seconds
Difficulty: Intermediate
Format: Text-to-Video + Image-to-Video
Target Audience: OEM partners, tech investors, engineering talent
Recommended Platform: LinkedIn, YouTube
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Capture the mesmerizing optical precision of semiconductor manufacturing to elevate brand prestige.

## Visual Hook

Rainbow prismatic light sweeping across a mirror-perfect silicon wafer inside an amber-lit cleanroom.

## Creative Objective

Showcase microscopic quality standards and high-tech manufacturing leadership.

## Why This Concept Works

Iridescent wafer reflections naturally command attention while signaling cutting-edge engineering.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A specialist technician wearing a crisp white ESD cleanroom bunny suit, safety visor, and blue nitrile gloves.
- `@PRODUCT_REFERENCE` (required): Iridescent 300mm silicon wafer held by a precision vacuum wand under optical inspection.
- `@LOCATION_REFERENCE` (required): Ultra-clean ISO-class amber/white semiconductor fab bay with stainless steel optical metrology tools.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A specialist technician wearing a crisp white ESD cleanroom bunny suit, safety visor, and blue nitrile gloves.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Ultra-clean ISO-class amber/white semiconductor fab bay with stainless steel optical metrology tools.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Iridescent 300mm silicon wafer held by a precision vacuum wand under optical inspection.)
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
Gloved technician lifts the iridescent wafer with a vacuum wand, prismatic bands shifting across the silicon grid.

Scene 2 (7–15s):
Duration: 8 seconds.
Wafer glides smoothly beneath the stainless optical microscope lens as camera racks focus to the technician's calm eyes behind visor.

## Main Production Prompt

### A. Video Objective
Showcase microscopic quality standards and high-tech manufacturing leadership.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A specialist technician wearing a crisp white ESD cleanroom bunny suit, safety visor, and blue nitrile gloves.. Iridescent 300mm silicon wafer held by a precision vacuum wand under optical inspection..

### D. Environment, Physical Geography & Prop Continuity
Ultra-clean ISO-class amber/white semiconductor fab bay with stainless steel optical metrology tools.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Controlled macro gimbal arc at wafer level, 100mm macro prime, razor-thin depth of field.

### F. Lighting
Clean amber photolithography safelight mixed with neutral white optical inspection spot, crisp specular edge.

### G. Motion, Physics & Action Timing
Gloved technician lifts the iridescent wafer with a vacuum wand, prismatic bands shifting across the silicon grid. Wafer glides smoothly beneath the stainless optical microscope lens as camera racks focus to the technician's calm eyes behind visor.

### H. Audio
Soft laminar air filtration hum, delicate pneumatic hiss, subtle optical shutter click.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
fingerprints on wafer, warped grid lines, distorted glove fingers, flickering safelight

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

- Inspired by Inspired by global fab corporate documentaries on YouTube (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

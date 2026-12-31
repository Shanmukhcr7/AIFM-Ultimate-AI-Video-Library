# FT-020: Lunar Base 3D-Printed Regolith Domes

Category: Futuristic Technology Videos
Subcategory: Space & Orbital Tech
Concept ID: FT-020
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Artemis/space channels, lunar architecture fans
Recommended Platform: YouTube Shorts / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Grounded Artemis-era lunar architecture showcase highlighting regolith-printed shielding.

## Visual Hook

3D-printed from gray moon dust itself, warm glowing lunar domes shelter future explorers.

## Creative Objective

Teach realistic sintered gray ribbed moon-dome shells contrasted against warm airlock glow.

## Why This Concept Works

Realistic lunar settlement concepts drive huge space-science engagement.

## Required References

- `@PRODUCT_REFERENCE` (required): Sintered gray lunar-dust domed habitats glowing warm amber inside airlocks beneath starry sky.
- `@LOCATION_REFERENCE` (required): Cratered silver Moon south pole plateau with bright blue Earth hanging low.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Cratered silver Moon south pole plateau with bright blue Earth hanging low.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sintered gray lunar-dust domed habitats glowing warm amber inside airlocks beneath starry sky.)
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
Ribbed gray sintered moon-dust domes sit nestled inside sunlit south-pole crater.

Scene 2 (7–15s):
Duration: 8 seconds.
Warm amber interior airlock windows glow welcomingly while bright blue Earth hangs above ridge.

## Main Production Prompt

### A. Video Objective
Teach realistic sintered gray ribbed moon-dome shells contrasted against warm airlock glow.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Sintered gray lunar-dust domed habitats glowing warm amber inside airlocks beneath starry sky..

### D. Environment, Physical Geography & Prop Continuity
Cratered silver Moon south pole plateau with bright blue Earth hanging low.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm slow lunar rover-style push gliding toward glowing airlock dome.

### F. Lighting
Harsh crisp white lunar sunlight casting razor-black crater shadows vs warm amber airlock.

### G. Motion, Physics & Action Timing
Ribbed gray sintered moon-dust domes sit nestled inside sunlit south-pole crater. Warm amber interior airlock windows glow welcomingly while bright blue Earth hangs above ridge.

### H. Audio
Total quiet vacuum stillness accented by subtle inspiring cosmic synthesizer.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
sci-fi Star-Wars laser battle, green grass on moon, cartoon alien UFO, watermark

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

- Inspired by Inspired by ESA/NASA Artemis lunar-base visualizations (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

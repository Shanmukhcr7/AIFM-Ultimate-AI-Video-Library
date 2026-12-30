# AA-081: Kayaker Gliding Beneath Towering Blue Iceberg Arch

Category: Action and Adventure
Subcategory: Polar Exploration
Concept ID: AA-081
Duration: 15 seconds
Difficulty: Intermediate
Format: Text-to-Video + Image-to-Video
Target Audience: Travel adventure & nature cinema fans
Recommended Platform: Instagram Reels, YouTube, Vimeo
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Deliver breathtaking polar exploration scale and quiet peril.

## Visual Hook

Tiny orange kayak gliding silently beneath a cathedral arch of glowing 10,000-year-old sapphire ice.

## Creative Objective

Teach deep translucent glacial-blue ice illumination and tiny human scale.

## Why This Concept Works

Kayaking beneath glowing blue iceberg arches looks utterly surreal.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A lone kayaker in bright orange drysuit paddling cautiously beneath a colossal carved blue glacier arch.
- `@PRODUCT_REFERENCE` (required): Sleek expedition sea kayak gliding across mirror-still icy lagoon.
- `@LOCATION_REFERENCE` (required): Massive sculpted turquoise-blue iceberg arch floating in calm Arctic fjord.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A lone kayaker in bright orange drysuit paddling cautiously beneath a colossal carved blue glacier arch.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Massive sculpted turquoise-blue iceberg arch floating in calm Arctic fjord.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek expedition sea kayak gliding across mirror-still icy lagoon.)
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
Tiny orange kayak approaches colossal carved sapphire iceberg arch on glassy mirror water.

Scene 2 (7–15s):
Duration: 8 seconds.
Kayaker glides silently beneath soaring icy vault emerging cleanly into open misty fjord.

## Main Production Prompt

### A. Video Objective
Teach deep translucent glacial-blue ice illumination and tiny human scale.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A lone kayaker in bright orange drysuit paddling cautiously beneath a colossal carved blue glacier arch.. Sleek expedition sea kayak gliding across mirror-still icy lagoon..

### D. Environment, Physical Geography & Prop Continuity
Massive sculpted turquoise-blue iceberg arch floating in calm Arctic fjord.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 24mm wide gimbal glide trailing tiny orange kayak straight through towering sapphire ice arch.

### F. Lighting
Soft cool overcast polar light glowing radiant turquoise inside ancient compressed ice.

### G. Motion, Physics & Action Timing
Tiny orange kayak approaches colossal carved sapphire iceberg arch on glassy mirror water. Kayaker glides silently beneath soaring icy vault emerging cleanly into open misty fjord.

### H. Audio
Delicate oar dip, faint eerie ancient ice creak echo, tranquil polar stillness.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
crushing collapsing ice burial, distorted kayak, extra limbs, watermark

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

- Inspired by Inspired by Greenland iceberg-kayak expedition reels on Vimeo (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# AC-062: Mosaic Tile Astronaut Nebula

Category: AI Animation and Cartoon Videos
Subcategory: Stylized Illustration
Concept ID: AC-062
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Sci-fi art creators, music visualizers
Recommended Platform: Instagram Reels / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Fusing ancient Byzantine gold-tile mosaic craft with modern cosmic astronaut imagery.

## Visual Hook

Thousands of tiny shimmering gold and cobalt mosaic tiles swirl into a floating astronaut.

## Creative Objective

Teach shimmering tiny tile-by-tile light glint across curved mosaic forms.

## Why This Concept Works

Ancient mosaic craft applied to sci-fi subjects creates unforgettable visual contrast.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Ceramic-mosaic tiled astronaut (@PERSON_REFERENCE) drifting gracefully across tiled nebula swirl.
- `@PRODUCT_REFERENCE` (required): Thousands of tiny glazed cobalt, gold, and turquoise ceramic tesserae tiles.
- `@LOCATION_REFERENCE` (required): Living Roman/Byzantine-style shimmering ceramic mosaic cosmos.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Ceramic-mosaic tiled astronaut (@PERSON_REFERENCE) drifting gracefully across tiled nebula swirl.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Living Roman/Byzantine-style shimmering ceramic mosaic cosmos.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Thousands of tiny glazed cobalt, gold, and turquoise ceramic tesserae tiles.)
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
Swirling bands of turquoise and gold mosaic tiles shimmer across dark tiled nebula.

Scene 2 (7–15s):
Duration: 8 seconds.
Mosaic-tiled astronaut floats gracefully reaching toward a gleaming golden tiled star.

## Main Production Prompt

### A. Video Objective
Teach shimmering tiny tile-by-tile light glint across curved mosaic forms.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Ceramic-mosaic tiled astronaut (@PERSON_REFERENCE) drifting gracefully across tiled nebula swirl.. Thousands of tiny glazed cobalt, gold, and turquoise ceramic tesserae tiles..

### D. Environment, Physical Geography & Prop Continuity
Living Roman/Byzantine-style shimmering ceramic mosaic cosmos.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm slow weightless drift orbiting shimmering ceramic-tiled spacewalker.

### F. Lighting
Warm gleaming gold-leaf tesserae highlights popping against deep lapis-lazuli tile sky.

### G. Motion, Physics & Action Timing
Swirling bands of turquoise and gold mosaic tiles shimmer across dark tiled nebula. Mosaic-tiled astronaut floats gracefully reaching toward a gleaming golden tiled star.

### H. Audio
Ethereal shimmering glass-and-ceramic chimes, deep resonant ambient synth drone.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
photorealistic NASA spacewalk, smooth blurry oil paint, melting tiles, watermark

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

- Inspired by Inspired by Byzantine-mosaic sci-fi art animations (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# CB-062: Architectural Curtain-Wall Glass Wind Load Test

Category: Corporate and Business Promotions
Subcategory: Building Materials & Facades
Concept ID: CB-062
Duration: 10 seconds
Difficulty: Intermediate
Format: Text-to-Video
Target Audience: Skyscraper architects, facade engineers
Recommended Platform: LinkedIn, YouTube
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Prove hurricane-grade facade watertightness and structural rigidity in 10 seconds.

## Visual Hook

High-pressure water jets sheeting cleanly off crystal-clear triple-glazed skyscraper glass under zero deflection.

## Creative Objective

Win high-rise curtain wall supply contracts.

## Why This Concept Works

Dramatic engineered water-wall testing visually certifies building envelope performance.

## Required References

- `@PRODUCT_REFERENCE` (required): Triple-glazed low-iron architectural curtain wall panel mounted in a steel test rig.
- `@LOCATION_REFERENCE` (required): Industrial facade testing laboratory with precision water spray bars and anemometer.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Industrial facade testing laboratory with precision water spray bars and anemometer.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Triple-glazed low-iron architectural curtain wall panel mounted in a steel test rig.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–5s):
Duration: 5 seconds.
Precision spray rack unleashes a heavy curtain of water across the exterior triple-glazed mullion.

Scene 2 (5–10s):
Duration: 5 seconds.
Interior aluminum framing and dry oak test sill remain bone-dry and rock-steady as water sheets away.

## Main Production Prompt

### A. Video Objective
Win high-rise curtain wall supply contracts.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Triple-glazed low-iron architectural curtain wall panel mounted in a steel test rig..

### D. Environment, Physical Geography & Prop Continuity
Industrial facade testing laboratory with precision water spray bars and anemometer.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Locked 50mm oblique shot through dry interior side looking out at sheeting water.

### F. Lighting
Bright cool test-bay floodlights backlighting crisp water droplets streaking down glass.

### G. Motion, Physics & Action Timing
Precision spray rack unleashes a heavy curtain of water across the exterior triple-glazed mullion. Interior aluminum framing and dry oak test sill remain bone-dry and rock-steady as water sheets away.

### H. Audio
Crisp pressurized water roar muffled cleanly by thick triple-pane glass into a quiet hum.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
leaking interior puddles, shattered glass, warped mullions, blurry splashes

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 5s / 5s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Inspired by commercial glazing engineering videos on LinkedIn (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

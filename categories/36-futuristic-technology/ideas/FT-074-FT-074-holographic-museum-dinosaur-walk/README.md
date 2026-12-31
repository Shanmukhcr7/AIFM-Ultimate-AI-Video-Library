# FT-074: AR Museum Dinosaur Hologram Exhibit

Category: Futuristic Technology Videos
Subcategory: Spatial & Glass Tech
Concept ID: FT-074
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Museum tech innovators, educational creators
Recommended Platform: TikTok / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Educational mixed-reality museum concept uniting paleontology with spatial computing.

## Visual Hook

Museum spatial glasses bring static fossil skeletons alive with translucent living hologram muscle.

## Creative Objective

Teach clean translucent cyan-gold holographic dinosaur muscle wrapping real fossil bones.

## Why This Concept Works

AR museum fossil revivals delight families, students, and educators.

## Required References

- `@PRODUCT_REFERENCE` (required): Fossilized T-Rex skeleton in sunlit museum hall overlaid seamlessly with luminous translucent hologram skin.
- `@LOCATION_REFERENCE` (required): Grand sunlit natural history museum rotunda.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Grand sunlit natural history museum rotunda.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Fossilized T-Rex skeleton in sunlit museum hall overlaid seamlessly with luminous translucent hologram skin.)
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
Towering fossilized dinosaur skeleton stands motionless atop marble museum rotunda plinth.

Scene 2 (7–15s):
Duration: 8 seconds.
Luminous translucent cyan holographic silhouette wraps smoothly around bones breathing gently alive.

## Main Production Prompt

### A. Video Objective
Teach clean translucent cyan-gold holographic dinosaur muscle wrapping real fossil bones.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Fossilized T-Rex skeleton in sunlit museum hall overlaid seamlessly with luminous translucent hologram skin..

### D. Environment, Physical Geography & Prop Continuity
Grand sunlit natural history museum rotunda.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm slow museum rotunda push gazing up at towering fossil-to-hologram skeleton.

### F. Lighting
Natural museum skylight balanced by luminous cyan translucent holographic overlay.

### G. Motion, Physics & Action Timing
Towering fossilized dinosaur skeleton stands motionless atop marble museum rotunda plinth. Luminous translucent cyan holographic silhouette wraps smoothly around bones breathing gently alive.

### H. Audio
Hushed museum hall reverb, soft awe-inspiring futuristic chime and distant gentle rumble.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Jurassic Park monster eating visitors, blurry solid cartoon dino, garbled signs, watermark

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

- Inspired by Inspired by mixed-reality museum fossil exhibit Reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

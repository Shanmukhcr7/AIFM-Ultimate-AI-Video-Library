# CG-095: Personalized 3D Fairy Forest Explorer

Category: 3D Animation and CGI
Subcategory: Personalized 3D CGI
Concept ID: CG-095
Duration: 15 seconds
Difficulty: Advanced
Format: Reference-to-Video
Target Audience: Children's storytellers, fantasy creators, AIFM students
Recommended Platform: YouTube Shorts / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Personalized Pixar-style fairytale forest adventure opener with @VOICE_REFERENCE narration.

## Visual Hook

Stylized 3D @PERSON_REFERENCE steps softly through glowing firefly moss carrying a golden lantern.

## Creative Objective

Teach warm lantern subsurface light across appealing stylized 3D skin and moss.

## Why This Concept Works

Turns family storytellers and educators into appealing 3D storybook guides.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Appealing stylized 3D explorer likeness of @PERSON_REFERENCE carrying glowing warm brass lantern.
- `@PRODUCT_REFERENCE` (required): Warm glowing brass trail lantern (@PRODUCT_REFERENCE) casting cozy golden pool.
- `@LOCATION_REFERENCE` (required): Lush stylized 3D enchanted mossy oak forest (@LOCATION_REFERENCE) dotted with tiny fireflies.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Appealing stylized 3D explorer likeness of @PERSON_REFERENCE carrying glowing warm brass lantern.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Lush stylized 3D enchanted mossy oak forest (@LOCATION_REFERENCE) dotted with tiny fireflies.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Warm glowing brass trail lantern (@PRODUCT_REFERENCE) casting cozy golden pool.)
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
Glowing golden fireflies drift softly above lush mossy 3D forest stepping stones.

Scene 2 (7–15s):
Duration: 8 seconds.
Stylized 3D @PERSON_REFERENCE pauses smiling warmly toward lens beginning @VOICE_REFERENCE story.

## Main Production Prompt

### A. Video Objective
Teach warm lantern subsurface light across appealing stylized 3D skin and moss.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Appealing stylized 3D explorer likeness of @PERSON_REFERENCE carrying glowing warm brass lantern.. Warm glowing brass trail lantern (@PRODUCT_REFERENCE) casting cozy golden pool..

### D. Environment, Physical Geography & Prop Continuity
Lush stylized 3D enchanted mossy oak forest (@LOCATION_REFERENCE) dotted with tiny fireflies.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm gentle forest-path glide leading ahead of lantern-bearing @PERSON_REFERENCE.

### F. Lighting
Warm 2400K golden lantern glow balanced against cool emerald-indigo twilight woods.

### G. Motion, Physics & Action Timing
Glowing golden fireflies drift softly above lush mossy 3D forest stepping stones. Stylized 3D @PERSON_REFERENCE pauses smiling warmly toward lens beginning @VOICE_REFERENCE story.

### H. Audio
Gentle woodland crickets, soft mossy footsteps, warm enchanted @VOICE_REFERENCE narration.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
scary horror monster forest, uncanny valley wax face, extra fingers, watermark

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

- Inspired by AIFM personalized 3D-storybook-guide workflow (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

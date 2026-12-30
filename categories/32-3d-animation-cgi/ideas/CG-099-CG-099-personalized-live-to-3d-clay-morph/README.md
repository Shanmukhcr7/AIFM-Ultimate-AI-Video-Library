# CG-099: Personalized Live Action to 3D Pixar

Category: 3D Animation and CGI
Subcategory: Personalized 3D CGI
Concept ID: CG-099
Duration: 15 seconds
Difficulty: Advanced
Format: Reference-to-Video
Target Audience: Reels trend creators, AIFM students
Recommended Platform: Instagram Reels / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Two-scene live-action-to-3D-character transition linked cleanly via @OUTFIT_REFERENCE and @PREVIOUS_SCENE_LAST_FRAME.

## Visual Hook

One casual hand wave transforms @PERSON_REFERENCE seamlessly from real camera into stylized 3D.

## Creative Objective

Teach smooth reality-to-stylized-3D transformation while keeping @PERSON_REFERENCE unmistakable.

## Why This Concept Works

Live-to-3D filter transformations are perennial viral hooks.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Real @PERSON_REFERENCE in @OUTFIT_REFERENCE transforming smoothly mid-wave into appealing stylized 3D character.
- `@PRODUCT_REFERENCE` (required): Consistent signature outfit (@OUTFIT_REFERENCE) anchoring reality-to-3D match-cut.
- `@LOCATION_REFERENCE` (required): Scene 1: Real sunlit studio; Scene 2: Stylized Pixar-bright 3D studio (@LOCATION_REFERENCE).
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Real @PERSON_REFERENCE in @OUTFIT_REFERENCE transforming smoothly mid-wave into appealing stylized 3D character.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Scene 1: Real sunlit studio; Scene 2: Stylized Pixar-bright 3D studio (@LOCATION_REFERENCE).)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Consistent signature outfit (@OUTFIT_REFERENCE) anchoring reality-to-3D match-cut.)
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
Real @PERSON_REFERENCE smiles naturally at desk in @OUTFIT_REFERENCE waving hand smoothly across lens.

Scene 2 (7–15s):
Duration: 8 seconds.
Matched cleanly via @PREVIOUS_SCENE_LAST_FRAME, hand clears revealing stylized 3D @PERSON_REFERENCE finishing @VOICE_REFERENCE.

## Main Production Prompt

### A. Video Objective
Teach smooth reality-to-stylized-3D transformation while keeping @PERSON_REFERENCE unmistakable.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Real @PERSON_REFERENCE in @OUTFIT_REFERENCE transforming smoothly mid-wave into appealing stylized 3D character.. Consistent signature outfit (@OUTFIT_REFERENCE) anchoring reality-to-3D match-cut..

### D. Environment, Physical Geography & Prop Continuity
Scene 1: Real sunlit studio; Scene 2: Stylized Pixar-bright 3D studio (@LOCATION_REFERENCE).. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm smooth match-cut push matching hand-wave arc seamlessly across dimensions.

### F. Lighting
Natural warm studio daylight evolving into soft luminous Pixar global illumination.

### G. Motion, Physics & Action Timing
Real @PERSON_REFERENCE smiles naturally at desk in @OUTFIT_REFERENCE waving hand smoothly across lens. Matched cleanly via @PREVIOUS_SCENE_LAST_FRAME, hand clears revealing stylized 3D @PERSON_REFERENCE finishing @VOICE_REFERENCE.

### H. Audio
Friendly real studio snap morphing with bright 3D chime into @VOICE_REFERENCE closer.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
uncanny melting wax hybrid, outfit changing colors, jarring unmatched cut, watermark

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

- Inspired by AIFM live-to-3D match-cut workflow (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# NG-039: LiDAR Point-Cloud Memory Dissolve

Category: Experimental and Next-Generation AI Filmmaking
Subcategory: Stylized Neural Rendering
Concept ID: NG-039
Duration: 20 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: VFX artists, game devs, and documentary filmmakers
Recommended Platform: Vimeo / YouTube
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Use LiDAR point-cloud aesthetics to visualize digital memory, grief, or spatial computing.

## Visual Hook

Photoreal wooden pier planks dissolve smoothly into millions of glowing spatial scan dots.

## Creative Objective

Create sci-fi memory sequences, spatial-tech promos, and documentary visuals.

## Why This Concept Works

Point-cloud scans carry emotional fragility while feeling unmistakably next-gen.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Subject walking softly down sunlit pier as edges dissolve into glowing LiDAR dots
- `@PRODUCT_REFERENCE` (required): Authentic spatial point-cloud scan aesthetic transitioning between solid reality and dots
- `@LOCATION_REFERENCE` (required): Quiet misty wooden lake pier rendered half in photoreal wood, half in crisp floating scan points
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Subject walking softly down sunlit pier as edges dissolve into glowing LiDAR dots)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet misty wooden lake pier rendered half in photoreal wood, half in crisp floating scan points)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Authentic spatial point-cloud scan aesthetic transitioning between solid reality and dots)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–10s, Scene 2: 10–20s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–10s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (10–20s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–10s):
Duration: 10 seconds.
Photoreal misty wooden pier stretches quietly toward calm morning lake.

Scene 2 (10–20s):
Duration: 10 seconds.
As camera passes a solitary figure, background pier dissolves gracefully into drifting scan dots.

## Main Production Prompt

### A. Video Objective
Create sci-fi memory sequences, spatial-tech promos, and documentary visuals.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Subject walking softly down sunlit pier as edges dissolve into glowing LiDAR dots. Authentic spatial point-cloud scan aesthetic transitioning between solid reality and dots.

### D. Environment, Physical Geography & Prop Continuity
Quiet misty wooden lake pier rendered half in photoreal wood, half in crisp floating scan points. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 35mm lateral dolly gliding past boundary between solid world and floating dots

### F. Lighting
Cool misty dawn light contrasting luminous cyan-white spatial scan points

### G. Motion, Physics & Action Timing
Photoreal misty wooden pier stretches quietly toward calm morning lake. As camera passes a solitary figure, background pier dissolves gracefully into drifting scan dots.

### H. Audio
Soft lap of lake water yielding to delicate granular synth shimmer.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
messy random confetti noise, distorted face geometry, harsh flat overlay

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 10s / 10s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by LiDAR point-cloud narrative cinema observed on Vimeo, 2026-03. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

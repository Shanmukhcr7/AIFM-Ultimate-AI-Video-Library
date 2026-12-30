# CG-058: 3D Sleek White Android Chess Move

Category: 3D Animation and CGI
Subcategory: Scientific & Tech 3D
Concept ID: CG-058
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: AI & robotics news channels, tech essayists
Recommended Platform: YouTube Shorts / LinkedIn
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Elevated AI-and-robotics B-roll replacing cliché glowing blue brain holograms with tactile hardware.

## Visual Hook

Articulated ceramic robotic fingers delicately lift a frosted glass knight into decisive check.

## Creative Objective

Teach realistic multi-joint robotic finger articulation gripping delicate glass cleanly.

## Why This Concept Works

Tactile white ceramic robotics CGI commands high credibility in tech journalism.

## Required References

- `@PRODUCT_REFERENCE` (required): Articulated matte-white ceramic-and-carbon robotic hand lifting sleek glass chess knight cleanly.
- `@LOCATION_REFERENCE` (required): Minimalist sunlit modern tech lab frosted glass table.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist sunlit modern tech lab frosted glass table.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Articulated matte-white ceramic-and-carbon robotic hand lifting sleek glass chess knight cleanly.)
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
Articulated matte-white robotic fingers hover steadily above frosted glass chess pieces.

Scene 2 (5–10s):
Duration: 5 seconds.
Fingers close with whisper-quiet precision lifting knight smoothly onto forward square.

## Main Production Prompt

### A. Video Objective
Teach realistic multi-joint robotic finger articulation gripping delicate glass cleanly.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Articulated matte-white ceramic-and-carbon robotic hand lifting sleek glass chess knight cleanly..

### D. Environment, Physical Geography & Prop Continuity
Minimalist sunlit modern tech lab frosted glass table.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm shallow studio close-up gliding smoothly alongside articulated robotic wrist.

### F. Lighting
Clean bright architectural daylight glinting off matte white ceramic plates and frosted glass.

### G. Motion, Physics & Action Timing
Articulated matte-white robotic fingers hover steadily above frosted glass chess pieces. Fingers close with whisper-quiet precision lifting knight smoothly onto forward square.

### H. Audio
Ultra-clean subtle precision micro-servo hum, crisp soft glass-on-glass *TAP*.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Terminator rusty killer skeleton claw, glowing blue laser eyes, six-fingered robot hand, watermark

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

- Inspired by Inspired by modern robotics-keynote CGI B-roll (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

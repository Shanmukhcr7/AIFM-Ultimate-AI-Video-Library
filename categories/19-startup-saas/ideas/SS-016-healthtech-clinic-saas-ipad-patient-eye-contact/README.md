# SS-016: Ambient Clinical AI Scribe Doctor-Patient Eye Contact

Category: Startup and SaaS Commercials
Subcategory: HealthTech AI SaaS
Concept ID: SS-016
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video + Reference-to-Video
Target Audience: Private clinics, physician groups, hospital CMIOs
Recommended Platform: LinkedIn, YouTube
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Highlight how ambient clinical AI restores human connection in medicine.

## Visual Hook

Doctor closing their laptop completely to look the patient directly in the eye while notes write themselves quietly.

## Creative Objective

Sell AI medical scribing SaaS to burnt-out physicians and clinic networks.

## Why This Concept Works

Closing the laptop is the single strongest visual metaphor for curing physician screen fatigue.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A warm 41-year-old family physician sitting facing a smiling patient, hands relaxed in lap (no keyboard barrier).
- `@PRODUCT_REFERENCE` (required): Small sleek smartphone resting quietly face-up on oak side table capturing clinical notes passively.
- `@LOCATION_REFERENCE` (required): Warm sunlit modern medical exam room with soft oak shelving and calming green plant.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A warm 41-year-old family physician sitting facing a smiling patient, hands relaxed in lap (no keyboard barrier).)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit modern medical exam room with soft oak shelving and calming green plant.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Small sleek smartphone resting quietly face-up on oak side table capturing clinical notes passively.)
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
Physician gently closes laptop lid and turns their chair squarely toward the patient.

Scene 2 (7–15s):
Duration: 8 seconds.
Both converse warmly with genuine eye contact while the quiet phone records cleanly beside.

## Main Production Prompt

### A. Video Objective
Sell AI medical scribing SaaS to burnt-out physicians and clinic networks.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A warm 41-year-old family physician sitting facing a smiling patient, hands relaxed in lap (no keyboard barrier).. Small sleek smartphone resting quietly face-up on oak side table capturing clinical notes passively..

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit modern medical exam room with soft oak shelving and calming green plant.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Gentle 50mm arc from the quiet phone on the oak table up to warm eye-to-eye clinical conversation.

### F. Lighting
Soft warm natural window light creating reassuring, unhurried clinical warmth.

### G. Motion, Physics & Action Timing
Physician gently closes laptop lid and turns their chair squarely toward the patient. Both converse warmly with genuine eye contact while the quiet phone records cleanly beside.

### H. Audio
Soft laptop close click, calm reassuring conversational murmur, tranquil room tone.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
floating glowing medical holograms, uncanny smiles, distorted faces, watermark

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

- Inspired by Inspired by ambient clinical AI SaaS films on LinkedIn & YouTube (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

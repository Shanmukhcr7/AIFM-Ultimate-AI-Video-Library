# SS-064: AI Study Copilot Late-Night Calculus Breakthrough

Category: Startup and SaaS Commercials
Subcategory: Consumer EdTech SaaS
Concept ID: SS-064
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video + Reference-to-Video
Target Audience: College & high-school students, parents
Recommended Platform: TikTok, YouTube Shorts, Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Position AI tutoring as patient Socratic step-by-step understanding, not cheating.

## Visual Hook

Furrowed brow melting into an authentic relieved 'oh, I get it now!' smile at 11 PM.

## Creative Objective

Drive student and parent subscriptions for AI study assistant SaaS.

## Why This Concept Works

Genuine emotional 'aha!' relief builds trust with both students and parents.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A focused 20-year-old student in cozy hoodie leaning over a paper notebook and tablet, shifting from puzzled to relieved smile.
- `@PRODUCT_REFERENCE` (required): Sleek tablet showing a clean step-by-step geometric curve hint beside handwritten notebook.
- `@LOCATION_REFERENCE` (required): Warm late-night wooden study desk with gooseneck brass lamp and mug of tea.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A focused 20-year-old student in cozy hoodie leaning over a paper notebook and tablet, shifting from puzzled to relieved smile.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm late-night wooden study desk with gooseneck brass lamp and mug of tea.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek tablet showing a clean step-by-step geometric curve hint beside handwritten notebook.)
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
Student pauses pencil thoughtfully over a notebook step, tapping one hint button on tablet.

Scene 2 (7–15s):
Duration: 8 seconds.
Clean step visual clarifies the concept; student lights up, nodding and writing confidently.

## Main Production Prompt

### A. Video Objective
Drive student and parent subscriptions for AI study assistant SaaS.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A focused 20-year-old student in cozy hoodie leaning over a paper notebook and tablet, shifting from puzzled to relieved smile.. Sleek tablet showing a clean step-by-step geometric curve hint beside handwritten notebook..

### D. Environment, Physical Geography & Prop Continuity
Warm late-night wooden study desk with gooseneck brass lamp and mug of tea.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 50mm arc from handwritten notebook equations up to student's warm relieved face.

### F. Lighting
Warm cozy brass desk lamp key light with soft cool midnight window ambient.

### G. Motion, Physics & Action Timing
Student pauses pencil thoughtfully over a notebook step, tapping one hint button on tablet. Clean step visual clarifies the concept; student lights up, nodding and writing confidently.

### H. Audio
Soft pencil-on-paper scratch, subtle gentle tablet tap, quiet night study ambiance.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
garbled fake math gibberish, uncanny smile, extra fingers, watermark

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

- Inspired by Inspired by Khanmigo/EdTech AI study reels on TikTok & YouTube (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

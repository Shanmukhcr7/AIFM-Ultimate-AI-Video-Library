# MV-093: Personalized Library Study Resolve

Category: Motivational Videos
Subcategory: Personalized Motivation
Concept ID: MV-093
Duration: 15 seconds
Difficulty: Advanced
Format: Reference-to-Video
Target Audience: Students, educators, AIFM creators
Recommended Platform: YouTube Shorts / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Personalized student-encouragement clip starring @PERSON_REFERENCE speaking directly to aspirants.

## Visual Hook

@PERSON_REFERENCE closes the thick textbook calmly after hours of work and delivers @VOICE_REFERENCE encouragement.

## Creative Objective

Teach warm emerald-lamp skin accuracy and natural lip-sync for educational mentors.

## Why This Concept Works

Mentors and study-tube creators use personal library clips for high-trust advice.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Creator likeness (@PERSON_REFERENCE) seated at grand oak library table closing thick hardcover after long study.
- `@PRODUCT_REFERENCE` (required): Thick hardcover study volume (@PRODUCT_REFERENCE) and brass desk lamp.
- `@LOCATION_REFERENCE` (required): Grand wood-paneled university reading hall (@LOCATION_REFERENCE) glowing warm at night.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator likeness (@PERSON_REFERENCE) seated at grand oak library table closing thick hardcover after long study.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Grand wood-paneled university reading hall (@LOCATION_REFERENCE) glowing warm at night.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Thick hardcover study volume (@PRODUCT_REFERENCE) and brass desk lamp.)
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
@PERSON_REFERENCE writes final crisp line in notebook beside stacked textbooks.

Scene 2 (7–15s):
Duration: 8 seconds.
Closes hardcover calmly, looks straight into lens, and delivers encouraging @VOICE_REFERENCE guidance.

## Main Production Prompt

### A. Video Objective
Teach warm emerald-lamp skin accuracy and natural lip-sync for educational mentors.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Creator likeness (@PERSON_REFERENCE) seated at grand oak library table closing thick hardcover after long study.. Thick hardcover study volume (@PRODUCT_REFERENCE) and brass desk lamp..

### D. Environment, Physical Geography & Prop Continuity
Grand wood-paneled university reading hall (@LOCATION_REFERENCE) glowing warm at night.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm slow push across oak study desk tightening smoothly onto @PERSON_REFERENCE.

### F. Lighting
Warm 2700K emerald banker's lamp glow illuminating face against shadowy book stacks.

### G. Motion, Physics & Action Timing
@PERSON_REFERENCE writes final crisp line in notebook beside stacked textbooks. Closes hardcover calmly, looks straight into lens, and delivers encouraging @VOICE_REFERENCE guidance.

### H. Audio
Soft heavy book close thud, quiet hall hush, warm clear @VOICE_REFERENCE speech.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
robotic unblinking stare, identity drift on @PERSON_REFERENCE, garbled text, watermark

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

- Inspired by AIFM personalized study-mentor workflow (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# EH-001: Monsoon Bus Stop Father Giving His Only Umbrella

Category: Emotional and Heart-Touching Stories
Subcategory: Parental Sacrifice
Concept ID: EH-001
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Family & Indian/global emotional viewers
Recommended Platform: Instagram Reels, YouTube Shorts, TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Show quiet everyday parental love without a single word of dialogue.

## Visual Hook

Half of a father's shoulder completely soaked dark with rain so his child's yellow backpack stays dry.

## Creative Objective

Create a deeply relatable emotional short grounded in quiet physical sacrifice.

## Why This Concept Works

The lopsided umbrella tilt is an instant visual shorthand for unspoken parental care.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A middle-aged father in damp office shirt holding a single black umbrella over his 8-year-old daughter while letting rain soak his own shoulder.
- `@PRODUCT_REFERENCE` (required): Worn black folding umbrella and child's bright yellow school backpack.
- `@LOCATION_REFERENCE` (required): Rain-drenched evening city bus shelter with blurred warm traffic lights.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A middle-aged father in damp office shirt holding a single black umbrella over his 8-year-old daughter while letting rain soak his own shoulder.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Rain-drenched evening city bus shelter with blurred warm traffic lights.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Worn black folding umbrella and child's bright yellow school backpack.)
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
Father tilts black umbrella deliberately over his daughter's head, leaving his right arm exposed to heavy rain.

Scene 2 (7–15s):
Duration: 8 seconds.
Daughter notices his wet sleeve, reaches up silently, and pulls umbrella slightly back toward him.

## Main Production Prompt

### A. Video Objective
Create a deeply relatable emotional short grounded in quiet physical sacrifice.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A middle-aged father in damp office shirt holding a single black umbrella over his 8-year-old daughter while letting rain soak his own shoulder.. Worn black folding umbrella and child's bright yellow school backpack..

### D. Environment, Physical Geography & Prop Continuity
Rain-drenched evening city bus shelter with blurred warm traffic lights.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 50mm push-in from the dry sheltered child up to father's soaked shoulder and gentle smile.

### F. Lighting
Cool blue monsoon rain light warmed softly by passing amber headlights and bus-stop glow.

### G. Motion, Physics & Action Timing
Father tilts black umbrella deliberately over his daughter's head, leaving his right arm exposed to heavy rain. Daughter notices his wet sleeve, reaches up silently, and pulls umbrella slightly back toward him.

### H. Audio
Steady heavy rain drumming on umbrella cloth, distant bus splash, quiet tender breath.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
over-acted crying, distorted umbrella ribs, extra fingers, watermark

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

- Inspired by Inspired by viral parental-love shorts on YouTube Shorts & Instagram (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

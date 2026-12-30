# CS-048: Empty Concert Hall Grand Piano Rain Improvisation

Category: Cinematic Storytelling
Subcategory: Musical Drama
Concept ID: CS-048
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Classical & indie cinema lovers
Recommended Platform: YouTube, Vimeo
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Fuse tactile piano finger motion with sweeping empty-hall architectural solitude.

## Visual Hook

Mirror-glossy ebony piano lid reflecting silver window rain as fingers cascade across ivory keys.

## Creative Objective

Teach glossy ebony surface reflection and emotional finger-to-wide crane pacing.

## Why This Concept Works

Glossy piano reflections of rain-streaked windows look breathtaking.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A 30-year-old pianist in dark linen shirt playing fluidly with closed eyes on an empty sunlit stage.
- `@PRODUCT_REFERENCE` (required): Polished black Steinway concert grand piano reflecting tall arched windows.
- `@LOCATION_REFERENCE` (required): Vast empty wooden concert hall while silver afternoon rain streaks tall arched windows.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A 30-year-old pianist in dark linen shirt playing fluidly with closed eyes on an empty sunlit stage.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Vast empty wooden concert hall while silver afternoon rain streaks tall arched windows.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Polished black Steinway concert grand piano reflecting tall arched windows.)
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
Expressive hands glide effortlessly across polished ivory keys reflected in black lacquer.

Scene 2 (7–15s):
Duration: 8 seconds.
Camera pulls smoothly backward revealing the solitary pianist filling the grand wooden hall.

## Main Production Prompt

### A. Video Objective
Teach glossy ebony surface reflection and emotional finger-to-wide crane pacing.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A 30-year-old pianist in dark linen shirt playing fluidly with closed eyes on an empty sunlit stage.. Polished black Steinway concert grand piano reflecting tall arched windows..

### D. Environment, Physical Geography & Prop Continuity
Vast empty wooden concert hall while silver afternoon rain streaks tall arched windows.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 50mm glide along ivory keys rising cleanly into a wide empty-hall crane pullback.

### F. Lighting
Cool silver rainy window light reflecting crisply across glossy black piano lid.

### G. Motion, Physics & Action Timing
Expressive hands glide effortlessly across polished ivory keys reflected in black lacquer. Camera pulls smoothly backward revealing the solitary pianist filling the grand wooden hall.

### H. Audio
Lush resonant grand piano arpeggio echoing naturally inside vast timber hall.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
warped double piano keys, extra fingers, flickering reflections, watermark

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

- Inspired by Inspired by concert-hall short films on Vimeo (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

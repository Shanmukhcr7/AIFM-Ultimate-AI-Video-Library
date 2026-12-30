# MV-075: Working Parent Night Lamp Study

Category: Motivational Videos
Subcategory: Daily Hustle
Concept ID: MV-075
Duration: 20 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Adult learners, working parents, inspiring life stories
Recommended Platform: YouTube Shorts / Facebook Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Never too late to build your own future: studying quietly after caring for everyone else all day.

## Visual Hook

When the house finally goes quiet at 11 PM, one tired parent opens their own textbook.

## Creative Objective

Teach heartfelt domestic storytelling through subtle foreground toy-to-textbook detail.

## Why This Concept Works

Working-parent determination moves millions across Facebook and YouTube Shorts.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Tired parent in cozy sweater (@PERSON_REFERENCE) quietly opening textbook at kitchen table after kids' toys sit put away.
- `@PRODUCT_REFERENCE` (required): Open textbook beside small wooden toy blocks resting neatly on kitchen counter.
- `@LOCATION_REFERENCE` (required): Quiet darkened family kitchen table lit by one small warm pendant bulb at 11 PM.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Tired parent in cozy sweater (@PERSON_REFERENCE) quietly opening textbook at kitchen table after kids' toys sit put away.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet darkened family kitchen table lit by one small warm pendant bulb at 11 PM.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Open textbook beside small wooden toy blocks resting neatly on kitchen counter.)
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
Camera glides past neatly tidied wooden blocks toward quiet figure rubbing tired neck.

Scene 2 (10–20s):
Duration: 10 seconds.
Takes steady sip of warm tea, opens textbook decisively, and begins highlighting with quiet proud smile.

## Main Production Prompt

### A. Video Objective
Teach heartfelt domestic storytelling through subtle foreground toy-to-textbook detail.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Tired parent in cozy sweater (@PERSON_REFERENCE) quietly opening textbook at kitchen table after kids' toys sit put away.. Open textbook beside small wooden toy blocks resting neatly on kitchen counter..

### D. Environment, Physical Geography & Prop Continuity
Quiet darkened family kitchen table lit by one small warm pendant bulb at 11 PM.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm gentle push past neatly stacked toy blocks onto determined tired face over textbook.

### F. Lighting
Warm cozy 2600K single kitchen table pendant glowing softly in silent dark room.

### G. Motion, Physics & Action Timing
Camera glides past neatly tidied wooden blocks toward quiet figure rubbing tired neck. Takes steady sip of warm tea, opens textbook decisively, and begins highlighting with quiet proud smile.

### H. Audio
Deep quiet nighttime house hum, soft book spine creak, gentle highlighter glide.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
messy horror dark kitchen, garbled book text, uncanny tired zombie eyes, watermark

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

- Inspired by Inspired by adult-learner & parent resilience shorts (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# EH-050: Windowsill Glass Jar Bean Sprout Morning Wonder

Category: Emotional and Heart-Touching Stories
Subcategory: Simple Childhood Joy
Concept ID: EH-050
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Families, parents, gentle story viewers
Recommended Platform: Instagram Reels, TikTok, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Capture quiet pure morning wonder over a simple school science jar.

## Visual Hook

Morning pajama tiptoes rushing straight to the windowsill to discover your first tiny green sprout.

## Creative Objective

Teach bright backlit macro sprout detail and childlike awe.

## Why This Concept Works

Every adult remembers checking their bean-in-a-jar before breakfast.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A sleepy 6-year-old girl in pajamas tiptoeing to a sunny windowsill and gasping softly at her tiny green bean sprout.
- `@PRODUCT_REFERENCE` (required): Clear glass jam jar holding damp cotton and a bright green unfurling bean shoot.
- `@LOCATION_REFERENCE` (required): Warm sunlit kitchen windowsill in crisp morning light.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A sleepy 6-year-old girl in pajamas tiptoeing to a sunny windowsill and gasping softly at her tiny green bean sprout.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit kitchen windowsill in crisp morning light.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clear glass jam jar holding damp cotton and a bright green unfurling bean shoot.)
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
Little girl steps onto wooden stool by sunny window rubbing sleepy eyes.

Scene 2 (5–10s):
Duration: 5 seconds.
She spots the bright green unfurled shoot inside the glass jar and beams in pure silent delight.

## Main Production Prompt

### A. Video Objective
Teach bright backlit macro sprout detail and childlike awe.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A sleepy 6-year-old girl in pajamas tiptoeing to a sunny windowsill and gasping softly at her tiny green bean sprout.. Clear glass jam jar holding damp cotton and a bright green unfurling bean shoot..

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit kitchen windowsill in crisp morning light.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 50mm side push-in from tiny green backlit sprout to child's delighted morning eyes.

### F. Lighting
Bright golden 7 AM sunlight streaming through kitchen glass onto glowing green shoot.

### G. Motion, Physics & Action Timing
Little girl steps onto wooden stool by sunny window rubbing sleepy eyes. She spots the bright green unfurled shoot inside the glass jar and beams in pure silent delight.

### H. Audio
Soft bare feet on wood, gentle amazed gasp, cheerful morning birdsong.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
giant beanstalk monster explosion, distorted child face, extra fingers, watermark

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

- Inspired by Inspired by nostalgic childhood-wonder shorts on Instagram (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

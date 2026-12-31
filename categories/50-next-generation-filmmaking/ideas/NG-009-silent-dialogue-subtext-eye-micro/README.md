# NG-009: Micro-Expression Subtext Study

Category: Experimental and Next-Generation AI Filmmaking
Subcategory: AI Acting & Emotional Realism
Concept ID: NG-009
Duration: 20 seconds
Difficulty: Advanced
Format: Personalised (@PERSON_REFERENCE + @VOICE_REFERENCE)
Target Audience: Narrative AI filmmakers and acting coaches
Recommended Platform: Vimeo / YouTube
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Prove AI characters can carry quiet dramatic subtext through restrained micro-direction.

## Visual Hook

Not a single shouted word—just a tiny 1-second blink and jaw shift that breaks the scene open.

## Creative Objective

Train AIFM students to prompt subtle human restraint rather than melodramatic mugging.

## Why This Concept Works

Restraint and blinking cadence separate real cinema from uncanny AI overacting.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Close-up actor in dimly lit diner booth shifting subtly from polite composure to quiet realization
- `@PRODUCT_REFERENCE` (required): Subtle ocular micro-expressions and breath-paced AI performance direction
- `@LOCATION_REFERENCE` (required): Rain-streaked midnight booth illuminated by cool neon window sign and warm table bulb
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Close-up actor in dimly lit diner booth shifting subtly from polite composure to quiet realization)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Rain-streaked midnight booth illuminated by cool neon window sign and warm table bulb)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Subtle ocular micro-expressions and breath-paced AI performance direction)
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
Actor listens quietly across the booth, fingers tapping lightly on a porcelain saucer.

Scene 2 (10–20s):
Duration: 10 seconds.
Their gaze drops briefly, jaw tightens almost imperceptibly, before delivering one quiet line.

## Main Production Prompt

### A. Video Objective
Train AIFM students to prompt subtle human restraint rather than melodramatic mugging.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Close-up actor in dimly lit diner booth shifting subtly from polite composure to quiet realization. Subtle ocular micro-expressions and breath-paced AI performance direction.

### D. Environment, Physical Geography & Prop Continuity
Rain-streaked midnight booth illuminated by cool neon window sign and warm table bulb. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Locked 85mm shallow-DOF close-up holding steady on actor's eyes

### F. Lighting
Classic Wong Kar-wai inspired green-amber diner spill across wet cheek contour

### G. Motion, Physics & Action Timing
Actor listens quietly across the booth, fingers tapping lightly on a porcelain saucer. Their gaze drops briefly, jaw tightens almost imperceptibly, before delivering one quiet line.

### H. Audio
Distant rain on diner glass, faint refrigerator hum, intimate quiet voice (@VOICE_REFERENCE).

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
exaggerated cartoon eyebrows, robotic rapid blinking, plastic skin smoothing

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

- Inspired by Subtle AI micro-acting techniques discussed on AI Filmmaker Guild, 2026-07. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

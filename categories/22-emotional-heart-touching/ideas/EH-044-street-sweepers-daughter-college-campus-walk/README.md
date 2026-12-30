# EH-044: Working Father Walking Daughter Through University Gates

Category: Emotional and Heart-Touching Stories
Subcategory: Generational Sacrifice Payoff
Concept ID: EH-044
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Families, Indian & global aspirational viewers
Recommended Platform: YouTube, Instagram Reels, LinkedIn
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Honor quiet blue-collar parental sacrifice unlocking generational education.

## Visual Hook

Simple calloused hands adjusting his daughter's backpack straps beneath the university archway he dreamed of.

## Creative Objective

Teach humble proud posture and grand sunlit archway perspective.

## Why This Concept Works

First-generation university walk-ins carry profound emotional weight worldwide.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A humble proud 52-year-old father in simple faded cotton shirt walking nervously beside his confident college-freshman daughter.
- `@PRODUCT_REFERENCE` (required): New canvas backpack and worn leather sandals walking side-by-side.
- `@LOCATION_REFERENCE` (required): Grand sunlit stone university archway and green quad.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A humble proud 52-year-old father in simple faded cotton shirt walking nervously beside his confident college-freshman daughter.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Grand sunlit stone university archway and green quad.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (New canvas backpack and worn leather sandals walking side-by-side.)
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
Father pauses slightly overwhelmed at grand university gates; daughter slips her hand gently into his.

Scene 2 (7–15s):
Duration: 8 seconds.
Father smiles proudly smoothing her backpack strap as both step forward into bright campus quad.

## Main Production Prompt

### A. Video Objective
Teach humble proud posture and grand sunlit archway perspective.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A humble proud 52-year-old father in simple faded cotton shirt walking nervously beside his confident college-freshman daughter.. New canvas backpack and worn leather sandals walking side-by-side..

### D. Environment, Physical Geography & Prop Continuity
Grand sunlit stone university archway and green quad.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 35mm Steadicam lead backing ahead of father and daughter walking beneath stone arch.

### F. Lighting
Warm golden morning sun pouring cleanly across sandstone archway.

### G. Motion, Physics & Action Timing
Father pauses slightly overwhelmed at grand university gates; daughter slips her hand gently into his. Father smiles proudly smoothing her backpack strap as both step forward into bright campus quad.

### H. Audio
Gentle campus bell chime, warm footsteps on stone, quiet proud exhale.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
condescending misery exaggeration, distorted faces, extra fingers, watermark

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

- Inspired by Inspired by first-gen college drop-off reels on YouTube & LinkedIn (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

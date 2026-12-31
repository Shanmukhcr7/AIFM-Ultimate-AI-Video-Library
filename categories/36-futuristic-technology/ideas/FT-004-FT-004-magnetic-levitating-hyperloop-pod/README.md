# FT-004: Maglev Glass Tube Bullet Pod Launch

Category: Futuristic Technology Videos
Subcategory: Future Mobility
Concept ID: FT-004
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Mega-infrastructure & engineering channels
Recommended Platform: YouTube Shorts / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Clean futuristic intercity transit visualization emphasizing effortless magnetic speed.

## Visual Hook

Zero wheels, zero friction—a silver maglev pod accelerates silently down an ocean glass tube.

## Creative Objective

Teach crisp magnetic levitation gap beneath gleaming aerodynamic pod inside curved glass.

## Why This Concept Works

Clean maglev transit concepts capture engineering and sci-fi imagination.

## Required References

- `@PRODUCT_REFERENCE` (required): Aerodynamic silver bullet maglev pod gliding silently inside transparent sunlit coastal tube.
- `@LOCATION_REFERENCE` (required): Sweeping futuristic elevated glass transit tube curving across turquoise bay.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sweeping futuristic elevated glass transit tube curving across turquoise bay.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Aerodynamic silver bullet maglev pod gliding silently inside transparent sunlit coastal tube.)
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
Sleek silver aerodynamic pod hovers silently millimeters above glowing cyan magnetic guideway.

Scene 2 (7–15s):
Duration: 8 seconds.
Accelerates effortlessly forward blurring scenic ocean bay outside curved glass panels.

## Main Production Prompt

### A. Video Objective
Teach crisp magnetic levitation gap beneath gleaming aerodynamic pod inside curved glass.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Aerodynamic silver bullet maglev pod gliding silently inside transparent sunlit coastal tube..

### D. Environment, Physical Geography & Prop Continuity
Sweeping futuristic elevated glass transit tube curving across turquoise bay.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm high-speed parallel drone follow racing smoothly alongside transparent glass tube.

### F. Lighting
Bright coastal morning sunlight glinting sharply along curved glass ribs and silver hull.

### G. Motion, Physics & Action Timing
Sleek silver aerodynamic pod hovers silently millimeters above glowing cyan magnetic guideway. Accelerates effortlessly forward blurring scenic ocean bay outside curved glass panels.

### H. Audio
Deep smooth magnetic induction *HUUUM* rising cleanly in pitch as pod streaks past.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
derailing fiery train wreck, dark rusty dirty subway, warped glass rings, watermark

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

- Inspired by Inspired by futuristic maglev coastal transit concepts (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

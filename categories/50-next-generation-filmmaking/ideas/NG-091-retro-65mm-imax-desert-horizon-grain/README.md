# NG-091: 70mm VistaVision Film Emulation

Category: Experimental and Next-Generation AI Filmmaking
Subcategory: Experimental Optics & Color
Concept ID: NG-091
Duration: 20 seconds
Difficulty: Beginner
Format: Text-to-Video / Personalised (@PERSON_REFERENCE)
Target Audience: Cinematographers, directors, and film purists
Recommended Platform: Vimeo / YouTube
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Teach AIFM creators how photochemical 65mm emulation delivers effortless theatrical grandeur.

## Visual Hook

Zero digital sharpening—just rich photochemical 65mm dynamic range across colossal canyon spires.

## Creative Objective

Elevate travel films and epic narratives beyond crisp sterile digital AI looks.

## Why This Concept Works

True large-format film roll-off gives highlights and shadows unmistakable cinema authority.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Solitary traveler standing beside vintage Land Rover overlooking monumental red canyon
- `@PRODUCT_REFERENCE` (required): Authentic large-format 65mm celluloid color science, fine grain, and deep dynamic range
- `@LOCATION_REFERENCE` (required): Monumental Wadi Rum / Monument Valley scale red sandstone spires at golden hour
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Solitary traveler standing beside vintage Land Rover overlooking monumental red canyon)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Monumental Wadi Rum / Monument Valley scale red sandstone spires at golden hour)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Authentic large-format 65mm celluloid color science, fine grain, and deep dynamic range)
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
Traveler stands tiny beside dusty vintage rover gazing across sweeping red sandstone valley.

Scene 2 (10–20s):
Duration: 10 seconds.
Grand aerial-smooth drift reveals endless sunlit mesas stretching to crisp atmospheric haze.

## Main Production Prompt

### A. Video Objective
Elevate travel films and epic narratives beyond crisp sterile digital AI looks.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Solitary traveler standing beside vintage Land Rover overlooking monumental red canyon. Authentic large-format 65mm celluloid color science, fine grain, and deep dynamic range.

### D. Environment, Physical Geography & Prop Continuity
Monumental Wadi Rum / Monument Valley scale red sandstone spires at golden hour. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Grand 28mm helicopter-smooth lateral sweep across monumental desert horizon

### F. Lighting
Rich warm golden-hour sunlight with gentle creamy highlight roll-off and deep canyon blues

### G. Motion, Physics & Action Timing
Traveler stands tiny beside dusty vintage rover gazing across sweeping red sandstone valley. Grand aerial-smooth drift reveals endless sunlit mesas stretching to crisp atmospheric haze.

### H. Audio
Sweeping desert canyon wind, warm low brass orchestral swell.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
oversharpened HDR halo, plastic digital sky, flickering film grain noise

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

- Inspired by 65mm photochemical AI emulation guides observed on cinematography forums, 2026-06. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

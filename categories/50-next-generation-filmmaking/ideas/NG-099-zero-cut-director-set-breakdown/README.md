# NG-099: Behind-the-Lens Virtual Stage Reveal

Category: Experimental and Next-Generation AI Filmmaking
Subcategory: Multi-Shot Narrative Pipelines
Concept ID: NG-099
Duration: 20 seconds
Difficulty: Intermediate
Format: Image-to-Video Pull-Back
Target Audience: AI directors, film students, and virtual production crews
Recommended Platform: YouTube / LinkedIn / Vimeo
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Celebrate virtual production craft and teach creators framing awareness.

## Visual Hook

Camera pulls smoothly back from a snowy mountain cabin—revealing it was an LED soundstage all along.

## Creative Objective

Create clever meta-intros for AIFM tutorials, production studios, and film reels.

## Why This Concept Works

Pull-back stage reveals never fail to delight creative and technical audiences.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Protagonist standing inside snowy pine cabin pulling back to reveal studio LED volume stage
- `@PRODUCT_REFERENCE` (required): Dramatic pull-back from intimate snowy drama into sleek LED-volume production stage
- `@LOCATION_REFERENCE` (required): Cozy snowy cabin interior pulling steadily out past cameras and crew onto black studio floor
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Protagonist standing inside snowy pine cabin pulling back to reveal studio LED volume stage)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Cozy snowy cabin interior pulling steadily out past cameras and crew onto black studio floor)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Dramatic pull-back from intimate snowy drama into sleek LED-volume production stage)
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
Tight 50mm drama shot inside cozy timber cabin with snow falling outside window.

Scene 2 (10–20s):
Duration: 10 seconds.
Camera pulls smoothly backward past matte box, lighting stands, and curved LED stage.

## Main Production Prompt

### A. Video Objective
Create clever meta-intros for AIFM tutorials, production studios, and film reels.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Protagonist standing inside snowy pine cabin pulling back to reveal studio LED volume stage. Dramatic pull-back from intimate snowy drama into sleek LED-volume production stage.

### D. Environment, Physical Geography & Prop Continuity
Cozy snowy cabin interior pulling steadily out past cameras and crew onto black studio floor. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Continuous 28mm backward crane pull-out clearing cabin window frame into wide dark stage

### F. Lighting
Warm snowy cabin glow contrasting cool blue LED-volume rig and overhead studio trusses

### G. Motion, Physics & Action Timing
Tight 50mm drama shot inside cozy timber cabin with snow falling outside window. Camera pulls smoothly backward past matte box, lighting stands, and curved LED stage.

### H. Audio
Intimate crackling cabin fire fading smoothly into quiet soundstage crew murmur and shutter.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
warped camera rig geometry, floating cables, flickering LED wall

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

- Inspired by Meta soundstage pull-back reveals observed on LinkedIn and Vimeo, 2026-06. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

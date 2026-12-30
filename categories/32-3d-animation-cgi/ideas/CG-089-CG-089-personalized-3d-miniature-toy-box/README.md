# CG-089: Personalized 3D Collectible Toy Box

Category: 3D Animation and CGI
Subcategory: Personalized 3D CGI
Concept ID: CG-089
Duration: 10 seconds
Difficulty: Advanced
Format: Reference-to-Video
Target Audience: Creators, playful personal brands, AIFM students
Recommended Platform: Instagram Reels / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Viral collectible-action-figure 3D trend personalized with @PERSON_REFERENCE and @VOICE_REFERENCE.

## Visual Hook

A glossy collectible 3D vinyl figurine of @PERSON_REFERENCE hops straight out of its collector box.

## Creative Objective

Teach appealing glossy vinyl-toy subsurface shader while keeping @PERSON_REFERENCE recognizable.

## Why This Concept Works

Collectible toy-box 3D trends repeatedly go viral across Instagram and LinkedIn.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Cute glossy vinyl-toy 3D figurine modeled directly on @PERSON_REFERENCE signature look and @OUTFIT_REFERENCE.
- `@PRODUCT_REFERENCE` (required): Collector blister-window toy box with glossy vinyl figurine stepping out alive.
- `@LOCATION_REFERENCE` (required): Bright sunlit studio shelf (@LOCATION_REFERENCE).
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Cute glossy vinyl-toy 3D figurine modeled directly on @PERSON_REFERENCE signature look and @OUTFIT_REFERENCE.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright sunlit studio shelf (@LOCATION_REFERENCE).)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Collector blister-window toy box with glossy vinyl figurine stepping out alive.)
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
Collectible @PERSON_REFERENCE vinyl figure stands poised inside colorful collector box.

Scene 2 (5–10s):
Duration: 5 seconds.
Taps clear plastic flap open, hops cheerfully onto wooden shelf, and speaks upbeat @VOICE_REFERENCE line.

## Main Production Prompt

### A. Video Objective
Teach appealing glossy vinyl-toy subsurface shader while keeping @PERSON_REFERENCE recognizable.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Cute glossy vinyl-toy 3D figurine modeled directly on @PERSON_REFERENCE signature look and @OUTFIT_REFERENCE.. Collector blister-window toy box with glossy vinyl figurine stepping out alive..

### D. Environment, Physical Geography & Prop Continuity
Bright sunlit studio shelf (@LOCATION_REFERENCE).. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm crisp studio shelf push watching tiny vinyl @PERSON_REFERENCE step forward.

### F. Lighting
Bright crisp product-studio softboxes gleaming off glossy vinyl head and plastic window.

### G. Motion, Physics & Action Timing
Collectible @PERSON_REFERENCE vinyl figure stands poised inside colorful collector box. Taps clear plastic flap open, hops cheerfully onto wooden shelf, and speaks upbeat @VOICE_REFERENCE line.

### H. Audio
Crisp plastic box flap *POP!*, cute vinyl foot tap, playful @VOICE_REFERENCE greeting.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
creepy realistic porcelain horror doll, garbled ugly box text walls, melting vinyl, watermark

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

- Inspired by AIFM personalized collectible-toy 3D trend workflow (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

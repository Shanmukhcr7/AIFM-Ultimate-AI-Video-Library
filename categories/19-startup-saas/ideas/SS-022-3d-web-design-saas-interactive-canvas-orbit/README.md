# SS-022: Browser 3D Design SaaS Real-Time Glass Render

Category: Startup and SaaS Commercials
Subcategory: Creative Web SaaS
Concept ID: SS-022
Duration: 10 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Web designers, interactive agencies, indie makers
Recommended Platform: X/Twitter, YouTube, Dribbble
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Prove browser-native 3D rendering speed and tactile smoothness in 10 seconds.

## Visual Hook

Smooth mouse drag orbiting a real-time refractive glass sculpture directly inside a clean web browser.

## Creative Objective

Attract web designers wanting interactive 3D without heavy desktop suites.

## Why This Concept Works

Real-time glass refraction controlled effortlessly by a mouse drag sells capability instantly.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Designer's hand guiding a sleek wireless mouse smoothly across a wool desk mat.
- `@PRODUCT_REFERENCE` (required): Crisp 4K display showing a sculptural translucent glass sphere rotating smoothly in a browser viewport.
- `@LOCATION_REFERENCE` (required): Clean minimalist dark-slate design studio desk with warm task lamp.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Designer's hand guiding a sleek wireless mouse smoothly across a wool desk mat.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean minimalist dark-slate design studio desk with warm task lamp.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Crisp 4K display showing a sculptural translucent glass sphere rotating smoothly in a browser viewport.)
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
Hand glides sleek wireless mouse smoothly right across dark wool mat.

Scene 2 (5–10s):
Duration: 5 seconds.
Refractive iridescent glass sculpture rotates silkily in real time inside the clean dark viewport.

## Main Production Prompt

### A. Video Objective
Attract web designers wanting interactive 3D without heavy desktop suites.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Designer's hand guiding a sleek wireless mouse smoothly across a wool desk mat.. Crisp 4K display showing a sculptural translucent glass sphere rotating smoothly in a browser viewport..

### D. Environment, Physical Geography & Prop Continuity
Clean minimalist dark-slate design studio desk with warm task lamp.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 50mm arc from mouse hand to crisp 4K viewport glass refraction.

### F. Lighting
Moody slate studio ambient with bright crisp display contrast and warm desk lamp rim.

### G. Motion, Physics & Action Timing
Hand glides sleek wireless mouse smoothly right across dark wool mat. Refractive iridescent glass sculpture rotates silkily in real time inside the clean dark viewport.

### H. Audio
Silky mouse skate glide, subtle soft low synth pad swell.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
choppy laggy frame drops, garbled toolbar icons, extra fingers, watermark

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

- Inspired by Inspired by Spline/Framer browser 3D launch reels on X/Twitter (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

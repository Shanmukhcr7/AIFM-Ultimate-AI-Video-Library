# RE-041: The Smart Switchable Privacy Glass Primary Suite Transition

Category: Real Estate and Architecture Videos
Subcategory: Smart Homes & Living Tech
Concept ID: RE-041
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Luxury condo buyers and smart-home integrators aged 26–55
Recommended Platform: TikTok / Instagram Reels (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a sleek penthouse primary suite (`@LOCATION_REFERENCE`), a floor-to-ceiling frosted smart glass partition (`@PRODUCT_REFERENCE`) turns crystal clear instantaneously to unveil the soaking tub and skyline.

## Visual Hook

With zero blinds or curtains, a frosted glass bath wall turns crystal clear in one silent instant—opening straight to skyline views.

## Creative Objective

Showcase invisible smart-home privacy tech without visual clutter.

## Why This Concept Works

Instant clear-to-frosted smart glass transitions act as natural scroll-stoppers.

## Required References

- `@PRODUCT_REFERENCE` (required): Floor-to-ceiling frameless PDLC smart glass partition (`@PRODUCT_REFERENCE`) switching instantaneously from frosted milky opaque to crystal clear
- `@LOCATION_REFERENCE` (required): Sleek minimalist penthouse primary suite (`@LOCATION_REFERENCE`) linking soaking tub and skyline view
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sleek minimalist penthouse primary suite (`@LOCATION_REFERENCE`) linking soaking tub and skyline view)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Floor-to-ceiling frameless PDLC smart glass partition (`@PRODUCT_REFERENCE`) switching instantaneously from frosted milky opaque to crystal clear)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–4s):
Duration: 4 seconds.
0–4s: Smooth 28mm view of smooth frosted milky glass partition (`@PRODUCT_REFERENCE`) inside marble suite.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, glass switches cleanly to crystal clear, revealing sculptural stone tub and city horizon.

## Main Production Prompt

### A. Video Objective
Showcase invisible smart-home privacy tech without visual clutter.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Floor-to-ceiling frameless PDLC smart glass partition (`@PRODUCT_REFERENCE`) switching instantaneously from frosted milky opaque to crystal clear.

### D. Environment, Physical Geography & Prop Continuity
Sleek minimalist penthouse primary suite (`@LOCATION_REFERENCE`) linking soaking tub and skyline view. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
28mm wide prime gliding gently forward before glass partition, 24fps.

### F. Lighting
Soft 4800K penthouse daylight glowing evenly across smooth marble and glass.

### G. Motion, Physics & Action Timing
0–4s: Smooth 28mm view of smooth frosted milky glass partition (`@PRODUCT_REFERENCE`) inside marble suite. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, glass switches cleanly to crystal clear, revealing sculptural stone tub and city horizon.

### H. Audio
Soft subtle electronic relay click and hushed suite room tone. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid messy plastic Venetian blinds, dirty smeared smudges, warped glass, or flickering frames.

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 4s / 4s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by 2026 luxury penthouse switchable smart-glass TikTok. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

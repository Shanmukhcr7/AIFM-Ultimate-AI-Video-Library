# HT-027: Midnight Woods Flashlight Catching Glowing Eyes

Category: Horror and Thriller
Subcategory: Wilderness Survival Thriller
Concept ID: HT-027
Duration: 10 seconds
Difficulty: Beginner
Format: Text-to-Video + Image-to-Video
Target Audience: Survival thriller & horror viewers
Recommended Platform: TikTok, Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Deliver The-Grey-style nocturnal wilderness encirclement dread.

## Visual Hook

Sweeping a trembling flashlight beam across dark pines — lighting up six pairs of silent glowing eyes.

## Creative Objective

Teach realistic biological tapetum-lucidum eye-shine in flashlight beam (not neon lasers).

## Why This Concept Works

Real eye-shine flashing back out of dark woods triggers instant survival fear.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Trembling gloved hand sweeping bright flashlight nervously across dark winter pines.
- `@PRODUCT_REFERENCE` (required): Bright flashlight beam catching multiple pairs of reflective pale-gold animal eyes in dark trees.
- `@LOCATION_REFERENCE` (required): Pitch-black snow-covered pine woods at midnight.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Trembling gloved hand sweeping bright flashlight nervously across dark winter pines.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Pitch-black snow-covered pine woods at midnight.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Bright flashlight beam catching multiple pairs of reflective pale-gold animal eyes in dark trees.)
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
Trembling flashlight beam sweeps frantically over snow-covered spruce trunks in dark forest.

Scene 2 (5–10s):
Duration: 5 seconds.
Beam pauses abruptly catching three pairs of pale-gold eyes reflecting motionless in pine shadows.

## Main Production Prompt

### A. Video Objective
Teach realistic biological tapetum-lucidum eye-shine in flashlight beam (not neon lasers).

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Trembling gloved hand sweeping bright flashlight nervously across dark winter pines.. Bright flashlight beam catching multiple pairs of reflective pale-gold animal eyes in dark trees..

### D. Environment, Physical Geography & Prop Continuity
Pitch-black snow-covered pine woods at midnight.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Handheld trembling 35mm POV sweeping nervously across snowy pine trunks.

### F. Lighting
Pitch-black snowy woods sliced by narrow frantic flashlight cone catching faint pale-gold eye-shine.

### G. Motion, Physics & Action Timing
Trembling flashlight beam sweeps frantically over snow-covered spruce trunks in dark forest. Beam pauses abruptly catching three pairs of pale-gold eyes reflecting motionless in pine shadows.

### H. Audio
Rapid frightened heavy breathing in freezing air, crunching snow, low distant wolf growl.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
cartoon glowing red laser eyes, distorted giant monsters, extra fingers, watermark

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

- Inspired by Inspired by The Grey / wilderness survival thriller reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

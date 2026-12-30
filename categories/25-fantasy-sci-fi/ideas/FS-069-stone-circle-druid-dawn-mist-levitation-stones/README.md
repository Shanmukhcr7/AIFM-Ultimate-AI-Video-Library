# FS-069: Celtic Standing Stones Dawn Mist Floating Pebbles

Category: Fantasy and Science Fiction
Subcategory: Mythic Earth Fantasy
Concept ID: FS-069
Duration: 15 seconds
Difficulty: Beginner
Format: Text-to-Video + Image-to-Video
Target Audience: Fantasy, folklore & mystery fans
Recommended Platform: YouTube, Instagram Reels, Vimeo
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Deliver subtle Outlander-meets-folklore supernatural earth stillness.

## Visual Hook

Small mossy pebbles hovering completely silent and motionless around ancient standing stones in morning mist.

## Creative Objective

Teach quiet hovering pebble equilibrium inside natural misty morning light.

## Why This Concept Works

Understated floating pebbles feel eerie and believable without flashy CGI.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A lone cloaked traveler stepping cautiously inside ancient mossy standing stone ring at dawn.
- `@PRODUCT_REFERENCE` (required): Towering weathered granite megaliths surrounded by dozens of pebbles hovering silently knee-high.
- `@LOCATION_REFERENCE` (required): Misty green Scottish/Irish moorland stone circle at pale golden sunrise.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A lone cloaked traveler stepping cautiously inside ancient mossy standing stone ring at dawn.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Misty green Scottish/Irish moorland stone circle at pale golden sunrise.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Towering weathered granite megaliths surrounded by dozens of pebbles hovering silently knee-high.)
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
Cloaked traveler halts wide-eyed at mossy grass edge as morning mist swirls around granite megaliths.

Scene 2 (7–15s):
Duration: 8 seconds.
Dozens of small gray stones lift smoothly inches off wet moss hovering silently in deep harmonic hum.

## Main Production Prompt

### A. Video Objective
Teach quiet hovering pebble equilibrium inside natural misty morning light.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A lone cloaked traveler stepping cautiously inside ancient mossy standing stone ring at dawn.. Towering weathered granite megaliths surrounded by dozens of pebbles hovering silently knee-high..

### D. Environment, Physical Geography & Prop Continuity
Misty green Scottish/Irish moorland stone circle at pale golden sunrise.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Low 35mm Steadicam glide floating slowly past hovering pebbles toward pale sunrise stone arch.

### F. Lighting
Cool pale highland dawn mist warmed by golden sunbeams piercing weathered stone circle.

### G. Motion, Physics & Action Timing
Cloaked traveler halts wide-eyed at mossy grass edge as morning mist swirls around granite megaliths. Dozens of small gray stones lift smoothly inches off wet moss hovering silently in deep harmonic hum.

### H. Audio
Dead-silent highland wind fading into deep resonant earth-bass harmonic vibration.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
exploding flying boulders, cheesy neon runes, distorted faces, watermark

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

- Inspired by Inspired by Celtic folklore & Outlander-style mystery shorts (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

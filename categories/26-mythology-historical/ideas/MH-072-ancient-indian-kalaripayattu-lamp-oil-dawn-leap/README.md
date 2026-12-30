# MH-072: Traditional Kerala Kalari Earthen Pit Dawn Leap

Category: Mythology and Historical Cinematics
Subcategory: Indian Martial Heritage
Concept ID: MH-072
Duration: 10 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Martial arts, Indian history & fitness fans
Recommended Platform: Instagram Reels, YouTube Shorts, TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Honor one of the world's oldest living martial arts in authentic earthen setting.

## Visual Hook

Soaring tiger-stance leap across red-earth Kalari floor lit by warm dawn shafts and oil lamp.

## Creative Objective

Teach explosive low-to-high catlike leap and oiled skin highlight in morning sunbeams.

## Why This Concept Works

Kalaripayattu's fluid animal stances look fiercely athletic and historically grounded.

## Required References

- `@PERSON_REFERENCE` (optional/talent): An agile oil-sheened Kalaripayattu practitioner in traditional cotton wrap executing a fierce soaring animal-stance leap.
- `@PRODUCT_REFERENCE` (required): Weathered bronze-and-steel urumi/shield and glowing earthen corner lamp.
- `@LOCATION_REFERENCE` (required): Sunken red-earth traditional Kerala kalari pit beneath thatched palm roof.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — An agile oil-sheened Kalaripayattu practitioner in traditional cotton wrap executing a fierce soaring animal-stance leap.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunken red-earth traditional Kerala kalari pit beneath thatched palm roof.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Weathered bronze-and-steel urumi/shield and glowing earthen corner lamp.)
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
Practitioner crouches low in coiled lion stance on sunken red clay floor, eyes blazing steady.

Scene 2 (5–10s):
Duration: 5 seconds.
Athlete springs explosively skyward executing razor-sharp mid-air kick landing softly in balanced crouch.

## Main Production Prompt

### A. Video Objective
Teach explosive low-to-high catlike leap and oiled skin highlight in morning sunbeams.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
An agile oil-sheened Kalaripayattu practitioner in traditional cotton wrap executing a fierce soaring animal-stance leap.. Weathered bronze-and-steel urumi/shield and glowing earthen corner lamp..

### D. Environment, Physical Geography & Prop Continuity
Sunken red-earth traditional Kerala kalari pit beneath thatched palm roof.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Low red-earth-level 35mm gimbal pan tracking explosive flying kick across dusty sunbeams.

### F. Lighting
Warm morning sunbeams slicing through palm-thatched eaves onto oiled skin and red earth.

### G. Motion, Physics & Action Timing
Practitioner crouches low in coiled lion stance on sunken red clay floor, eyes blazing steady. Athlete springs explosively skyward executing razor-sharp mid-air kick landing softly in balanced crouch.

### H. Audio
Crisp bare feet slapping packed red earth, sharp martial breath, resonant metal shield clink.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
cartoon flying wire-fu hovering, distorted extra limbs, watermark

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

- Inspired by Inspired by Kerala Kalaripayattu heritage reels on Instagram (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

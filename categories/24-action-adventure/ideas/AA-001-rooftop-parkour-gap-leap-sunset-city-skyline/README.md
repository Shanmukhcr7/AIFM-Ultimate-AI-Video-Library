# AA-001: Sunset Rooftop Parkour Concrete Gap Leap

Category: Action and Adventure
Subcategory: Urban Parkour
Concept ID: AA-001
Duration: 10 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Action, parkour & stunt cinema fans
Recommended Platform: YouTube Shorts, TikTok, Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Capture visceral rooftop momentum with clean landing roll physics.

## Visual Hook

Dead-sprint launch across a dizzying concrete rooftop gap suspended against golden sunset skyline.

## Creative Objective

Teach fast lateral gimbal chase and mid-air apex hang-time.

## Why This Concept Works

Rooftop gap leaps immediately spike viewer adrenaline in the first 2 seconds.

## Required References

- `@PERSON_REFERENCE` (optional/talent): An agile 24-year-old traceur in charcoal tech-hoodie and cargo joggers sprinting full-speed toward a concrete roof ledge.
- `@PRODUCT_REFERENCE` (required): Grip-sole athletic sneakers launching off sunlit concrete parapet.
- `@LOCATION_REFERENCE` (required): Dense terracotta-and-concrete city rooftops bathed in blazing golden sunset haze.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — An agile 24-year-old traceur in charcoal tech-hoodie and cargo joggers sprinting full-speed toward a concrete roof ledge.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dense terracotta-and-concrete city rooftops bathed in blazing golden sunset haze.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Grip-sole athletic sneakers launching off sunlit concrete parapet.)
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
Traceur sprints explosively across sunlit concrete terrace, planting one sneaker squarely on roof edge.

Scene 2 (5–10s):
Duration: 5 seconds.
Athlete sails cleanly across open sky gap, landing smoothly into a fluid forward shoulder roll on opposite roof.

## Main Production Prompt

### A. Video Objective
Teach fast lateral gimbal chase and mid-air apex hang-time.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
An agile 24-year-old traceur in charcoal tech-hoodie and cargo joggers sprinting full-speed toward a concrete roof ledge.. Grip-sole athletic sneakers launching off sunlit concrete parapet..

### D. Environment, Physical Geography & Prop Continuity
Dense terracotta-and-concrete city rooftops bathed in blazing golden sunset haze.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Dynamic 24mm wide gimbal chase sweeping alongside traceur from sprint into mid-air arc and shoulder roll.

### F. Lighting
Warm blazing golden sunset backlighting dust kicked off concrete parapet.

### G. Motion, Physics & Action Timing
Traceur sprints explosively across sunlit concrete terrace, planting one sneaker squarely on roof edge. Athlete sails cleanly across open sky gap, landing smoothly into a fluid forward shoulder roll on opposite roof.

### H. Audio
Rapid concrete sneaker steps, breathless launch grunt, heavy rolling thud and wind rush.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
fatal falling crash, warped rubber limbs, extra legs, watermark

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

- Inspired by Inspired by Storror / urban parkour cinema reels on YouTube (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

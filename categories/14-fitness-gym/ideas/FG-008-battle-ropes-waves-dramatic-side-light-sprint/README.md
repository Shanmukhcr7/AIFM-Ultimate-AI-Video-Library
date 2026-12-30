# FG-008: The Heavy Black Battle Ropes Dual-Wave Floor Slam

Category: Fitness and Gym Promotions
Subcategory: Combat, Boxing & HIIT
Concept ID: FG-008
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Functional athletes and HIIT bootcamp members aged 18–42
Recommended Platform: TikTok / Instagram Reels (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Down a dark conditioning turf lane (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` drives thick braided battle ropes (`@PRODUCT_REFERENCE`) in crisp alternating sine waves.

## Visual Hook

Thick braided ropes ripple in sharp alternating black-and-gold sine waves—slapping rubber turf in explosive cadence.

## Creative Objective

Showcase explosive conditioning intensity and clean wave physics.

## Why This Concept Works

Alternating battle rope sine waves down a lit turf lane look hyper-kinetic.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Sprinter (`@PERSON_REFERENCE`) in low athletic stance wearing dark fitted training gear
- `@PRODUCT_REFERENCE` (required): Thick braided black-and-gold heavy conditioning battle ropes (`@PRODUCT_REFERENCE`) anchored to steel floor plate
- `@LOCATION_REFERENCE` (required): Long dark rubber turf conditioning lane (`@LOCATION_REFERENCE`) lit by crisp overhead spotlight strips
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Sprinter (`@PERSON_REFERENCE`) in low athletic stance wearing dark fitted training gear)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Long dark rubber turf conditioning lane (`@LOCATION_REFERENCE`) lit by crisp overhead spotlight strips)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Thick braided black-and-gold heavy conditioning battle ropes (`@PRODUCT_REFERENCE`) anchored to steel floor plate)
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
0–4s: Low 35mm turf-level shot as `@PERSON_REFERENCE` drops into athletic quarter-squat stance.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, alternating sine waves race crisply down `@PRODUCT_REFERENCE` toward camera.

## Main Production Prompt

### A. Video Objective
Showcase explosive conditioning intensity and clean wave physics.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Sprinter (`@PERSON_REFERENCE`) in low athletic stance wearing dark fitted training gear. Thick braided black-and-gold heavy conditioning battle ropes (`@PRODUCT_REFERENCE`) anchored to steel floor plate.

### D. Environment, Physical Geography & Prop Continuity
Long dark rubber turf conditioning lane (`@LOCATION_REFERENCE`) lit by crisp overhead spotlight strips. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm prime low to turf looking straight down rippling rope path toward athlete, 24fps.

### F. Lighting
Crisp 4800K linear overhead turf lighting catching flying chalk dust and braided weave.

### G. Motion, Physics & Action Timing
0–4s: Low 35mm turf-level shot as `@PERSON_REFERENCE` drops into athletic quarter-squat stance. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, alternating sine waves race crisply down `@PRODUCT_REFERENCE` toward camera.

### H. Audio
Rhythmic heavy braided rope slap against rubber turf and sharp athlete breath. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid limp broken noodle ropes floating mid-air, extra limbs, messy gym clutter, or distorted hands.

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

- Inspired by 2026 turf conditioning battle-rope wave TikTok. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

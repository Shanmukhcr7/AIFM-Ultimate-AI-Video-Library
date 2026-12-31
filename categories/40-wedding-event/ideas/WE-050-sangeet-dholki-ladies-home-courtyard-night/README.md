# WE-050: Intimate Home Dholki Night With Fairy Lights & Folk Songs

Category: Wedding and Event Promotions
Subcategory: Indian Heritage Wedding Rituals
Concept ID: WE-050
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Indian families, intimate wedding planners, AIFM students
Recommended Platform: Instagram Reels / Facebook
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Heartwarming intimate home wedding Dholki night.

## Visual Hook

No DJ needed—just one wooden dholki, a steel spoon rhythm, and three generations singing folk songs.

## Creative Objective

Capture authentic joyful family singing and cozy rug seating.

## Why This Concept Works

Intimate home Dholki nights evoke deep warmth compared to oversized stage shows.

## Required References

- `@PERSON_REFERENCE` (optional/talent): @PERSON_REFERENCE auntie/bride smiling warmly tapping wooden dholki drum with steel spoon.
- `@PRODUCT_REFERENCE` (required): Traditional rope-tuned wooden dholki drum ringed by colorful floor bolsters.
- `@LOCATION_REFERENCE` (required): Cozy home living room or terrace draped in jasmine and warm fairy lights.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — @PERSON_REFERENCE auntie/bride smiling warmly tapping wooden dholki drum with steel spoon.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Cozy home living room or terrace draped in jasmine and warm fairy lights.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Traditional rope-tuned wooden dholki drum ringed by colorful floor bolsters.)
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
Hands tap rhythmic steel spoon playfully along wooden rim of traditional dholki.

Scene 2 (7–15s):
Duration: 8 seconds.
@PERSON_REFERENCE laughs clapping joyfully beside grandmother and cousins on bright cushions.

## Main Production Prompt

### A. Video Objective
Capture authentic joyful family singing and cozy rug seating.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
@PERSON_REFERENCE auntie/bride smiling warmly tapping wooden dholki drum with steel spoon.. Traditional rope-tuned wooden dholki drum ringed by colorful floor bolsters..

### D. Environment, Physical Geography & Prop Continuity
Cozy home living room or terrace draped in jasmine and warm fairy lights.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm warm handheld glide around circular rug framing clapping hands and dholki.

### F. Lighting
Cozy warm indoor string bulbs and brass lamps.

### G. Motion, Physics & Action Timing
Hands tap rhythmic steel spoon playfully along wooden rim of traditional dholki. @PERSON_REFERENCE laughs clapping joyfully beside grandmother and cousins on bright cushions.

### H. Audio
Crisp rhythmic *SPOON-ON-DHOLKI* beat, warm joyful folk chorus and laughter.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
empty cold banquet hall, stiff posed stares, extra fingers, watermark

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

- Inspired by Inspired by intimate home wedding Dholki reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# RS-035: Sunlit Laundry Sheet Peekaboo

Category: Romantic Storytelling
Subcategory: Playful Romance
Concept ID: RS-035
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Cinematic lifestyle creators, Mediterranean aesthetic editors
Recommended Platform: Instagram Reels / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking between sunlit drying sheets on a breezy terrace until billowing white fabric parts to reveal a playful embrace.

## Visual Hook

Billowing white linen parts in golden breeze revealing a laughing smile behind sunlit fabric.

## Creative Objective

Teach backlit translucent fabric glow and smooth wind-billow motion.

## Why This Concept Works

Backlit white sheets have been a timeless symbol of sunlit romantic joy.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Woman smiling playfully between billowing white cotton sheets (@PERSON_REFERENCE) as partner walks down the line.
- `@PRODUCT_REFERENCE` (required): Crisp white linen bedsheets hung on wooden clothespins.
- `@LOCATION_REFERENCE` (required): Breezy sunlit backyard terrace with terracotta pots and olive trees.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman smiling playfully between billowing white cotton sheets (@PERSON_REFERENCE) as partner walks down the line.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Breezy sunlit backyard terrace with terracotta pots and olive trees.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Crisp white linen bedsheets hung on wooden clothespins.)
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
Crisp white sheets billow gently in golden breeze across a sunlit stone terrace.

Scene 2 (5–10s):
Duration: 5 seconds.
Camera glides past one sheet as she steps around from behind it laughing and catches his hands.

## Main Production Prompt

### A. Video Objective
Teach backlit translucent fabric glow and smooth wind-billow motion.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Woman smiling playfully between billowing white cotton sheets (@PERSON_REFERENCE) as partner walks down the line.. Crisp white linen bedsheets hung on wooden clothespins..

### D. Environment, Physical Geography & Prop Continuity
Breezy sunlit backyard terrace with terracotta pots and olive trees.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm slow POV glide moving through parted rows of glowing white sheets.

### F. Lighting
Bright warm afternoon sun backlighting translucent white cotton linen.

### G. Motion, Physics & Action Timing
Crisp white sheets billow gently in golden breeze across a sunlit stone terrace. Camera glides past one sheet as she steps around from behind it laughing and catches his hands.

### H. Audio
Flapping crisp linen in warm breeze, soft joyful laughter, distant cicadas.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
clipping arms passing through solid sheet, blown-out white blob, extra pins, watermark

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

- Inspired by Inspired by sunlit linen terrace couple reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

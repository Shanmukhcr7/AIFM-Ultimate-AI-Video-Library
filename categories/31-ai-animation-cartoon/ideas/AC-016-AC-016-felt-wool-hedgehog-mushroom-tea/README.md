# AC-016: Needle Felted Hedgehog Mushroom Tea

Category: AI Animation and Cartoon Videos
Subcategory: Stop-Motion Aesthetics
Concept ID: AC-016
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Cozy craft fans, whimsical cottagecore creators
Recommended Platform: TikTok / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Whimsical cottagecore felt-doll stop-motion miniature full of fuzzy wool fiber warmth.

## Visual Hook

Tiny fuzzy needle-felted wool whiskers twitch happily beneath a glowing woodland toadstool.

## Creative Objective

Teach soft fuzzy wool-felt fiber texture and gentle 12fps woodland stop-motion charm.

## Why This Concept Works

Needle-felted woodland creatures trigger instant cozy delight.

## Required References

- `@PRODUCT_REFERENCE` (required): Fuzzy needle-felted wool hedgehog wearing tiny knitted scarf sipping acorn tea.
- `@LOCATION_REFERENCE` (required): Miniature mossy woodland hollow beneath glowing spotted red toadstool umbrella.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Miniature mossy woodland hollow beneath glowing spotted red toadstool umbrella.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Fuzzy needle-felted wool hedgehog wearing tiny knitted scarf sipping acorn tea.)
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
Fuzzy felt hedgehog sits snugly on mossy stump holding tiny acorn teacup.

Scene 2 (5–10s):
Duration: 5 seconds.
Takes dainty cozy sip, wiggles fuzzy nose happily as tiny sunlight dust motes float past.

## Main Production Prompt

### A. Video Objective
Teach soft fuzzy wool-felt fiber texture and gentle 12fps woodland stop-motion charm.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Fuzzy needle-felted wool hedgehog wearing tiny knitted scarf sipping acorn tea..

### D. Environment, Physical Geography & Prop Continuity
Miniature mossy woodland hollow beneath glowing spotted red toadstool umbrella.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm miniature macro lock-off capturing gentle fuzzy ear and acorn-cup motion.

### F. Lighting
Warm dappled miniature forest sunlight glowing through spotted red mushroom cap.

### G. Motion, Physics & Action Timing
Fuzzy felt hedgehog sits snugly on mossy stump holding tiny acorn teacup. Takes dainty cozy sip, wiggles fuzzy nose happily as tiny sunlight dust motes float past.

### H. Audio
Gentle woodland flute trill, soft miniature cup sip, cozy forest leaf breeze.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
plastic shiny fur, creepy taxidermy eyes, melting wool mush, watermark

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

- Inspired by Inspired by needle-felted cottagecore stop-motion TikToks (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

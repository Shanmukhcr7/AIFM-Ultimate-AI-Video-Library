# VX-076: Autumn Leaf Vortex Swirl Around Hero

Category: AI VFX and Special Effects
Subcategory: Weather & Elemental VFX
Concept ID: VX-076
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Seasonal creators, superhero/fantasy cosplayers
Recommended Platform: Instagram Reels / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Accessible seasonal elemental VFX turning fallen autumn leaves into kinetic cinema.

## Visual Hook

Hundreds of dry crimson autumn leaves lift off pavement spinning in a tight whirlwind around you.

## Creative Objective

Teach cohesive fast circular leaf-vortex parallax orbiting calm central subject.

## Why This Concept Works

Autumn leaf vortexes look epic while keeping focus cleanly on the creator.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Poised person in wool trench coat (@PERSON_REFERENCE) standing calmly center-frame in park avenue.
- `@PRODUCT_REFERENCE` (required): Hundreds of crisp crimson and amber maple leaves whipping upward in tight protective vortex.
- `@LOCATION_REFERENCE` (required): Golden autumn cobblestone park walkway.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Poised person in wool trench coat (@PERSON_REFERENCE) standing calmly center-frame in park avenue.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Golden autumn cobblestone park walkway.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hundreds of crisp crimson and amber maple leaves whipping upward in tight protective vortex.)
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
Person stands still on leaf-carpeted park path as breeze lifts one leaf slowly.

Scene 2 (5–10s):
Duration: 5 seconds.
Hundreds of crisp orange-and-red leaves whip into tight rising vortex orbiting calmly around coat.

## Main Production Prompt

### A. Video Objective
Teach cohesive fast circular leaf-vortex parallax orbiting calm central subject.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Poised person in wool trench coat (@PERSON_REFERENCE) standing calmly center-frame in park avenue.. Hundreds of crisp crimson and amber maple leaves whipping upward in tight protective vortex..

### D. Environment, Physical Geography & Prop Continuity
Golden autumn cobblestone park walkway.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm dramatic low push orbiting slightly opposite to swirling leaf tornado.

### F. Lighting
Warm golden afternoon park sunlight catching translucent spinning crimson leaves.

### G. Motion, Physics & Action Timing
Person stands still on leaf-carpeted park path as breeze lifts one leaf slowly. Hundreds of crisp orange-and-red leaves whip into tight rising vortex orbiting calmly around coat.

### H. Audio
Dry leaves rustling briskly building into crisp swirling autumn wind *WHOOSH*.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
blurred muddy orange wall hiding person completely, frozen leaves, extra arms, watermark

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

- Inspired by Inspired by autumn leaf-vortex cosplay VFX reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

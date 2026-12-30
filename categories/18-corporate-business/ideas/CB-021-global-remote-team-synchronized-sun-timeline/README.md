# CB-021: Global Remote Team Synchronized Sun Timeline

Category: Corporate and Business Promotions
Subcategory: Global Operations
Concept ID: CB-021
Duration: 20 seconds
Difficulty: Intermediate
Format: Multi-Scene Reference-to-Video
Target Audience: Enterprise clients needing 24/7 support
Recommended Platform: LinkedIn, Website Hero
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Visualize follow-the-sun global service delivery with a clean match-cut handoff.

## Visual Hook

Laptop lid closes in evening Tokyo light and seamlessly opens in crisp London morning sunlight.

## Creative Objective

Prove 24-hour global coverage without awkward time-zone stock maps.

## Why This Concept Works

Physical prop match cuts turn abstract global coverage into a memorable human story.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Two distinct professionals: a Tokyo engineer in a minimalist studio and a London strategist in a brick loft.
- `@PRODUCT_REFERENCE` (required): Identical clean laptop workspace interface showing a shared project handoff.
- `@LOCATION_REFERENCE` (required): Dusk neon-tinged Tokyo apartment desk cut cleanly to bright morning London brick office.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Two distinct professionals: a Tokyo engineer in a minimalist studio and a London strategist in a brick loft.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dusk neon-tinged Tokyo apartment desk cut cleanly to bright morning London brick office.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Identical clean laptop workspace interface showing a shared project handoff.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–10s, Scene 2: 10–20s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–10s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (10–20s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–10s):
Duration: 10 seconds.
Tokyo engineer types final confirmation, smiles slightly, and closes the silver laptop lid in warm evening light.

Scene 2 (10–20s):
Duration: 10 seconds.
Match cut on the exact silver lid opening in bright morning London light as the strategist begins work with fresh coffee.

## Main Production Prompt

### A. Video Objective
Prove 24-hour global coverage without awkward time-zone stock maps.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Two distinct professionals: a Tokyo engineer in a minimalist studio and a London strategist in a brick loft.. Identical clean laptop workspace interface showing a shared project handoff..

### D. Environment, Physical Geography & Prop Continuity
Dusk neon-tinged Tokyo apartment desk cut cleanly to bright morning London brick office.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Matched 50mm side-angle push-in on laptop edge across both locations.

### F. Lighting
Cool blue twilight + warm desk lamp in Scene 1; crisp cool morning daylight in Scene 2.

### G. Motion, Physics & Action Timing
Tokyo engineer types final confirmation, smiles slightly, and closes the silver laptop lid in warm evening light. Match cut on the exact silver lid opening in bright morning London light as the strategist begins work with fresh coffee.

### H. Audio
Crisp laptop click closing transitioning seamlessly into ceramic cup set-down and morning birdsong.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
mismatched laptop colors, warped hands, unreadable screen text, jarring jump cut

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 10s / 10s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Inspired by global consulting & engineering brand spots (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

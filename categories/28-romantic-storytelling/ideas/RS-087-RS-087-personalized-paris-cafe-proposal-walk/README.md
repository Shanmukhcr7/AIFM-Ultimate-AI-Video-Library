# RS-087: Personalized Paris Cafe Proposal Walk

Category: Romantic Storytelling
Subcategory: Personalized Romance
Concept ID: RS-087
Duration: 20 seconds
Difficulty: Advanced
Format: Reference-to-Video
Target Audience: AIFM students, personalized couple video creators
Recommended Platform: Instagram Reels / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Personalized romantic proposal film placing @PERSON_REFERENCE into a sunlit Parisian corner bistro stroll with @VOICE_REFERENCE narration.

## Visual Hook

Personal likeness strolls past bistro awnings before pausing beside a quiet iron lamppost.

## Creative Objective

Teach multi-reference character + location consistency for personalized milestone films.

## Why This Concept Works

Users love placing themselves and partners inside iconic romantic destinations with voiceover vows.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Creator likeness (@PERSON_REFERENCE) and partner walking along sunlit Parisian cafe terrace toward Eiffel Tower view.
- `@PRODUCT_REFERENCE` (required): Small velvet ring box (@PRODUCT_REFERENCE) tucked discreetly inside coat pocket.
- `@LOCATION_REFERENCE` (required): Charming cobblestone Parisian corner bistro (@LOCATION_REFERENCE) with wicker chairs and distant tower silhouette.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator likeness (@PERSON_REFERENCE) and partner walking along sunlit Parisian cafe terrace toward Eiffel Tower view.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Charming cobblestone Parisian corner bistro (@LOCATION_REFERENCE) with wicker chairs and distant tower silhouette.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Small velvet ring box (@PRODUCT_REFERENCE) tucked discreetly inside coat pocket.)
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
@PERSON_REFERENCE walks hand-in-hand with partner past sunlit wicker cafe tables toward quiet corner.

Scene 2 (10–20s):
Duration: 10 seconds.
Pausing warmly, @PERSON_REFERENCE reaches into pocket revealing @PRODUCT_REFERENCE while partner gasps joyfully.

## Main Production Prompt

### A. Video Objective
Teach multi-reference character + location consistency for personalized milestone films.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Creator likeness (@PERSON_REFERENCE) and partner walking along sunlit Parisian cafe terrace toward Eiffel Tower view.. Small velvet ring box (@PRODUCT_REFERENCE) tucked discreetly inside coat pocket..

### D. Environment, Physical Geography & Prop Continuity
Charming cobblestone Parisian corner bistro (@LOCATION_REFERENCE) with wicker chairs and distant tower silhouette.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm smooth leading gimbal glide pivoting smoothly around couple on cobblestone corner.

### F. Lighting
Warm golden late-afternoon Paris sun casting crisp sidewalk cafe shadows.

### G. Motion, Physics & Action Timing
@PERSON_REFERENCE walks hand-in-hand with partner past sunlit wicker cafe tables toward quiet corner. Pausing warmly, @PERSON_REFERENCE reaches into pocket revealing @PRODUCT_REFERENCE while partner gasps joyfully.

### H. Audio
Soft French bistro murmur, distant clinking espresso cups, warm @VOICE_REFERENCE vow narration.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
identity drift away from @PERSON_REFERENCE, crooked Eiffel Tower geometry, extra hands, watermark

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

- Inspired by AIFM personalized identity & voice workflow template (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

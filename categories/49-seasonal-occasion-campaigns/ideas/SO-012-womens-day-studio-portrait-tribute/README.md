# SO-012: Women's Day Founder Studio Spotlight

Category: Seasonal and Occasion-Based Campaigns
Subcategory: International Women's Day
Concept ID: SO-012
Duration: 20 seconds
Difficulty: Intermediate
Format: Personalised (@PERSON_REFERENCE + @VOICE_REFERENCE)
Target Audience: Founders, professionals, and brand communities
Recommended Platform: LinkedIn / Instagram Reels / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Use personalized presenter cloning to create dignified International Women's Day spotlights.

## Visual Hook

Three builders step into golden studio light, each sharing one honest sentence on craft.

## Creative Objective

Celebrate women leaders, artisans, and founders without generic corporate stock clichés.

## Why This Concept Works

Authentic voice-driven studio portraits build genuine LinkedIn and Reels engagement.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Confident woman founder in tailored terracotta blazer speaking warmly to camera
- `@PRODUCT_REFERENCE` (required): Architectural studio workspace and brand craft tools
- `@LOCATION_REFERENCE` (required): Warm sunlit design studio with concrete arches, plants, and draft sketches
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Confident woman founder in tailored terracotta blazer speaking warmly to camera)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit design studio with concrete arches, plants, and draft sketches)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Architectural studio workspace and brand craft tools)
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
The founder adjusts architectural sketches on her studio table before looking up warmly.

Scene 2 (10–20s):
Duration: 10 seconds.
She delivers a concise, confident line directly to camera as afternoon sun warms the wall.

## Main Production Prompt

### A. Video Objective
Celebrate women leaders, artisans, and founders without generic corporate stock clichés.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Confident woman founder in tailored terracotta blazer speaking warmly to camera. Architectural studio workspace and brand craft tools.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit design studio with concrete arches, plants, and draft sketches. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Medium 50mm slow dolly-in with shallow cinematic bokeh on studio backdrop

### F. Lighting
Soft wrap-around key window light with subtle warm rim separation

### G. Motion, Physics & Action Timing
The founder adjusts architectural sketches on her studio table before looking up warmly. She delivers a concise, confident line directly to camera as afternoon sun warms the wall.

### H. Audio
Clear intimate studio voiceover (@VOICE_REFERENCE) with subtle room tone.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
uncanny lip sync, corporate stiff posture, plastic skin smoothing, warped glasses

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

- Inspired by Authentic Women's Day founder spotlights observed on LinkedIn, 2026-03. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# HT-093: Old Cellar Cast-Iron Furnace Dying Embers Breath

Category: Horror and Thriller
Subcategory: Gothic Basement Mood
Concept ID: HT-093
Duration: 8 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Horror & suspense viewers
Recommended Platform: TikTok, Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Build eerie Home-Alone-meets-gothic basement furnace dread.

## Visual Hook

Cold dead basement furnace suddenly exhaling a warm breath of glowing ash into pitch darkness.

## Creative Objective

Teach heavy cast-iron grate creaking open into faint glowing ember breath.

## Why This Concept Works

Creepy old basement furnaces still tap childhood cellar fear.

## Required References

- `@PRODUCT_REFERENCE` (required): Rusted cast-iron Victorian basement furnace with heavy grate door slowly swinging ajar.
- `@LOCATION_REFERENCE` (required): Dark dusty stone cellar.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark dusty stone cellar.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Rusted cast-iron Victorian basement furnace with heavy grate door slowly swinging ajar.)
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
Massive rusted cast-iron basement furnace squats silently in dark dusty stone cellar.

Scene 2 (4–8s):
Duration: 4 seconds.
Heavy iron grate door creaks two inches open exhaling faint glowing orange embers and ash.

## Main Production Prompt

### A. Video Objective
Teach heavy cast-iron grate creaking open into faint glowing ember breath.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Rusted cast-iron Victorian basement furnace with heavy grate door slowly swinging ajar..

### D. Environment, Physical Geography & Prop Continuity
Dark dusty stone cellar.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 50mm push-in across dark cellar floor toward rusted iron furnace grate.

### F. Lighting
Cold dim cellar darkness punctuated by faint pulsing orange ember glow inside iron grate.

### G. Motion, Physics & Action Timing
Massive rusted cast-iron basement furnace squats silently in dark dusty stone cellar. Heavy iron grate door creaks two inches open exhaling faint glowing orange embers and ash.

### H. Audio
Deep metallic iron *CREEEAK* grate, eerie furnace breath *WHOOSH* into cellar silence.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
cartoon talking monster furnace face, giant house explosion, watermark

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

- Inspired by Inspired by Home Alone / gothic basement furnace suspense reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

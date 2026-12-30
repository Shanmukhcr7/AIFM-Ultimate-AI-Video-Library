# HT-098: Midnight Roadside Motel Vacancy Sign Flickering Black

Category: Horror and Thriller
Subcategory: Thriller Closing / Opener
Concept ID: HT-098
Duration: 10 seconds
Difficulty: Beginner
Format: Text-to-Video
Target Audience: Thriller, horror & noir filmmakers
Recommended Platform: YouTube, Vimeo, Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Provide an iconic Bates-Motel-style thriller opener/closer shot.

## Visual Hook

Glowing neon 'VACANCY' sputtering wildly in midnight storm rain until the 'NO' flickers suddenly bright.

## Creative Objective

Teach wet-asphalt neon reflection snapping dark cleanly on electrical buzz.

## Why This Concept Works

Flickering roadside neon motel signs instantly signal classic American thriller.

## Required References

- `@PRODUCT_REFERENCE` (required): Buzzing red-and-blue neon roadside motel sign sputtering and snapping black in pouring rain.
- `@LOCATION_REFERENCE` (required): Lonely rain-drenched desert highway roadside motel parking lot at midnight.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Lonely rain-drenched desert highway roadside motel parking lot at midnight.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Buzzing red-and-blue neon roadside motel sign sputtering and snapping black in pouring rain.)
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
Crimson neon roadside motel sign buzzes brightly reflecting across rain-lashed empty asphalt.

Scene 2 (5–10s):
Duration: 5 seconds.
Sign sputters sharply twice and snaps dead dark leaving lonely shadowed motel roof in rain.

## Main Production Prompt

### A. Video Objective
Teach wet-asphalt neon reflection snapping dark cleanly on electrical buzz.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Buzzing red-and-blue neon roadside motel sign sputtering and snapping black in pouring rain..

### D. Environment, Physical Geography & Prop Continuity
Lonely rain-drenched desert highway roadside motel parking lot at midnight.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Low 35mm puddle-reflection push-in facing buzzing roadside motel neon sign.

### F. Lighting
Dark rainy midnight highway lit sharply by buzzing crimson neon reflected in wet asphalt.

### G. Motion, Physics & Action Timing
Crimson neon roadside motel sign buzzes brightly reflecting across rain-lashed empty asphalt. Sign sputters sharply twice and snaps dead dark leaving lonely shadowed motel roof in rain.

### H. Audio
Steady rain on asphalt, loud buzzing neon transformer *BZZZT-SNAP!* cutting dead silent.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
garbled unreadable weird AI letters, cartoon explosions, watermark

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

- Inspired by Inspired by Psycho / Bates Motel neon noir thriller tributes (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# HT-048: Motel Door Peephole Fish-Eye Midnight Knock

Category: Horror and Thriller
Subcategory: Crime Thriller Suspense
Concept ID: HT-048
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: No-Country / thriller cinema fans
Recommended Platform: YouTube Shorts, TikTok, Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Deliver intense No-Country-for-Old-Men motel-door suspense.

## Visual Hook

Peering nervously through a tiny circular fish-eye peephole onto an empty buzzing neon motel walkway.

## Creative Objective

Teach authentic circular fish-eye peephole vignette framing empty neon walkway.

## Why This Concept Works

Peephole POV puts the audience directly behind the locked door.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A tense guest inside dark motel room leaning one eye cautiously up to brass door peephole.
- `@PRODUCT_REFERENCE` (required): Wide circular distorted fish-eye brass peephole looking out onto buzzing neon motel walkway.
- `@LOCATION_REFERENCE` (required): Seedy 1980s desert motel corridor outside dark room door.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A tense guest inside dark motel room leaning one eye cautiously up to brass door peephole.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Seedy 1980s desert motel corridor outside dark room door.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Wide circular distorted fish-eye brass peephole looking out onto buzzing neon motel walkway.)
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
Circular peephole view shows completely empty rain-wet motel walkway beneath buzzing pink neon.

Scene 2 (5–10s):
Duration: 5 seconds.
Dark looming silhouette steps suddenly inches in front of peephole blocking light completely with three slow knocks.

## Main Production Prompt

### A. Video Objective
Teach authentic circular fish-eye peephole vignette framing empty neon walkway.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A tense guest inside dark motel room leaning one eye cautiously up to brass door peephole.. Wide circular distorted fish-eye brass peephole looking out onto buzzing neon motel walkway..

### D. Environment, Physical Geography & Prop Continuity
Seedy 1980s desert motel corridor outside dark room door.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Tight 16mm circular peephole-vignette POV staring out onto buzzing neon motel corridor.

### F. Lighting
Harsh buzzing pink-amber motel walkway neon against dark circular peephole vignette.

### G. Motion, Physics & Action Timing
Circular peephole view shows completely empty rain-wet motel walkway beneath buzzing pink neon. Dark looming silhouette steps suddenly inches in front of peephole blocking light completely with three slow knocks.

### H. Audio
Quiet trembling breath inside door, three heavy slow deliberate *KNOCK... KNOCK... KNOCK!*.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
cartoon scary clown face, garbled giant neon text, watermark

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

- Inspired by Inspired by No Country for Old Men / motel-door thriller studies (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

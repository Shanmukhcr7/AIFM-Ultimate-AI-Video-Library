# VX-043: Shattered Wine Glass Reforming Midair

Category: AI VFX and Special Effects
Subcategory: Time & Speed VFX
Concept ID: VX-043
Duration: 10 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: VFX trick-shot creators, luxury/drama editors
Recommended Platform: TikTok / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Crisp Tenet-style reverse-entropy VFX trick shot showcasing razor-clean shard reassembly.

## Visual Hook

Sparkling crystal shards leap off oak planks snapping cleanly back into an unbroken glass in hand.

## Creative Objective

Teach clean crystal shard trajectory converging tightly into solid seamless goblet.

## Why This Concept Works

Reverse-shatter catches remain iconic high-precision VFX showstoppers.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Poised host (@PERSON_REFERENCE) extending open steady palm calmly above wooden table.
- `@PRODUCT_REFERENCE` (required): Dozens of sparkling crystal glass shards flying upward cleanly reforming solid unbroken goblet.
- `@LOCATION_REFERENCE` (required): Sunlit minimalist wooden dining table.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Poised host (@PERSON_REFERENCE) extending open steady palm calmly above wooden table.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist wooden dining table.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Dozens of sparkling crystal glass shards flying upward cleanly reforming solid unbroken goblet.)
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
Sparkling shattered crystal shards lie scattered across sunlit oak dining table.

Scene 2 (5–10s):
Duration: 5 seconds.
Shards lift rapidly upward converging midair into gleaming unbroken wine glass caught neatly.

## Main Production Prompt

### A. Video Objective
Teach clean crystal shard trajectory converging tightly into solid seamless goblet.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Poised host (@PERSON_REFERENCE) extending open steady palm calmly above wooden table.. Dozens of sparkling crystal glass shards flying upward cleanly reforming solid unbroken goblet..

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist wooden dining table.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm steady tabletop close-up tracking rising shards directly into calm open palm.

### F. Lighting
Crisp afternoon window sunlight sparkling sharply off flying crystal facets.

### G. Motion, Physics & Action Timing
Sparkling shattered crystal shards lie scattered across sunlit oak dining table. Shards lift rapidly upward converging midair into gleaming unbroken wine glass caught neatly.

### H. Audio
Reverse vacuum *WHOOSH* sucking crisp glass tinkles together ending in clean solid *CLINK!*.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
bloody cut fingers, blurry gray smudge, crooked melted glass, watermark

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

- Inspired by Inspired by Tenet-style reverse-shatter VFX shorts (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

# VX-091: Personalized Fire-Wielder Palm Reveal

Category: AI VFX and Special Effects
Subcategory: Personalized VFX
Concept ID: VX-091
Duration: 10 seconds
Difficulty: Advanced
Format: Reference-to-Video
Target Audience: Fantasy cosplayers, gaming creators, AIFM students
Recommended Platform: TikTok / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Personalized fantasy pyrokinesis portrait preserving @PERSON_REFERENCE identity under real firelight.

## Visual Hook

Warm firelight dances across @PERSON_REFERENCE face as real flames bloom calmly above an open palm.

## Creative Objective

Teach warm flickering flame bounce illumination on @PERSON_REFERENCE face and jacket.

## Why This Concept Works

Elemental palm portraits are huge crowd-pleasers for gaming and fantasy creators.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Creator likeness (@PERSON_REFERENCE) opening palm calmly in twilight alley as warm orange flame blooms.
- `@PRODUCT_REFERENCE` (required): Realistic swirling golden-orange fire ball hovering inches above open palm.
- `@LOCATION_REFERENCE` (required): Moody dusk stone courtyard (@LOCATION_REFERENCE).
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator likeness (@PERSON_REFERENCE) opening palm calmly in twilight alley as warm orange flame blooms.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Moody dusk stone courtyard (@LOCATION_REFERENCE).)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Realistic swirling golden-orange fire ball hovering inches above open palm.)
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
@PERSON_REFERENCE raises open empty hand calmly in dim indigo dusk courtyard.

Scene 2 (5–10s):
Duration: 5 seconds.
Swirling golden flame ignites cleanly above palm; @PERSON_REFERENCE smirks delivering @VOICE_REFERENCE line.

## Main Production Prompt

### A. Video Objective
Teach warm flickering flame bounce illumination on @PERSON_REFERENCE face and jacket.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Creator likeness (@PERSON_REFERENCE) opening palm calmly in twilight alley as warm orange flame blooms.. Realistic swirling golden-orange fire ball hovering inches above open palm..

### D. Environment, Physical Geography & Prop Continuity
Moody dusk stone courtyard (@LOCATION_REFERENCE).. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm intimate twilight push illuminating determined @PERSON_REFERENCE eyes.

### F. Lighting
Cool indigo twilight balanced sharply by warm 2200K flickering palm fire.

### G. Motion, Physics & Action Timing
@PERSON_REFERENCE raises open empty hand calmly in dim indigo dusk courtyard. Swirling golden flame ignites cleanly above palm; @PERSON_REFERENCE smirks delivering @VOICE_REFERENCE line.

### H. Audio
Crisp swirling flame *FWOOSH*, subtle warm fire crackle, confident @VOICE_REFERENCE delivery.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
burned distorted fingers, flat 2D orange sticker, identity drift on @PERSON_REFERENCE, watermark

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

- Inspired by AIFM personalized pyrokinesis VFX workflow (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

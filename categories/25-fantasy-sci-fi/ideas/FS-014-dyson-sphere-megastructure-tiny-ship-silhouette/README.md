# FS-014: Colossal Dyson Ring Megastructure Solar Eclipse

Category: Fantasy and Science Fiction
Subcategory: Cosmic Scale Hard Sci-Fi
Concept ID: FS-014
Duration: 15 seconds
Difficulty: Intermediate
Format: Text-to-Video
Target Audience: Astrophysics, space & hard-sci-fi fans
Recommended Platform: YouTube, Vimeo
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Convey pure cosmic megalophobia and Type-II civilization scale.

## Visual Hook

Microscopic silver ship drifting silently before a colossal artificial ring spanning across an entire blazing sun.

## Creative Objective

Teach extreme scale contrast (tiny ship glint vs blazing solar ring eclipse).

## Why This Concept Works

Dyson megastructures eclipsing suns trigger instant cosmic awe.

## Required References

- `@PRODUCT_REFERENCE` (required): Tiny silver exploration shuttle dwarfed by a planet-sized rotating orbital ring structure.
- `@LOCATION_REFERENCE` (required): Deep space facing a blazing golden star partially eclipsed by colossal geometric metal ring.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Deep space facing a blazing golden star partially eclipsed by colossal geometric metal ring.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tiny silver exploration shuttle dwarfed by a planet-sized rotating orbital ring structure.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–7s):
Duration: 7 seconds.
Tiny silver scout vessel glides silently across dark foreground catching sharp golden sun rim.

Scene 2 (7–15s):
Duration: 8 seconds.
Camera pans slightly revealing incomprehensible scale of metallic Dyson ring curving around blazing star.

## Main Production Prompt

### A. Video Objective
Teach extreme scale contrast (tiny ship glint vs blazing solar ring eclipse).

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Tiny silver exploration shuttle dwarfed by a planet-sized rotating orbital ring structure..

### D. Environment, Physical Geography & Prop Continuity
Deep space facing a blazing golden star partially eclipsed by colossal geometric metal ring.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow majestic 35mm space glide tracking past tiny silver shuttle toward colossal sunlit ring.

### F. Lighting
Blinding golden-white solar corona rimming geometric dark metallic megastructure truss.

### G. Motion, Physics & Action Timing
Tiny silver scout vessel glides silently across dark foreground catching sharp golden sun rim. Camera pans slightly revealing incomprehensible scale of metallic Dyson ring curving around blazing star.

### H. Audio
Profound absolute cosmic silence broken softly by deep resonant sub-bass harmonic drone.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
cartoon star-wars laser pew-pew, blurry noisy planets, distorted ship, watermark

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 7s / 8s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Inspired by Kurzgesagt / cosmic megalophobia 3D shorts on YouTube (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

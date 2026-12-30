# JW-035: The Cathedral Oval Solitaire & Black Mirror Reflection

Category: Jewellery Advertisements
Subcategory: Bridal & Fine Diamonds
Concept ID: JW-035
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Modern engagement shoppers aged 22–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing upright on a seamless black obsidian mirror (`@LOCATION_REFERENCE`), a slender 18K gold oval solitaire (`@PRODUCT_REFERENCE`) flashes crisp prism symmetry above and below.

## Visual Hook

Seamless black obsidian mirror doubles every sparkling oval diamond facet—suspended in pure optical symmetry.

## Creative Objective

Show hidden-halo gallery detail and crisp oval brilliance cleanly.

## Why This Concept Works

Black mirror surface reflections double visual luxury at zero prop clutter.

## Required References

- `@PRODUCT_REFERENCE` (required): Slender 18K yellow-gold cathedral band crowned with a 2.5-carat oval solitaire (`@PRODUCT_REFERENCE`) doubled in obsidian mirror
- `@LOCATION_REFERENCE` (required): Seamless polished black obsidian mirror plinth (`@LOCATION_REFERENCE`)
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Seamless polished black obsidian mirror plinth (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Slender 18K yellow-gold cathedral band crowned with a 2.5-carat oval solitaire (`@PRODUCT_REFERENCE`) doubled in obsidian mirror)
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
0–4s: Tight 100mm close-up of oval solitaire crown and hidden halo reflected sharply in obsidian mirror.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, slow 20-degree orbit sweeps crisp rainbow dispersion flashes across mirror.

## Main Production Prompt

### A. Video Objective
Show hidden-halo gallery detail and crisp oval brilliance cleanly.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Slender 18K yellow-gold cathedral band crowned with a 2.5-carat oval solitaire (`@PRODUCT_REFERENCE`) doubled in obsidian mirror.

### D. Environment, Physical Geography & Prop Continuity
Seamless polished black obsidian mirror plinth (`@LOCATION_REFERENCE`). Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
100mm macro prime orbiting smoothly 20 degrees at mirror level, 24fps.

### F. Lighting
Clean 5000K focused studio overhead light creating sharp mirror symmetry.

### G. Motion, Physics & Action Timing
0–4s: Tight 100mm close-up of oval solitaire crown and hidden halo reflected sharply in obsidian mirror. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, slow 20-degree orbit sweeps crisp rainbow dispersion flashes across mirror.

### H. Audio
Hushed silent jewelry studio stillness. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid scratched dusty smudged mirror, cloudy glass stone, crooked prongs, or flickering mirror.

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

- Inspired by 2026 oval solitaire obsidian mirror reflection TikTok. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

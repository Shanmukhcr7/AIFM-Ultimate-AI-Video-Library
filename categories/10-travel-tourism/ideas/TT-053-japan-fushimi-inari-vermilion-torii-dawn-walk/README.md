# TT-053: The Dawn Vermilion Torii Gates Forest Tunnel

Category: Travel and Tourism Cinematics
Subcategory: Cultural & Heritage Journeys
Concept ID: TT-053
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Cultural explorers and Japan travelers aged 20–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Along a quiet cedar shrine trail at dawn (`@LOCATION_REFERENCE`), the camera glides smoothly up stone steps beneath repeating vermilion torii gates (`@PRODUCT_REFERENCE`) pierced by morning rays.

## Visual Hook

Vibrant vermilion-orange torii pillars repeat in hypnotic rhythm up stone mountain steps—pierced by golden dawn sunbeams.

## Creative Objective

Capture meditative rhythm and crowd-free morning reverence.

## Why This Concept Works

Repeating vermilion torii arches pierced by dawn sunbeams create hypnotic depth.

## Required References

- `@PRODUCT_REFERENCE` (required): Endless rhythm of vibrant vermilion-orange wooden torii shrine gates (`@PRODUCT_REFERENCE`) curving gently up stone forest steps
- `@LOCATION_REFERENCE` (required): Quiet early-morning cedar mountain shrine trail (`@LOCATION_REFERENCE`) dappled in golden dawn sunbeams
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet early-morning cedar mountain shrine trail (`@LOCATION_REFERENCE`) dappled in golden dawn sunbeams)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Endless rhythm of vibrant vermilion-orange wooden torii shrine gates (`@PRODUCT_REFERENCE`) curving gently up stone forest steps)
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
0–4s: Smooth 28mm forward walk up stone steps inside vibrant `@PRODUCT_REFERENCE` tunnel.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, golden sunbeams flare softly across curved upper vermilion gates.

## Main Production Prompt

### A. Video Objective
Capture meditative rhythm and crowd-free morning reverence.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Endless rhythm of vibrant vermilion-orange wooden torii shrine gates (`@PRODUCT_REFERENCE`) curving gently up stone forest steps.

### D. Environment, Physical Geography & Prop Continuity
Quiet early-morning cedar mountain shrine trail (`@LOCATION_REFERENCE`) dappled in golden dawn sunbeams. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
28mm wide gimbal gliding steadily up stone steps through torii tunnel, 24fps.

### F. Lighting
Warm 4200K morning sunbeams slicing diagonally between dark cedar and vermilion pillars.

### G. Motion, Physics & Action Timing
0–4s: Smooth 28mm forward walk up stone steps inside vibrant `@PRODUCT_REFERENCE` tunnel. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, golden sunbeams flare softly across curved upper vermilion gates.

### H. Audio
Soft quiet footsteps on mountain stone and gentle morning forest breeze. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid selfie-stick tourist traffic jams, garbled modern vending machines, plastic trash, or flickering pillars.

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

- Inspired by 2026 Kyoto dawn vermilion torii tunnel Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

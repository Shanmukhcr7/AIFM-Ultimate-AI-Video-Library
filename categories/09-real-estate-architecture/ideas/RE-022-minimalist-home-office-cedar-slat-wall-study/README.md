# RE-022: The Architect's Acoustic Cedar-Slat Home Library Study

Category: Real Estate and Architecture Videos
Subcategory: Kitchens & Interior Craft
Concept ID: RE-022
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Remote executives and design-focused homebuyers aged 28–58
Recommended Platform: Instagram Reels / Pinterest Video (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a serene garden-view study (`@LOCATION_REFERENCE`), the camera glides quietly past a sculptural travertine desk toward warm backlit walnut-slat built-ins (`@PRODUCT_REFERENCE`).

## Visual Hook

Warm vertical walnut slats and recessed shelf lighting frame a serene travertine study desk facing green garden foliage.

## Creative Objective

Sell calm focused work-from-home sanctuary spaces.

## Why This Concept Works

Architectural walnut-slat built-ins make home offices feel warm and executive.

## Required References

- `@PRODUCT_REFERENCE` (required): Floor-to-ceiling vertical acoustic walnut-slat shelving wall (`@PRODUCT_REFERENCE`) framing a sculptural travertine desk
- `@LOCATION_REFERENCE` (required): Quiet sunlit garden-view home study (`@LOCATION_REFERENCE`) with sleek brass task lamp
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet sunlit garden-view home study (`@LOCATION_REFERENCE`) with sleek brass task lamp)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Floor-to-ceiling vertical acoustic walnut-slat shelving wall (`@PRODUCT_REFERENCE`) framing a sculptural travertine desk)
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
0–4s: Smooth 35mm approach across textured bouclé rug toward travertine study desk.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera settles smoothly framing warm walnut shelving (`@PRODUCT_REFERENCE`) and garden view.

## Main Production Prompt

### A. Video Objective
Sell calm focused work-from-home sanctuary spaces.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Floor-to-ceiling vertical acoustic walnut-slat shelving wall (`@PRODUCT_REFERENCE`) framing a sculptural travertine desk.

### D. Environment, Physical Geography & Prop Continuity
Quiet sunlit garden-view home study (`@LOCATION_REFERENCE`) with sleek brass task lamp. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm prime gliding smoothly toward travertine desk and garden window, 24fps.

### F. Lighting
Soft 4600K window daylight balanced with warm 3000K recessed shelf glow.

### G. Motion, Physics & Action Timing
0–4s: Smooth 35mm approach across textured bouclé rug toward travertine study desk. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera settles smoothly framing warm walnut shelving (`@PRODUCT_REFERENCE`) and garden view.

### H. Audio
Hushed calm acoustic study silence. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid tangled power cords, messy sticky-note clutter, plastic office chairs, or flickering wood.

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

- Inspired by 2026 architect acoustic walnut-slat home study Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

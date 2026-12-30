# EC-089: The Asymmetric Monitor Light Bar Zero-Screen-Glare Click

Category: E-commerce Product Videos
Subcategory: Desk & Workspace Gear
Concept ID: EC-089
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Programmers, designers, and late-night workers aged 20–50
Recommended Platform: TikTok / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At an evening home office desk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` rests a matte-black monitor light bar (`@PRODUCT_REFERENCE`) atop the display, bathing the desk in glare-free warm light.

## Visual Hook

Asymmetric optical lenses light your keyboard and paper notes brightly—while leaving your display glass 100% glare-free.

## Creative Objective

Prove zero-screen-glare asymmetric optics visually.

## Why This Concept Works

Late-night desk light-bar before/after clips dominate tech setup Reels.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Creator's hand (`@PERSON_REFERENCE`) gently seating a weighted matte-black monitor light bar atop ultra-thin display bezel
- `@PRODUCT_REFERENCE` (required): Asymmetric matte-black aluminum monitor light bar (`@PRODUCT_REFERENCE`) illuminating keyboard and notes cleanly with zero screen reflection
- `@LOCATION_REFERENCE` (required): Moody evening home office setup (`@LOCATION_REFERENCE`)
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator's hand (`@PERSON_REFERENCE`) gently seating a weighted matte-black monitor light bar atop ultra-thin display bezel)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Moody evening home office setup (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Asymmetric matte-black aluminum monitor light bar (`@PRODUCT_REFERENCE`) illuminating keyboard and notes cleanly with zero screen reflection)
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
0–4s: Smooth 35mm side view as `@PERSON_REFERENCE` seats weighted `@PRODUCT_REFERENCE` gently onto monitor top.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, warm downward light clicks on illuminating keyboard and notebook with zero monitor reflection.

## Main Production Prompt

### A. Video Objective
Prove zero-screen-glare asymmetric optics visually.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Creator's hand (`@PERSON_REFERENCE`) gently seating a weighted matte-black monitor light bar atop ultra-thin display bezel. Asymmetric matte-black aluminum monitor light bar (`@PRODUCT_REFERENCE`) illuminating keyboard and notes cleanly with zero screen reflection.

### D. Environment, Physical Geography & Prop Continuity
Moody evening home office setup (`@LOCATION_REFERENCE`). Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm prime angled side-quarter showing dark glare-free screen beside lit keyboard, 24fps.

### F. Lighting
Dim 6000K evening room transformed by clean 3400K downward desk-only beam.

### G. Motion, Physics & Action Timing
0–4s: Smooth 35mm side view as `@PERSON_REFERENCE` seats weighted `@PRODUCT_REFERENCE` gently onto monitor top. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, warm downward light clicks on illuminating keyboard and notebook with zero monitor reflection.

### H. Audio
Soft weighted silicone grip settle and gentle wireless puck click. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid harsh blinding white glare bouncing off monitor screen, messy cords, garbled monitor text, or distorted fingers.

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

- Inspired by 2026 asymmetric zero-glare monitor light bar TikTok. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested

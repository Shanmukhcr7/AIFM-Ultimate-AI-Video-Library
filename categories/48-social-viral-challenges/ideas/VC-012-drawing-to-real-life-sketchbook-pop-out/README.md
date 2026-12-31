# VC-012: 3D Sketchbook Pop-Out Viral Illusion

Category: Social Media Viral Challenges
Subcategory: Everyday Object & Perspective Illusions
Concept ID: VC-012
Duration: 10 seconds
Difficulty: Intermediate
Format: Text-to-Video
Target Audience: Creative editors, sneaker/product creators, AIFM students
Recommended Platform: TikTok / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

2D-drawing-to-3D-object illusion challenge.

## Visual Hook

Finish the last pencil line on a sneaker sketch—then reach in and pull the real shoe off paper.

## Creative Objective

Deliver seamless tactile lift from flat graphite paper into real dimensional sneaker.

## Why This Concept Works

Pulling real products out of sketches dominates creative-editing TikTok.

## Required References

- `@PRODUCT_REFERENCE` (required): Open sketchbook with crisp pencil sneaker drawing turning 3D as hand lifts real shoe.
- `@LOCATION_REFERENCE` (required): Bright sunlit wooden studio desk.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright sunlit wooden studio desk.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Open sketchbook with crisp pencil sneaker drawing turning 3D as hand lifts real shoe.)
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
Pencil shades crisp outline of sleek sneaker flat on cream sketchbook page.

Scene 2 (5–10s):
Duration: 5 seconds.
Hand pinches paper laces pulling real dimensional sneaker cleanly up off blank page.

## Main Production Prompt

### A. Video Objective
Deliver seamless tactile lift from flat graphite paper into real dimensional sneaker.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Open sketchbook with crisp pencil sneaker drawing turning 3D as hand lifts real shoe..

### D. Environment, Physical Geography & Prop Continuity
Bright sunlit wooden studio desk.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
65mm 45-degree tabletop macro locked over open sketchbook.

### F. Lighting
Warm morning studio window sun casting real shadow as 3D shoe lifts.

### G. Motion, Physics & Action Timing
Pencil shades crisp outline of sleek sneaker flat on cream sketchbook page. Hand pinches paper laces pulling real dimensional sneaker cleanly up off blank page.

### H. Audio
Soft pencil scratch, magical pop *SHWOOP*, crisp sneaker tap on wood.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
crumpled torn sketchbook, melted deformed shoe, extra fingers, watermark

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

- Inspired by Inspired by Zach King style 2D-to-3D sketchbook illusion Reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
